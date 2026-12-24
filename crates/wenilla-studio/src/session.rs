//! The director's own session on the realm: a game master who stands in the scene, unseen, and
//! writes down every packet the server sends.
//!
//! What the server tells a client depends on where its character is, and some of it only on being
//! asked: names, creature and item templates come as answers to queries. A replay has no server to
//! ask, so everything that comes into view is asked for here, and the answers land in the take.

use std::collections::HashSet;
use std::path::Path;
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::{Arc, Mutex, MutexGuard, PoisonError};
use std::thread::JoinHandle;
use std::time::{Duration, Instant};

use anyhow::{bail, Context, Result};
use benilla_protocol::messages::opcode::{SMSG_PONG, SMSG_WARDEN_DATA};
use benilla_protocol::messages::{
    CharCreateReq, CHAR_CREATE_SUCCESS, CHAT_TYPE_PARTY, CHAT_TYPE_RAID, CHAT_TYPE_WHISPER,
};
use benilla_protocol::{
    EntityKind, ObjectFields, Poll, SessionEvent, WorldReader, WorldSession, WorldWriter,
};
use wenilla_take::{Header, TakeWriter};

use crate::realm::{Login, MANGOSD, REALMD};

/// The server drops a link that says nothing; the client's own keepalive interval.
const PING_EVERY: Duration = Duration::from_secs(30);

type FileTake = TakeWriter<std::io::BufWriter<std::fs::File>>;

/// A take being written, and when it began.
struct Tape {
    take: FileTake,
    start: Instant,
}

impl Tape {
    fn micros(&self, at: Instant) -> Result<u64> {
        Ok(u64::try_from(
            at.saturating_duration_since(self.start).as_micros(),
        )?)
    }
}

/// What the reading thread and the director share.
struct Shared {
    writer: Mutex<WorldWriter>,
    tape: Mutex<Option<Tape>>,
    /// The group's other members, as `(name, guid)`.
    group: Mutex<Vec<(String, u64)>>,
    /// The creatures in view, as `(guid, entry)`, in the order they came.
    creatures: Mutex<Vec<(u64, u32)>>,
    in_world: AtomicBool,
    leaving: AtomicBool,
    /// Why reading stopped, when it did.
    ended: Mutex<Option<String>>,
}

/// A thread that panicked while it held one of these has already failed the recording; the lock's
/// content is still whole.
fn lock<T>(m: &Mutex<T>) -> MutexGuard<'_, T> {
    m.lock().unwrap_or_else(PoisonError::into_inner)
}

pub struct Session {
    shared: Arc<Shared>,
    reader: Option<JoinHandle<()>>,
    pub name: String,
    last_ping: Instant,
    pings: u32,
}

fn connect(login: &Login) -> Result<WorldSession> {
    let logon = benilla_protocol::logon(
        REALMD,
        &login.account,
        &login.password,
        benilla_protocol::auth::LOCALE_TAG_EN_US,
    )
    .context("logging in to the studio realm")?;
    WorldSession::connect(MANGOSD, &login.account, logon.session_key)
        .context("entering the studio's world server")
}

/// Make the director's character if the account has none yet; its name.
pub fn make_character(login: &Login, name: &str) -> Result<String> {
    let mut s = connect(login)?;
    if let Some(c) = s.char_enum()?.into_iter().next() {
        return Ok(c.name);
    }
    // A human mage. Nobody sees it: the take's own character is not filmed.
    let made = s.create_character(&CharCreateReq {
        name: name.into(),
        race: 1,
        class: 8,
        gender: 0,
        skin: 0,
        face: 0,
        hair_style: 0,
        hair_color: 0,
        facial_hair: 0,
    })?;
    if made != CHAR_CREATE_SUCCESS {
        bail!("the realm refused to make {name} (result {made:#04x})");
    }
    Ok(name.into())
}

