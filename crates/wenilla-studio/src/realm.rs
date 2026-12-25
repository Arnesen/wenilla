//! The studio realm as the director reaches it: always this machine, never another one.
//!
//! The game-master account the director uses can do anything on the server it logs in to, so the
//! addresses are constants and not settings: there is no way to point it at a realm people play on.

use std::io::{Read, Write};
use std::net::TcpStream;
use std::path::Path;
use std::time::Duration;

use anyhow::{bail, Context, Result};
use base64::Engine;

pub const REALMD: &str = "127.0.0.1:3724";
pub const MANGOSD: &str = "127.0.0.1:8085";
const SOAP: &str = "127.0.0.1:7878";

/// An account's name and password. It never prints: `Debug` is not derived on purpose.
#[derive(Clone)]
pub struct Login {
    pub account: String,
    pub password: String,
}

impl Login {
    /// The director's account, from the `.env` that `studioctl up` wrote in wenilla-realm.
    pub fn from_env_file(path: &Path) -> Result<Self> {
        let text = std::fs::read_to_string(path)
            .with_context(|| format!("reading {} (run `studioctl up` first)", path.display()))?;
        let get = |key: &str| {
            text.lines()
                .filter_map(|l| l.split_once('='))
                .find(|(k, _)| k.trim() == key)
                .map(|(_, v)| v.trim().to_string())
                .filter(|v| !v.is_empty())
                .with_context(|| format!("{} has no {key}", path.display()))
        };
        Ok(Self {
            account: get("STUDIO_ACCOUNT")?,
            password: get("STUDIO_PASSWORD")?,
        })
    }
}

/// Run one console command and return what the server printed.
pub fn console(login: &Login, command: &str) -> Result<String> {
    let body = format!(
        "<?xml version=\"1.0\" encoding=\"utf-8\"?>\
         <SOAP-ENV:Envelope xmlns:SOAP-ENV=\"http://schemas.xmlsoap.org/soap/envelope/\" \
         xmlns:ns1=\"urn:MaNGOS\"><SOAP-ENV:Body><ns1:executeCommand><command>{}</command>\
         </ns1:executeCommand></SOAP-ENV:Body></SOAP-ENV:Envelope>",
        escape(command)
    );
    let auth = base64::engine::general_purpose::STANDARD
        .encode(format!("{}:{}", login.account, login.password));
    // The command's name only: a password may be among its arguments.
    let what = command
        .split_whitespace()
        .take(3)
        .collect::<Vec<_>>()
        .join(" ");
    let mut s = TcpStream::connect(SOAP)
        .context("the studio realm's console does not answer (is it up?)")?;
    s.set_read_timeout(Some(Duration::from_secs(60)))?;
    write!(
        s,
        "POST / HTTP/1.0\r\nHost: {SOAP}\r\nAuthorization: Basic {auth}\r\n\
         Content-Type: text/xml; charset=utf-8\r\nSOAPAction: urn:MaNGOS#executeCommand\r\n\
         Content-Length: {}\r\n\r\n{body}",
        body.len()
    )?;
    let mut raw = Vec::new();
    let read = s.read_to_end(&mut raw);
    let text = String::from_utf8_lossy(&raw);
    // `account set password` works and then closes the connection without a reply, and only it.
    if raw.is_empty() && command.starts_with("account set password ") {
        return Ok(String::new());
    }
    read.with_context(|| format!("`{what}`"))?;
    reply(&text).with_context(|| format!("`{what}`"))
}

fn reply(text: &str) -> Result<String> {
    if text.starts_with("HTTP/1.1 401") || text.starts_with("HTTP/1.0 401") {
        bail!("the realm refused the director's account");
    }
    if let Some(fault) = between(text, "<faultstring>", "</faultstring>") {
        bail!("{}", unescape(fault.trim()));
    }
    match between(text, "<result>", "</result>") {
        Some(r) => Ok(unescape(r).trim().to_string()),
        None => bail!(
            "an answer the director does not understand: {}",
            text.chars().take(600).collect::<String>()
        ),
    }
}

fn between<'a>(s: &'a str, open: &str, close: &str) -> Option<&'a str> {
    let rest = &s[s.find(open)? + open.len()..];
    Some(&rest[..rest.find(close)?])
}

fn escape(s: &str) -> String {
    s.replace('&', "&amp;")
        .replace('<', "&lt;")
        .replace('>', "&gt;")
}

fn unescape(s: &str) -> String {
    s.replace("&#xD;", "")
        .replace("&#xA;", "\n")
        .replace("&lt;", "<")
        .replace("&gt;", ">")
        .replace("&quot;", "\"")
        .replace("&apos;", "'")
        .replace("&amp;", "&")
}

/// How well dressed a bot is, or `None` when it is not online with its wits about it. Asking
/// anything more of a bot in that state can bring the server down.
pub fn gear_score(login: &Login, bot: &str) -> Result<Option<u32>> {
    Ok(read_gear_score(&console(
        login,
        &format!("rndbot do {bot} who"),
    )?))
}

/// `... (60 lvl), 512 GS (...)`, under the colour codes the server puts around each number.
fn read_gear_score(who: &str) -> Option<u32> {
    let mut plain = String::new();
    let mut rest = who;
    while let Some(at) = rest.find('|') {
        plain.push_str(&rest[..at]);
        rest = &rest[at + 1..];
        let code = match rest.as_bytes().first() {
            Some(b'c') => 9,
            Some(_) => 1,
            None => 0,
        };
        rest = rest.get(code..).unwrap_or("");
    }
    plain.push_str(rest);
    let before = &plain[..plain.find(" GS")?];
    before.rsplit(' ').next()?.parse().ok()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn a_reply_a_fault_and_a_refusal_are_told_apart() {
        let ok = "HTTP/1.1 200 OK\r\n\r\n<a><result>Bot created: Ada&#xD;\n</result></a>";
        assert_eq!(reply(ok).unwrap(), "Bot created: Ada");
        let no =
            "HTTP/1.1 500 x\r\n\r\n<faultstring>There is no &lt;such&gt; command</faultstring>";
        assert_eq!(
            reply(no).unwrap_err().to_string(),
            "There is no <such> command"
        );
        assert!(reply("HTTP/1.1 401 Unauthorized\r\n\r\n").is_err());
        assert!(reply("").is_err());
    }

    #[test]
    fn a_command_survives_the_envelope() {
        assert_eq!(unescape(&escape("say <b> & \"q\"")), "say <b> & \"q\"");
    }

    #[test]
    fn a_gear_score_is_read_through_the_colours() {
        let who = "do: Ada - |h|cffffffffprotection (|h|cff00ff0011|h|cffffffff/|h|cff00ff005)|r \
                   warrior (|h|cff00ff0060|h|cffffffff lvl), |h|cff00ff00512|h|cffffffff GS (), ";
        assert_eq!(read_gear_score(who), Some(512));
        assert_eq!(read_gear_score("do: Ada - Bot has no AI"), None);
        assert_eq!(read_gear_score("do: Ada - do requires a bot"), None);
    }
}
