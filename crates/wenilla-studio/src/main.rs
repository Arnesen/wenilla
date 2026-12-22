//! `wenilla-studio`: the director. It stages a scene on the studio realm, a second realm that runs
//! on this machine only (`studio/studioctl` in wenilla-realm), and records it as a take the client
//! can film afterwards.
//!
//! ```text
//! wenilla-studio --env ../wenilla-realm/studio/.env setup
//! wenilla-studio --env ../wenilla-realm/studio/.env record scene.toml scene.take
//! wenilla-studio info scene.take
//! ```

mod realm;
mod scene;
mod session;

use std::collections::BTreeMap;
use std::path::{Path, PathBuf};
use std::time::{Duration, Instant};

use anyhow::{bail, Context, Result};
use clap::{Parser, Subcommand};
use wenilla_take::{Entry, Take};

use realm::Login;
use scene::Scene;
use session::Session;

/// The director's character.
const DIRECTOR: &str = "Lens";

#[derive(Parser)]
#[command(about = "Stage and record scenes on the local studio realm")]
struct Args {
    /// The studio realm's `.env`, written by `studioctl up`.
    #[arg(long, default_value = "studio/.env")]
    env: PathBuf,
    #[command(subcommand)]
    run: Run,
}

#[derive(Subcommand)]
enum Run {
    /// Make the director's account and character, and lock the accounts the database ships with.
    Setup,
    /// Run one console command on the studio realm.
    Console { command: Vec<String> },
    /// Play a scene and record it.
    Record { scene: PathBuf, take: PathBuf },
    /// Say what is in a take.
    Info { take: PathBuf },
}

fn main() -> Result<()> {
    let args = Args::parse();
    let login = || Login::from_env_file(&args.env);
    match &args.run {
        Run::Setup => setup(&login()?),
        Run::Console { command } => {
            println!("{}", realm::console(&login()?, &command.join(" "))?);
            Ok(())
        }
        Run::Record { scene, take } => record(&login()?, scene, take),
        Run::Info { take } => info(take),
    }
}

fn setup(login: &Login) -> Result<()> {
    if realm::console(login, "server info").is_err() {
        // The account every fresh database has, with its public password.
        let seeded = Login {
            account: "ADMINISTRATOR".into(),
            password: "ADMINISTRATOR".into(),
        };
        realm::console(
            &seeded,
            &format!("account create {} {}", login.account, login.password),
        )?;
        realm::console(
            &seeded,
            &format!("account set gmlevel {} 3 -1", login.account),
        )?;
        // The level is written to the database in the background.
        let mut tries = 0;
        while let Err(e) = realm::console(login, "server info") {
            tries += 1;
            if tries == 20 {
                return Err(e.context("the director's new account does not work"));
            }
            std::thread::sleep(Duration::from_millis(250));
        }
        for account in ["GAMEMASTER", "MODERATOR", "PLAYER", "ADMINISTRATOR"] {
            // Never used again, so the director's own secret will do.
            let p = &login.password;
            realm::console(login, &format!("account set password {account} {p} {p}"))?;
        }
        println!("made the director's account and locked the seeded ones");
    }
    let name = session::make_character(login, DIRECTOR)?;
    println!("the director is {name}");
    Ok(())
}

fn record(login: &Login, scene: &Path, take: &Path) -> Result<()> {
    let scene = Scene::open(scene)?;
    if take.exists() {
        bail!("{} exists; a take is never overwritten", take.display());
    }
    cast(login, &scene)?;
    let mut session = Session::enter(login, Some(take))?;
    println!("recording as {}", session.name);
    let played = play(login, &scene, &mut session);
    // The take is worth keeping even when the scene went wrong half-way.
    let left = session.leave();
    played?;
    left?;
    info(take)
}

/// Have every bot of the scene online and dressed.
fn cast(login: &Login, scene: &Scene) -> Result<()> {
    for bot in &scene.bot {
        // Bots stay online between takes, until the realm restarts. The realm will not log one in
        // again after that: it looks after those it has just made, so the director makes it anew.
        if realm::gear_score(login, &bot.name)?.is_some() {
            continue;
        }
        let mut said = realm::console(login, &bot.create())?;
        if said.contains("already exists") {
            realm::console(login, &format!("character erase {}", bot.name))?;
            std::thread::sleep(Duration::from_millis(500));
            said = realm::console(login, &bot.create())?;
        }
        if !said.contains("Bot created") {
            bail!("the realm did not make {}: {said}", bot.name);
        }
    }
    // They log in and dress in the background, one after the other.
    let deadline = Instant::now() + Duration::from_secs(120);
    for bot in &scene.bot {
        loop {
            match realm::gear_score(login, &bot.name)? {
                Some(score) if score > 0 => {
                    println!("{} is ready, gear score {score}", bot.name);
                    break;
                }
                _ if Instant::now() > deadline => bail!("{} never got ready", bot.name),
                _ => std::thread::sleep(Duration::from_millis(500)),
            }
        }
    }
    Ok(())
}

fn play(login: &Login, scene: &Scene, session: &mut Session) -> Result<()> {
    let names: Vec<&str> = scene.bot.iter().map(|b| b.name.as_str()).collect();
    session
        .gather(&names, |name| {
            realm::console(login, &format!("rndbot do {name} accept invitation")).map(|_| ())
        })
        .context("gathering the group")?;
    for step in &scene.step {
        session.wait(Duration::from_secs_f32(step.wait))?;
        if let Some(note) = &step.mark {
            println!("mark: {note}");
            session.mark(note)?;
        }
        if let Some(line) = &step.gm {
            println!("gm: {line}");
            session.say(line)?;
        }
        if let Some(command) = &step.console {
            println!("console: {command}");
            println!("  {}", realm::console(login, command)?);
        }
        if let Some(entry) = step.slay {
            println!("slay: {} of {entry}", session.slay(entry)?);
        }
        if let Some(entry) = step.target {
            session.target(entry)?;
        }
        if let Some(line) = &step.order {
            println!("order: {line}");
            session.order(line)?;
        }
    }
    Ok(())
}

fn info(path: &Path) -> Result<()> {
    let take = Take::open(path)?;
    let mut kinds: BTreeMap<u16, (usize, usize)> = BTreeMap::new();
    for (_, entry) in &take.entries {
        if let Entry::Packet { opcode, body } = entry {
            let k = kinds.entry(*opcode).or_default();
            k.0 += 1;
            k.1 += body.len();
        }
    }
    let packets: usize = kinds.values().map(|k| k.0).sum();
    let bytes: usize = kinds.values().map(|k| k.1).sum();
    println!(
        "{}: {:.1} s, {packets} packets, {bytes} bytes, seen by {}",
        path.display(),
        take.seconds(),
        take.header.name
    );
    for (at, note) in take.marks() {
        println!("  {at:8.2} s  {note}");
    }
    let mut kinds: Vec<_> = kinds.into_iter().collect();
    kinds.sort_by_key(|(_, (n, _))| std::cmp::Reverse(*n));
    for (opcode, (n, size)) in kinds.into_iter().take(12) {
        println!(
            "  {n:7}  {size:9} B  {}",
            benilla_protocol::messages::opcode_name(opcode).unwrap_or("?")
        );
    }
    Ok(())
}