impl Session {
    /// Log the director's character in. With `take`, every packet from the first one on is
    /// recorded there.
    pub fn enter(login: &Login, take: Option<&Path>) -> Result<Self> {
        let mut s = connect(login)?;
        let me = s
            .char_enum()?
            .into_iter()
            .next()
            .context("the director has no character (run `wenilla-studio setup`)")?;
        let tape = match take {
            Some(path) => Some(Tape {
                take: TakeWriter::create(
                    path,
                    &Header {
                        self_guid: me.guid,
                        name: me.name.clone(),
                    },
                )?,
                start: Instant::now(),
            }),
            None => None,
        };
        s.player_login(me.guid)?;
        s.set_active_mover(me.guid)?;
        let (reader, writer) = s.into_split()?;
        let shared = Arc::new(Shared {
            writer: Mutex::new(writer),
            tape: Mutex::new(tape),
            group: Mutex::new(Vec::new()),
            creatures: Mutex::new(Vec::new()),
            in_world: AtomicBool::new(false),
            leaving: AtomicBool::new(false),
            ended: Mutex::new(None),
        });
        let thread = {
            let shared = Arc::clone(&shared);
            std::thread::spawn(move || {
                let why = match read(reader, me.guid, &shared) {
                    Ok(()) => "logged out".to_string(),
                    Err(e) => format!("{e:#}"),
                };
                *lock(&shared.ended) = Some(why);
            })
        };
        let mut session = Self {
            shared,
            reader: Some(thread),
            name: me.name,
            last_ping: Instant::now(),
            pings: 0,
        };
        let arrived = session.wait_until(Duration::from_secs(30), |s| {
            s.in_world.load(Ordering::Relaxed)
        })?;
        if !arrived {
            bail!("the director logged in but never arrived in the world");
        }
        // A chat line said in the first instant in the world is dropped.
        session.wait(Duration::from_secs(2))?;
        Ok(session)
    }

    /// Say something as the director; a line that starts with a dot is a game-master command.
    pub fn say(&mut self, line: &str) -> Result<()> {
        lock(&self.shared.writer).send_chat(line)
    }

    /// Leave a note in the take.
    pub fn mark(&mut self, note: &str) -> Result<()> {
        if let Some(tape) = lock(&self.shared.tape).as_mut() {
            let at = tape.micros(Instant::now())?;
            tape.take.mark(at, note)?;
        }
        Ok(())
    }

    /// Say something to the group.
    pub fn order(&mut self, line: &str) -> Result<()> {
        let kind = if lock(&self.shared.group).len() > 4 {
            CHAT_TYPE_RAID
        } else {
            CHAT_TYPE_PARTY
        };
        lock(&self.shared.writer).send_message_chat(kind, None, None, line)
    }

    /// Say something to one bot.
    pub fn whisper(&mut self, name: &str, line: &str) -> Result<()> {
        lock(&self.shared.writer).send_message_chat(CHAT_TYPE_WHISPER, None, Some(name), line)
    }

    fn in_view(&self, entry: u32) -> Vec<u64> {
        lock(&self.shared.creatures)
            .iter()
            .filter(|(_, e)| *e == entry)
            .map(|(guid, _)| *guid)
            .collect()
    }

    /// Target the creature of `entry` that came into view last.
    pub fn target(&mut self, entry: u32) -> Result<()> {
        let Some(guid) = self.in_view(entry).last().copied() else {
            bail!("no creature {entry} is in view to target");
        };
        lock(&self.shared.writer).set_selection(guid)
    }

    /// Give a game-master command for every creature of `entry` in view; how many there were.
    pub fn each(&mut self, entry: u32, command: &str) -> Result<usize> {
        let found = self.in_view(entry);
        for guid in &found {
            self.command_on(*guid, command)?;
        }
        Ok(found.len())
    }

    fn member(&self, name: &str) -> Result<u64> {
        lock(&self.shared.group)
            .iter()
            .find(|(n, _)| n == name)
            .map(|(_, guid)| *guid)
            .with_context(|| format!("{name} is not in the group"))
    }

    /// Target the group's member `name`.
    pub fn select(&mut self, name: &str) -> Result<()> {
        let guid = self.member(name)?;
        lock(&self.shared.writer).set_selection(guid)
    }

