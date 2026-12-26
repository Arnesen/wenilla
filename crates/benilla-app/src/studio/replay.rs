//! A take as the client's inbound events, each at the second it arrived.

use std::collections::{HashMap, HashSet};

use benilla_protocol::messages::{parse_server_with_tail, ObjectFields};
use benilla_protocol::{decode, EntityKind, SessionEvent};
use wenilla_take::{Entry, Take};

/// The take from one moment on, and who is who in it.
pub(super) struct Replay {
    self_guid: u64,
    /// `(second, opcode, body)`, in order.
    packets: Vec<(f64, u16, Vec<u8>)>,
    /// The second the world begins at.
    begins: f64,
    next: usize,
    /// The map the shot is on.
    pub(super) map: u32,
    pub(super) cast: Cast,
    hidden: Hidden,
    /// Whether players keep their guild tabards on.
    tabards: bool,
    /// Those the shot brings along, until they have come in.
    guests: Vec<SessionEvent>,
}

/// The equipment slot of the tabard.
const TABARD: u8 = 18;

/// The field that says what a player is seen wearing in an equipment slot.
pub(super) fn worn(slot: u8) -> u16 {
    260 + 12 * u16::from(slot)
}

/// Whom the shot leaves out.
#[derive(Default)]
struct Hidden {
    /// Creature templates.
    entries: HashSet<u32>,
    guids: HashSet<u64>,
}

/// Names by guid, from the answers the recorder asked for.
#[derive(Default)]
pub(super) struct Cast {
    players: HashMap<String, u64>,
    creature_names: HashMap<String, Vec<u32>>,
    /// Creatures in view: guid to template entry.
    creatures: HashMap<u64, u32>,
}

impl Cast {
    /// The guids that go by `name` now: a player, or every creature of that name; with `#2` after
    /// it, the second of them.
    pub(super) fn find(&self, name: &str) -> Vec<u64> {
        let one = name.split_once('#');
        if let Some((name, n)) = one.and_then(|(name, n)| Some((name, n.parse::<usize>().ok()?))) {
            let found = self.find(name).into_iter();
            return found.skip(n.max(1) - 1).take(1).collect();
        }
        if let Some(guid) = self.players.get(name) {
            return vec![*guid];
        }
        let Some(entries) = self.creature_names.get(name) else {
            return Vec::new();
        };
        let mut found: Vec<u64> = self
            .creatures
            .iter()
            .filter(|(_, entry)| entries.contains(entry))
            .map(|(guid, _)| *guid)
            .collect();
        // One order on every run.
        found.sort_unstable();
        found
    }

    pub(super) fn note(&mut self, ev: &SessionEvent) {
        match ev {
            SessionEvent::PlayerName { guid, name, .. } => {
                self.players.insert(name.clone(), *guid);
            }
            SessionEvent::CreatureName {
                entry,
                name: Some(name),
                ..
            } => {
                let entries = self.creature_names.entry(name.clone()).or_default();
                if !entries.contains(entry) {
                    entries.push(*entry);
                }
            }
            SessionEvent::ObjectCreate {
                guid,
                kind: EntityKind::Unit,
                fields,
                ..
            } => {
                if let Some(entry) = fields.object_entry() {
                    self.creatures.insert(*guid, entry);
                }
            }
            SessionEvent::ObjectDestroyed(guid) => {
                self.creatures.remove(guid);
            }
            SessionEvent::ObjectsRemoved(gone) => {
                self.creatures.retain(|guid, _| !gone.contains(guid));
            }
            _ => {}
        }
    }
}

