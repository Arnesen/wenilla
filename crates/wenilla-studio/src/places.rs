//! Where everyone in a take stands at one moment: what a camera has to be planned from.

use std::collections::HashMap;

use benilla_protocol::messages::parse_server_with_tail;
use benilla_protocol::{decode, SessionEvent};
use wenilla_take::{Entry, Take};

/// One character or creature.
#[derive(Debug, Clone, PartialEq)]
pub struct Place {
    pub name: String,
    pub at: [f32; 3],
    pub moving: bool,
}

/// A walk under way: from where, through which points, when it began and how long it takes.
struct Walk {
    points: Vec<[f32; 3]>,
    began: f64,
    lasts: f64,
}

impl Walk {
    fn at(&self, now: f64) -> [f32; 3] {
        let gap = |w: &[[f32; 3]]| {
            let d: [f32; 3] = std::array::from_fn(|i| w[1][i] - w[0][i]);
            (d[0] * d[0] + d[1] * d[1] + d[2] * d[2]).sqrt()
        };
        let whole: f32 = self.points.windows(2).map(gap).sum();
        let part = if self.lasts > 0.0 {
            ((now - self.began) / self.lasts).clamp(0.0, 1.0) as f32
        } else {
            1.0
        };
        let mut left = whole * part;
        for w in self.points.windows(2) {
            let d = gap(w);
            if left <= d && d > 0.0 {
                return std::array::from_fn(|i| w[0][i] + (w[1][i] - w[0][i]) * left / d);
            }
            left -= d;
        }
        *self.points.last().expect("a walk has its start")
    }
}

/// Everyone in view at second `now`, by name; creatures of one name are listed one by one.
pub fn places(take: &Take, now: f64) -> Vec<Place> {
    let mut names: HashMap<u64, String> = HashMap::new();
    let mut templates: HashMap<u32, String> = HashMap::new();
    let mut entries: HashMap<u64, u32> = HashMap::new();
    let mut still: HashMap<u64, [f32; 3]> = HashMap::new();
    let mut walks: HashMap<u64, Walk> = HashMap::new();
    for (micros, entry) in &take.entries {
        let at = *micros as f64 / 1e6;
        let Entry::Packet { opcode, body } = entry else {
            continue;
        };
        let events = parse_server_with_tail(*opcode, body)
            .map(|(packet, _)| decode(packet))
            .unwrap_or_default();
        for ev in events {
            match ev {
                // The answers to a name's question arrive after its owner, so they count at once.
                SessionEvent::PlayerName { guid, name, .. } => {
                    names.insert(guid, name);
                }
                SessionEvent::CreatureName {
                    entry,
                    name: Some(name),
                    ..
                } => {
                    templates.insert(entry, name);
                }
                _ if at > now => {}
                SessionEvent::ObjectCreate {
                    guid,
                    fields,
                    position,
                    ..
                } => {
                    if let Some(entry) = fields.object_entry() {
                        entries.insert(guid, entry);
                    }
                    walks.remove(&guid);
                    still.insert(guid, position);
                }
                SessionEvent::UnitMove { guid, position, .. }
                | SessionEvent::ObjectMove { guid, position, .. } => {
                    walks.remove(&guid);
                    still.insert(guid, position);
                }
                SessionEvent::MonsterMove {
                    guid,
                    transport: None,
                    start,
                    path,
                    stop,
                    duration_ms,
                    ..
                } => {
                    let mut points = vec![start];
                    if !stop {
                        points.extend(path);
                    }
                    still.insert(guid, start);
                    walks.insert(
                        guid,
                        Walk {
                            points,
                            began: at,
                            lasts: f64::from(duration_ms) / 1000.0,
                        },
                    );
                }
                SessionEvent::ObjectDestroyed(guid) => {
                    still.remove(&guid);
                }
                SessionEvent::ObjectsRemoved(gone) => {
                    for guid in gone {
                        still.remove(&guid);
                    }
                }
                SessionEvent::Worldport { .. } => still.clear(),
                _ => {}
            }
        }
    }
    let mut out: Vec<Place> = still
        .into_iter()
        .filter(|(guid, _)| *guid != take.header.self_guid)
        .filter_map(|(guid, at)| {
            let name = names
                .get(&guid)
                .or_else(|| templates.get(entries.get(&guid)?))?
                .clone();
            let walk = walks.get(&guid);
            Some(Place {
                name,
                at: walk.map_or(at, |w| w.at(now)),
                moving: walk.is_some_and(|w| w.points.len() > 1 && now < w.began + w.lasts),
            })
        })
        .collect();
    out.sort_by(|a, b| {
        a.name
            .cmp(&b.name)
            .then(a.at.partial_cmp(&b.at).unwrap_or(std::cmp::Ordering::Equal))
    });
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_walk_is_followed_along_its_path_at_an_even_pace() {
        let walk = Walk {
            points: vec![[0.0; 3], [10.0, 0.0, 0.0], [10.0, 30.0, 0.0]],
            began: 5.0,
            lasts: 4.0,
        };
        assert_eq!(walk.at(4.0), [0.0; 3]);
        assert_eq!(walk.at(6.0), [10.0, 0.0, 0.0]);
        assert_eq!(walk.at(7.0), [10.0, 10.0, 0.0]);
        assert_eq!(walk.at(60.0), [10.0, 30.0, 0.0]);
        let halt = Walk {
            points: vec![[1.0; 3]],
            began: 0.0,
            lasts: 0.0,
        };
        assert_eq!(halt.at(9.0), [1.0; 3]);
    }
}