    /// Kill the group's member `name`.
    pub fn kill(&mut self, name: &str) -> Result<()> {
        let guid = self.member(name)?;
        self.command_on(guid, ".die")
    }

    fn command_on(&mut self, guid: u64, command: &str) -> Result<()> {
        lock(&self.shared.writer).set_selection(guid)?;
        self.say(command)?;
        // The command acts on the selection the server holds when it runs.
        self.wait(Duration::from_millis(100))
    }

    /// Bring everyone in `names` into the director's group, as a raid past five. A bot does not
    /// answer an invitation unprompted; `accept` tells the one named to say yes.
    pub fn gather(&mut self, names: &[&str], accept: impl Fn(&str) -> Result<()>) -> Result<()> {
        // The raid of another scene outlives its recording, and may be full.
        self.wait(Duration::from_secs(1))?;
        let strangers = |s: &Shared| {
            lock(&s.group)
                .iter()
                .any(|(n, _)| !names.contains(&n.as_str()))
        };
        if strangers(&self.shared) {
            lock(&self.shared.writer).group_disband()?;
            lock(&self.shared.group).clear();
            self.wait(Duration::from_secs(1))?;
        }
        for name in names {
            if lock(&self.shared.group).iter().any(|(n, _)| n == name) {
                continue;
            }
            // A bot that was just made is still logging in; until then an invitation is refused.
            let mut joined = false;
            for tried in 0..30 {
                // Idle bots form groups of their own, which only a whisper gets one out of.
                if tried % 5 == 1 {
                    self.whisper(name, "leave")?;
                    self.wait(Duration::from_millis(500))?;
                }
                lock(&self.shared.writer).group_invite(name)?;
                self.wait(Duration::from_millis(200))?;
                accept(name)?;
                joined = self.wait_until(Duration::from_secs(2), |s| {
                    lock(&s.group).iter().any(|(n, _)| n == name)
                })?;
                if joined {
                    break;
                }
            }
            if !joined {
                bail!("{name} did not join the group");
            }
            if lock(&self.shared.group).len() == 4 && names.len() > 4 {
                lock(&self.shared.writer).group_raid_convert()?;
                self.wait(Duration::from_millis(500))?;
            }
        }
        Ok(())
    }

    /// Let time pass, keeping the link alive.
    pub fn wait(&mut self, time: Duration) -> Result<()> {
        self.wait_until(time, |_| false).map(|_| ())
    }

    fn wait_until(&mut self, time: Duration, done: impl Fn(&Shared) -> bool) -> Result<bool> {
        let deadline = Instant::now() + time;
        loop {
            if let Some(why) = lock(&self.shared.ended).as_ref() {
                bail!("the realm closed the director's session: {why}");
            }
            if done(&self.shared) {
                return Ok(true);
            }
            let left = deadline.saturating_duration_since(Instant::now());
            if left.is_zero() {
                return Ok(false);
            }
            if self.last_ping.elapsed() >= PING_EVERY {
                self.last_ping = Instant::now();
                self.pings += 1;
                lock(&self.shared.writer).ping(self.pings, 0)?;
            }
            std::thread::sleep(left.min(Duration::from_millis(10)));
        }
    }

    /// Finish the take and log out.
    pub fn leave(mut self) -> Result<()> {
        if let Some(mut tape) = lock(&self.shared.tape).take() {
            tape.take.flush()?;
        }
        self.shared.leaving.store(true, Ordering::Relaxed);
        lock(&self.shared.writer).logout_request()?;
        let deadline = Instant::now() + Duration::from_secs(25);
        while lock(&self.shared.ended).is_none() && Instant::now() < deadline {
            std::thread::sleep(Duration::from_millis(20));
        }
        if lock(&self.shared.ended).is_none() {
            bail!("the realm never confirmed the logout");
        }
        if let Some(thread) = self.reader.take() {
            let _ = thread.join();
        }
        Ok(())
    }
}

