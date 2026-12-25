//! A scene: who is in it and what happens, as TOML.
//!
//! ```toml
//! [[bot]]
//! name = "Brannoc"
//! class = "warrior"
//! race = "human"
//! gender = "male"
//! role = "tank"
//!
//! [[step]]
//! gm = ".gm visible off"     # said in game by the director's game master
//! [[step]]
//! wait = 5.0                 # seconds, before anything else in the same step
//! console = "rndbot do Brannoc stay"
//! [[step]]
//! slay = 11671               # kill every creature of this entry in view
//! [[step]]
//! mark = "pull"              # a note in the take, for shots to be timed from
//! target = 11982             # the creature "my target" means in the order
//! order = "attack my target" # said to the group
//! ```
//!
//! A step with several of these does them in the order they are listed in [`Step`].

use std::path::Path;

use anyhow::{bail, Context, Result};
use serde::Deserialize;

#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Scene {
    #[serde(default)]
    pub bot: Vec<Bot>,
    pub step: Vec<Step>,
}

/// One bot. The words are the server's (`rndbot create`), checked here only for what would break
/// the command line.
#[derive(Debug, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Bot {
    pub name: String,
    pub class: String,
    pub race: String,
    pub gender: String,
    pub role: String,
    #[serde(default = "sixty")]
    pub level: u8,
    #[serde(default = "best")]
    pub gear: String,
}

fn sixty() -> u8 {
    60
}

fn best() -> String {
    "best".into()
}

#[derive(Debug, Default, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Step {
    #[serde(default)]
    pub wait: f32,
    pub mark: Option<String>,
    pub gm: Option<String>,
    pub console: Option<String>,
    /// Kill every creature of this entry in view.
    pub slay: Option<u32>,
    /// Target the first creature of this entry in view, for the orders that say "my target".
    pub target: Option<u32>,
    /// Said to the group, which is how a player orders bots about.
    pub order: Option<String>,
}

impl Scene {
    pub fn open(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading the scene {}", path.display()))?;
        Self::parse(&text).with_context(|| format!("{}", path.display()))
    }

    pub fn parse(text: &str) -> Result<Self> {
        let scene: Self = toml::from_str(text)?;
        for b in &scene.bot {
            for word in [&b.name, &b.class, &b.race, &b.gender, &b.role, &b.gear] {
                if word.is_empty() || !word.chars().all(|c| c.is_ascii_alphabetic()) {
                    bail!("{}: `{word}` must be one word of plain letters", b.name);
                }
            }
        }
        if scene.bot.len() > 39 {
            bail!("a raid is 40, and the director is one of them");
        }
        for s in &scene.step {
            if !(0.0..=3600.0).contains(&s.wait) {
                bail!("`wait` is in seconds, up to an hour; got {}", s.wait);
            }
            // The console's packet debugging takes the world server down.
            let debug = |c: &Option<String>| {
                c.as_deref()
                    .is_some_and(|c| c.trim_start_matches('.').trim().starts_with("debug"))
            };
            if debug(&s.console) || debug(&s.gm) {
                bail!("`debug` commands can crash the world server");
            }
        }
        Ok(scene)
    }
}

impl Bot {
    /// The console command that makes this character.
    pub fn create(&self) -> String {
        format!(
            "rndbot create name={} class={} race={} gender={} level={} role={} gear={} login=1",
            self.name, self.class, self.race, self.gender, self.level, self.role, self.gear
        )
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    const BOT: &str =
        "[[bot]]\nname='Ada'\nclass='mage'\nrace='gnome'\ngender='female'\nrole='dps'\n";

    #[test]
    fn a_scene_reads_and_makes_its_bots() {
        let s = Scene::parse(&format!("{BOT}[[step]]\nwait=2.5\nmark='pull'\n")).unwrap();
        assert_eq!(
            s.bot[0].create(),
            "rndbot create name=Ada class=mage race=gnome gender=female level=60 role=dps \
             gear=best login=1"
        );
        assert_eq!(s.step[0].mark.as_deref(), Some("pull"));
    }

    #[test]
    fn what_the_server_must_not_be_sent_is_refused() {
        assert!(Scene::parse(&format!("{}[[step]]\n", BOT.replace("Ada", "Ada login=0"))).is_err());
        assert!(Scene::parse("[[step]]\nconsole='debug dbscript 1'\n").is_err());
        assert!(Scene::parse("[[step]]\ngm='.debug packetlog'\n").is_err());
        assert!(Scene::parse("[[step]]\nwait=-1\n").is_err());
        assert!(Scene::parse("[[step]]\nsay='hi'\n").is_err());
    }
}
