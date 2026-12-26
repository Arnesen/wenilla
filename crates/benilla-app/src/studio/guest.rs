//! Whom a shot brings into a take that never saw them: someone from another take, or a creature
//! known only by its model.

use anyhow::{anyhow, Context, Result};
use benilla_protocol::messages::{ObjectFields, ObjectType, RelayVerb};
use benilla_protocol::{EntityKind, SessionEvent};
use wenilla_take::{Entry, Gait, Guest, Place, Route, Shot, Take};

use super::replay::{events, worn, Cast};

/// Guests are numbered from here, where no realm's own numbers reach.
const FIRST: u64 = 0x7e00_0000;

/// `UpdateFields` that a guest is given, by their place in the unit's descriptor.
mod field {
    pub(super) const SCALE: u16 = 4;
    pub(super) const TARGET: u16 = 16;
    pub(super) const HEALTH: u16 = 22;
    pub(super) const MAX_HEALTH: u16 = 28;
    pub(super) const LEVEL: u16 = 34;
    pub(super) const FACTION: u16 = 35;
    pub(super) const AURAS: std::ops::Range<u16> = 47..95;
    pub(super) const FLAGS: u16 = 46;
    pub(super) const MODEL: u16 = 131;
    pub(super) const OWN_MODEL: u16 = 132;
    pub(super) const MOUNT: u16 = 133;
    pub(super) const STANCE: u16 = 138;
    pub(super) const DYNAMIC: u16 = 143;
    pub(super) const CHANNEL: u16 = 144;
    pub(super) const STATE: u16 = 148;
    pub(super) const IN_HAND: u16 = 164;
    pub(super) const LOOKS: u16 = 193;
    pub(super) const BEARD: u16 = 194;
}

/// The events that put every guest of the shot on the scene.
pub(super) fn arrive(shot: &Shot) -> Result<Vec<SessionEvent>> {
    let mut out = Vec::new();
    for (n, guest) in shot.guest.iter().enumerate() {
        let guid = FIRST + n as u64;
        let found = match (&guest.take, guest.model) {
            (Some(take), _) => {
                let name = guest.is.as_deref().unwrap_or(&guest.who);
                let from = Take::open(take)?;
                last_seen(&from, name, &mut out)
                    .ok_or_else(|| anyhow!("no {name} there"))
                    .with_context(|| format!("{}", take.display()))?
            }
            (None, model) => (EntityKind::Unit, by_model(model.unwrap_or(0))),
        };
        out.extend(enter(guest, guid, found));
    }
    Ok(out)
}

/// A path for every guest without one, which keeps them where they were put.
pub(super) fn places(shot: &Shot) -> Vec<Route> {
    let still = |g: &&Guest| !shot.path.iter().any(|p| p.who == g.who);
    let still = shot.guest.iter().filter(still);
    still
        .map(|g| Route {
            who: g.who.clone(),
            how: Gait::Stand,
            ground: g.ground,
            floor: g.floor,
            key: vec![Place {
                at: 0.0,
                place: g.place,
                yaw: Some(g.yaw),
                pitch: 0.0,
                roll: 0.0,
            }],
        })
        .collect()
}

/// Someone as they were when a take ended, and into `known` all it learned of items: what they
/// wear is drawn by it.
fn last_seen(
    take: &Take,
    name: &str,
    known: &mut Vec<SessionEvent>,
) -> Option<(EntityKind, ObjectFields)> {
    let mut cast = Cast::default();
    let mut all = Vec::new();
    for (_, entry) in &take.entries {
        if let Entry::Packet { opcode, body } = entry {
            for ev in events(*opcode, body) {
                cast.note(&ev);
                all.push(ev);
            }
        }
    }
    // A creature may have left before the end, and the cast forgets those.
    let guid = cast.find(name).first().copied().or_else(|| {
        let mut then = Cast::default();
        all.iter().find_map(|ev| {
            then.note(ev);
            then.find(name).first().copied()
        })
    })?;
    let mut found: Option<(EntityKind, ObjectFields)> = None;
    for ev in all {
        match ev {
            SessionEvent::ObjectCreate {
                guid: g,
                kind,
                fields,
                ..
            } if g == guid => found = Some((kind, fields)),
            SessionEvent::ObjectValues { guid: g, fields } if g == guid => {
                if let Some((_, so_far)) = &mut found {
                    so_far.merge(fields);
                }
            }
            SessionEvent::ItemTemplate { .. } => known.push(ev),
            _ => {}
        }
    }
    found
}

fn by_model(model: u32) -> ObjectFields {
    ObjectFields::from_pairs(&[
        (field::LEVEL, 60),
        (field::FACTION, 35),
        (field::MODEL, model),
        (field::OWN_MODEL, model),
        (field::SCALE, 1f32.to_bits()),
    ])
    .into_created(ObjectType::Unit)
}