impl Replay {
    /// The take as the shot at second `from` needs it: the world begins at the last map change
    /// before then, and what was learned earlier comes along as the returned events. Everyone
    /// named in `hide` is left out.
    pub(super) fn new(
        take: &Take,
        from: f64,
        hide: &[String],
        tabards: bool,
    ) -> (Self, Vec<SessionEvent>) {
        let mut packets = Vec::new();
        for (micros, entry) in &take.entries {
            if let Entry::Packet { opcode, body } = entry {
                packets.push((*micros as f64 / 1e6, *opcode, body.clone()));
            }
        }
        let mut begin = 0;
        let mut map = 0;
        for (i, (at, opcode, body)) in packets.iter().enumerate() {
            if *at > from {
                break;
            }
            for ev in events(*opcode, body) {
                if let SessionEvent::Worldport { map_id, .. } = ev {
                    (begin, map) = (i + 1, map_id);
                }
            }
        }
        let mut replay = Self {
            self_guid: take.header.self_guid,
            begins: packets.get(begin).map_or(0.0, |(at, ..)| *at),
            packets,
            next: begin,
            map,
            cast: Cast::default(),
            hidden: Hidden::default(),
            tabards,
            guests: Vec::new(),
        };
        if !hide.is_empty() {
            // From the whole take: a name is only asked for once its owner has been seen.
            let mut all = Cast::default();
            for (_, opcode, body) in &replay.packets {
                for ev in events(*opcode, body) {
                    all.note(&ev);
                }
            }
            for name in hide {
                let entries = all.creature_names.get(name).into_iter().flatten();
                replay.hidden.entries.extend(entries);
                replay.hidden.guids.extend(all.players.get(name));
            }
        }
        let mut known = Vec::new();
        for (_, opcode, body) in &replay.packets[..begin] {
            known.extend(events(*opcode, body).into_iter().filter(outlives_the_map));
        }
        for ev in &known {
            replay.cast.note(ev);
        }
        (replay, known)
    }

    /// The second the world begins at, however much of it has been handed out.
    pub(super) fn begins(&self) -> f64 {
        self.begins
    }

    /// Have these come in first of all.
    pub(super) fn invite(&mut self, guests: Vec<SessionEvent>) {
        self.guests = guests;
    }

    /// Everything that has arrived by second `now` and was not handed out before.
    pub(super) fn until(&mut self, now: f64) -> Vec<SessionEvent> {
        let mut out = Vec::new();
        for ev in std::mem::take(&mut self.guests) {
            self.cast.note(&ev);
            let bare = self.takes_a_tabard_off(&ev);
            out.push(ev);
            out.extend(bare);
        }
        while let Some((at, opcode, body)) = self.packets.get(self.next) {
            if *at > now {
                break;
            }
            for ev in events(*opcode, body) {
                if !self.is_the_cameras(&ev) && !self.is_hidden(&ev) {
                    self.cast.note(&ev);
                    let bare = self.takes_a_tabard_off(&ev);
                    out.push(ev);
                    out.extend(bare);
                }
            }
            self.next += 1;
        }
        out
    }

    /// Whether an event puts someone in the scene whom the shot leaves out. The client passes over
    /// what else is said of a unit it was never shown.
    fn is_hidden(&mut self, ev: &SessionEvent) -> bool {
        let guid = match ev {
            SessionEvent::ObjectCreate { guid, fields, .. } => {
                if fields
                    .object_entry()
                    .is_some_and(|e| self.hidden.entries.contains(&e))
                {
                    self.hidden.guids.insert(*guid);
                }
                guid
            }
            SessionEvent::ObjectValues { guid, .. } => guid,
            _ => return false,
        };
        self.hidden.guids.contains(guid)
    }

    /// After an event that puts a tabard on somebody, one that takes it off again.
    fn takes_a_tabard_off(&self, ev: &SessionEvent) -> Option<SessionEvent> {
        let (SessionEvent::ObjectCreate { guid, fields, .. }
        | SessionEvent::ObjectValues { guid, fields }) = ev
        else {
            return None;
        };
        let on = fields.player_visible_item_entry(TABARD).is_some();
        (on && !self.tabards).then(|| SessionEvent::ObjectValues {
            guid: *guid,
            fields: ObjectFields::from_pairs(&[(worn(TABARD), 0)]),
        })
    }

