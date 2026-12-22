//! A take as the client's inbound events, each at the second it arrived.

use std::collections::HashMap;

use benilla_protocol::messages::parse_server_with_tail;
use benilla_protocol::{decode, EntityKind, SessionEvent};
use wenilla_take::{Entry, Take};

/// The take from one moment on, and who is who in it.
pub(super) struct Replay {
    self_guid: u64,
    /// `(second, opcode, body)`, in order.
    packets: Vec<(f64, u16, Vec<u8>)>,
    next: usize,
    /// The map the shot is on.
    pub(super) map: u32,
    pub(super) cast: Cast,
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
    /// The guids that go by `name` now: a player, or every creature of that name.
    pub(super) fn find(&self, name: &str) -> Vec<u64> {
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

    fn note(&mut self, ev: &SessionEvent) {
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
    /// before then, and what was learned earlier comes along as the returned events.
    pub(super) fn new(take: &Take, from: f64) -> (Self, Vec<SessionEvent>) {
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
            packets,
            next: begin,
            map,
            cast: Cast::default(),
        };
        let mut known = Vec::new();
        for (_, opcode, body) in &replay.packets[..begin] {
            known.extend(events(*opcode, body).into_iter().filter(outlives_the_map));
        }
        for ev in &known {
            replay.cast.note(ev);
        }
        (replay, known)
    }

    /// The second the world begins at.
    pub(super) fn begins(&self) -> f64 {
        self.packets.get(self.next).map_or(0.0, |(at, ..)| *at)
    }

    /// Everything that has arrived by second `now` and was not handed out before.
    pub(super) fn until(&mut self, now: f64) -> Vec<SessionEvent> {
        let mut out = Vec::new();
        while let Some((at, opcode, body)) = self.packets.get(self.next) {
            if *at > now {
                break;
            }
            for ev in events(*opcode, body) {
                if !self.is_the_cameras(&ev) {
                    self.cast.note(&ev);
                    out.push(ev);
                }
            }
            self.next += 1;
        }
        out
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

fn events(opcode: u16, body: &[u8]) -> Vec<SessionEvent> {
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
        let (mut replay, known) = Replay::new(&take(), 7.0);
        assert_eq!(replay.map, 409);
        assert_eq!(replay.begins(), 6.0);
        assert!(gone(&known).is_empty());
        assert_eq!(known.len(), 1, "{known:?}");
        assert_eq!(replay.cast.find("Ada"), [9]);
        assert_eq!(gone(&replay.until(7.0)), [200]);
        assert!(replay.until(7.0).is_empty(), "handed out once");
        assert_eq!(gone(&replay.until(100.0)), [300]);
    }

    #[test]
    fn a_shot_before_the_journey_stays_on_the_first_map() {
        let (replay, known) = Replay::new(&take(), 3.0);
        assert_eq!((replay.map, known.len()), (0, 0));
    }

    /// The journey itself is the camera's business and must not move the film's world.
    #[test]
    fn the_recorders_own_travels_are_left_out() {
        let (mut replay, _) = Replay::new(&take(), 3.0);
        let all = replay.until(100.0);
        assert_eq!(gone(&all), [100, 200, 300]);
        assert!(!all
            .iter()
            .any(|ev| matches!(ev, SessionEvent::Worldport { .. })));
    }
}