/// The guest, well, on their feet, weapons away and minding nobody, and their name.
fn enter(
    guest: &Guest,
    guid: u64,
    (kind, mut fields): (EntityKind, ObjectFields),
) -> [SessionEvent; 3] {
    let mut given = vec![
        (field::TARGET, 0),
        (field::TARGET + 1, 0),
        (field::HEALTH, 100),
        (field::MAX_HEALTH, 100),
        (field::FLAGS, 0),
        (field::MOUNT, guest.mount),
        (field::STANCE, 0),
        (field::DYNAMIC, 0),
        (field::CHANNEL, 0),
        (field::STATE, guest.state),
        (field::IN_HAND, 0),
    ];
    given.extend(field::AURAS.map(|aura| (aura, 0)));
    given.extend(guest.without.iter().map(|&slot| (worn(slot), 0)));
    if let Some([skin, face, hair, colour, beard]) = guest.look {
        given.push((field::LOOKS, u32::from_le_bytes([skin, face, hair, colour])));
        given.push((field::BEARD, u32::from(beard)));
    }
    if let Some(scale) = guest.scale {
        given.push((field::SCALE, scale.to_bits()));
    }
    fields.merge(ObjectFields::from_pairs(&given));
    let name = SessionEvent::PlayerName {
        guid,
        name: guest.who.clone(),
        race: u32::from(fields.unit_race().unwrap_or(0)),
        gender: u32::from(fields.unit_gender().unwrap_or(0)),
        class: 1,
    };
    let body = SessionEvent::ObjectCreate {
        guid,
        kind,
        display_id: fields.unit_displayid().map(|id| id as u32),
        position: guest.place,
        orientation: guest.yaw.to_radians(),
        scale: fields.object_scale_x().unwrap_or(1.0),
        speeds: None,
        mover: None,
        transport_progress: None,
        transport: None,
        spline: None,
        fields,
    };
    // The client gives legs only to those it has heard move.
    let stand = SessionEvent::UnitMove {
        guid,
        position: guest.place,
        orientation: guest.yaw.to_radians(),
        flags: 0,
        pitch: 0.0,
        time: 0,
        verb: RelayVerb::Heartbeat,
        fall_time: 0,
        jump: None,
        transport: None,
    };
    [name, body, stand]
}

#[cfg(test)]
mod tests {
    use super::*;

    fn shot(more: &str) -> Shot {
        let key = "[[key]]\nat = 0\nlook = [0, 0, 0]\ndistance = 1\nangle = 0\nheight = 0";
        Shot::parse(&format!("seconds = 1\n{key}\n{more}")).unwrap()
    }

    #[test]
    fn a_creature_needs_no_take() {
        let shot = shot(
            "[[guest]]\nwho = \"Rex\"\nmodel = 8570\nplace = [1, 2, 3]\nyaw = 90\nscale = 2\nmount = 5\n\
             look = [1, 2, 3, 4, 5]",
        );
        let events = arrive(&shot).unwrap();
        let mut cast = Cast::default();
        events.iter().for_each(|ev| cast.note(ev));
        assert_eq!(cast.find("Rex"), [FIRST]);
        let SessionEvent::ObjectCreate {
            display_id,
            position,
            scale,
            fields,
            ..
        } = &events[1]
        else {
            panic!("{events:?}");
        };
        assert_eq!(
            (*display_id, *position, *scale),
            (Some(8570), [1.0, 2.0, 3.0], 2.0)
        );
        assert_eq!(fields.unit_mount_display_id(), 5);
        assert_eq!(
            (fields.player_hair_style(), fields.player_facial_hair()),
            (Some(3), Some(5))
        );
    }

    #[test]
    fn a_guest_stays_put_unless_a_path_carries_them() {
        let guest = "[[guest]]\nwho = \"Rex\"\nmodel = 1\nplace = [1, 2, 3]\nground = true\n";
        let kept = places(&shot(guest));
        assert_eq!(
            (kept.len(), kept[0].at(9.0).place, kept[0].ground),
            (1, [1.0, 2.0, 3.0], true)
        );
        let path = "[[path]]\nwho = \"Rex\"\nkey = [{ at = 0, place = [0, 0, 0] }]";
        assert!(places(&shot(&format!("{guest}{path}"))).is_empty());
    }

    #[test]
    fn a_take_without_them_says_so() {
        let shot = shot("[[guest]]\nwho = \"Bo\"\ntake = \"nowhere.take\"\nplace = [0, 0, 0]");
        assert!(arrive(&shot).is_err());
    }
}