/// Read until the session ends: onto the tape first, then answered.
fn read(mut reader: WorldReader, me: u64, shared: &Shared) -> Result<()> {
    let mut asked = Asked::default();
    loop {
        let poll = reader.poll()?;
        let at = Instant::now();
        let (opcode, body, events) = match poll {
            Poll::Events {
                opcode,
                body,
                events,
                ..
            } => (opcode, body, events),
            Poll::Skipped { opcode, body, .. } => (opcode, body, Vec::new()),
        };
        // The link's own upkeep is no part of the scene.
        if opcode != SMSG_PONG && opcode != SMSG_WARDEN_DATA {
            if let Some(tape) = lock(&shared.tape).as_mut() {
                let at = tape.micros(at)?;
                tape.take.packet(at, opcode, &body)?;
            }
        }
        for ev in events {
            if matches!(ev, SessionEvent::LoggedOut) {
                return Ok(());
            }
            answer(ev, me, shared, &mut asked)?;
        }
    }
}

/// What has been asked for already, so each question goes out once.
#[derive(Default)]
struct Asked {
    names: HashSet<u64>,
    creatures: HashSet<u32>,
    objects: HashSet<u32>,
    items: HashSet<u32>,
    /// Who is a player: the same field numbers mean other things on a creature.
    players: HashSet<u64>,
}

impl Asked {
    /// Ask for the template of everything a player visibly wears.
    fn worn(&mut self, fields: &ObjectFields, w: &mut WorldWriter) -> Result<()> {
        for entry in (0..19).filter_map(|slot| fields.player_visible_item_entry(slot)) {
            if entry != 0 && self.items.insert(entry) {
                w.item_query(entry, 0)?;
            }
        }
        Ok(())
    }
}

fn answer(ev: SessionEvent, me: u64, shared: &Shared, asked: &mut Asked) -> Result<()> {
    match ev {
        SessionEvent::ObjectCreate {
            guid, kind, fields, ..
        } => {
            let entry = fields.object_entry().filter(|e| *e != 0);
            let mut w = lock(&shared.writer);
            match (kind, entry) {
                (EntityKind::Player, _) => {
                    asked.players.insert(guid);
                    if asked.names.insert(guid) {
                        w.name_query(guid)?;
                    }
                    asked.worn(&fields, &mut w)?;
                }
                (EntityKind::Unit, Some(entry)) => {
                    let mut seen = lock(&shared.creatures);
                    if !seen.contains(&(guid, entry)) {
                        seen.push((guid, entry));
                    }
                    if asked.creatures.insert(entry) {
                        w.creature_query(entry, guid)?;
                    }
                }
                (EntityKind::GameObject, Some(entry)) if asked.objects.insert(entry) => {
                    w.gameobject_query(entry, guid)?;
                }
                _ => {}
            }
            if guid == me {
                shared.in_world.store(true, Ordering::Relaxed);
            }
        }
        SessionEvent::ObjectDestroyed(gone) => {
            lock(&shared.creatures).retain(|(guid, _)| *guid != gone);
        }
        SessionEvent::ObjectsRemoved(gone) => {
            lock(&shared.creatures).retain(|(guid, _)| !gone.contains(guid));
        }
        SessionEvent::ObjectValues { guid, fields } if asked.players.contains(&guid) => {
            asked.worn(&fields, &mut lock(&shared.writer))?;
        }
        SessionEvent::Teleport { guid, counter, .. } if guid == me => {
            lock(&shared.writer).teleport_ack(guid, counter)?;
        }
        SessionEvent::Worldport {
            needs_ack: true, ..
        } => lock(&shared.writer).worldport_ack()?,
        SessionEvent::CinematicTriggered { .. } => lock(&shared.writer).complete_cinematic()?,
        SessionEvent::GroupList { members, .. } => {
            *lock(&shared.group) = members.into_iter().map(|m| (m.name, m.guid)).collect();
        }
        SessionEvent::GroupDestroyed => lock(&shared.group).clear(),
        // System lines are how the server answers a command.
        SessionEvent::Chat(m) if m.chat_type == 0x0A => println!("  realm: {}", m.text),
        SessionEvent::Notification { text } => println!("  realm: {text}"),
        SessionEvent::Disconnected { reason, .. } => bail!("{reason}"),
        _ => {}
    }
    Ok(())
}