    /// Whether an event is the recording character's own business: its body, which is not in the
    /// scene, and its travels, which the film's camera does not follow.
    fn is_the_cameras(&self, ev: &SessionEvent) -> bool {
        let me = self.self_guid;
        match ev {
            SessionEvent::ActivePlayerCreate(_)
            | SessionEvent::Worldport { .. }
            | SessionEvent::TransferPending { .. }
            | SessionEvent::LoggedOut
            | SessionEvent::LogoutResponse { .. }
            | SessionEvent::CinematicTriggered { .. } => true,
            SessionEvent::ObjectCreate { guid, .. }
            | SessionEvent::ObjectValues { guid, .. }
            | SessionEvent::Teleport { guid, .. } => *guid == me,
            _ => false,
        }
    }
}

pub(super) fn events(opcode: u16, body: &[u8]) -> Vec<SessionEvent> {
    // One the client cannot read is one it would have skipped live.
    parse_server_with_tail(opcode, body)
        .map(|(packet, _)| decode(packet))
        .unwrap_or_default()
}

/// Answers and settings that hold after the client leaves the map it learned them on.
fn outlives_the_map(ev: &SessionEvent) -> bool {
    matches!(
        ev,
        SessionEvent::PlayerName { .. }
            | SessionEvent::CreatureName { .. }
            | SessionEvent::GameObjectInfo { .. }
            | SessionEvent::ItemTemplate { .. }
            | SessionEvent::TimeSpeed { .. }
    )
}

#[cfg(test)]
mod tests {
    use super::*;
    use benilla_protocol::messages::opcode::{
        SMSG_DESTROY_OBJECT, SMSG_LOGIN_VERIFY_WORLD, SMSG_NAME_QUERY_RESPONSE, SMSG_NEW_WORLD,
        SMSG_UPDATE_OBJECT,
    };
    use wenilla_take::Header;

    const ME: u64 = 7;

    fn place(map: u32) -> Vec<u8> {
        let mut body = map.to_le_bytes().to_vec();
        body.extend_from_slice(&[0; 16]);
        body
    }

    fn named(guid: u64, name: &str) -> Vec<u8> {
        let mut body = guid.to_le_bytes().to_vec();
        body.extend_from_slice(name.as_bytes());
        // The name's end, an empty realm name, then race, gender and class.
        body.extend_from_slice(&[0, 0]);
        body.extend_from_slice(&[1, 0, 0, 0].repeat(3));
        body
    }

    /// Log in on map 0, learn a name, go to map 409, and see an object go on each side.
    fn take() -> Take {
        let packets = [
            (0, SMSG_LOGIN_VERIFY_WORLD, place(0)),
            (1, SMSG_NAME_QUERY_RESPONSE, named(9, "Ada")),
            (2, SMSG_DESTROY_OBJECT, 100u64.to_le_bytes().to_vec()),
            (5, SMSG_NEW_WORLD, place(409)),
            (6, SMSG_DESTROY_OBJECT, 200u64.to_le_bytes().to_vec()),
            (8, SMSG_DESTROY_OBJECT, 300u64.to_le_bytes().to_vec()),
        ];
        Take {
            header: Header {
                self_guid: ME,
                name: "Lens".into(),
            },
            entries: packets
                .into_iter()
                .map(|(s, opcode, body)| (s * 1_000_000, Entry::Packet { opcode, body }))
                .collect(),
        }
    }

    fn gone(events: &[SessionEvent]) -> Vec<u64> {
        events
            .iter()
            .filter_map(|ev| match ev {
                SessionEvent::ObjectDestroyed(guid) => Some(*guid),
                _ => None,
            })
            .collect()
    }

    #[test]
    fn the_world_begins_at_the_last_map_change_and_keeps_the_names() {
        let (mut replay, known) = Replay::new(&take(), 7.0, &[], false);
        assert_eq!(replay.map, 409);
        assert_eq!(replay.begins(), 6.0);
        assert!(gone(&known).is_empty());
        assert_eq!(known.len(), 1, "{known:?}");
        assert_eq!(replay.cast.find("Ada"), [9]);
        assert_eq!(gone(&replay.until(7.0)), [200]);
        assert!(replay.until(7.0).is_empty(), "handed out once");
        assert_eq!(gone(&replay.until(100.0)), [300]);
        assert_eq!(replay.begins(), 6.0, "a quiet stretch must not move it");
    }

    #[test]
    fn a_shot_before_the_journey_stays_on_the_first_map() {
        let (replay, known) = Replay::new(&take(), 3.0, &[], false);
        assert_eq!((replay.map, known.len()), (0, 0));
    }

    /// Ada's name comes a second before she does, and Bo's a second after him.
    #[test]
    fn whoever_the_shot_hides_never_comes_into_view() {
        // One block that sets the entry field of one object.
        let seen = |guid: u8| {
            let mut body = vec![1, 0, 0, 0, 0, 0, 1, guid, 1, 8, 0, 0, 0];
            body.extend_from_slice(&5u32.to_le_bytes());
            body
        };
        let mut take = take();
        for (s, opcode, body) in [
            (9, SMSG_UPDATE_OBJECT, seen(9)),
            (9, SMSG_UPDATE_OBJECT, seen(10)),
            (9, SMSG_UPDATE_OBJECT, seen(11)),
            (10, SMSG_NAME_QUERY_RESPONSE, named(10, "Bo")),
        ] {
            take.entries
                .push((s * 1_000_000, Entry::Packet { opcode, body }));
        }
        let shown = |hide: &[&str]| -> Vec<u64> {
            let hide: Vec<String> = hide.iter().map(|n| n.to_string()).collect();
            let (mut replay, _) = Replay::new(&take, 7.0, &hide, false);
            let events = replay.until(100.0);
            let guids = events.iter().filter_map(|ev| match ev {
                SessionEvent::ObjectValues { guid, .. } => Some(*guid),
                _ => None,
            });
            guids.collect()
        };
        assert_eq!(shown(&[]), [9, 10, 11]);
        assert_eq!(shown(&["Ada", "Bo", "Nobody"]), [11]);
    }

    #[test]
    fn a_tabard_comes_off_unless_the_shot_wants_it() {
        // One object, whose field 476 is set: the 29th bit of the 15th word.
        let mut body = vec![1, 0, 0, 0, 0, 0, 1, 9, 15];
        body.extend_from_slice(&[0; 14 * 4]);
        body.extend_from_slice(&(1u32 << 28).to_le_bytes());
        body.extend_from_slice(&5976u32.to_le_bytes());
        let mut take = take();
        let opcode = SMSG_UPDATE_OBJECT;
        take.entries
            .push((9_000_000, Entry::Packet { opcode, body }));
        let worn = |tabards: bool| -> Vec<Option<u32>> {
            let (mut replay, _) = Replay::new(&take, 7.0, &[], tabards);
            let events = replay.until(100.0);
            let fields = events.iter().filter_map(|ev| match ev {
                SessionEvent::ObjectValues { fields, .. } => Some(fields),
                _ => None,
            });
            fields
                .map(|f| f.player_visible_item_entry(TABARD))
                .collect()
        };
        assert_eq!(worn(true), [Some(5976)]);
        assert_eq!(worn(false), [Some(5976), None]);
    }

    /// The journey itself is the camera's business and must not move the film's world.
    #[test]
    fn the_recorders_own_travels_are_left_out() {
        let (mut replay, _) = Replay::new(&take(), 3.0, &[], false);
        let all = replay.until(100.0);
        assert_eq!(gone(&all), [100, 200, 300]);
        assert!(!all
            .iter()
            .any(|ev| matches!(ev, SessionEvent::Worldport { .. })));
    }
}
