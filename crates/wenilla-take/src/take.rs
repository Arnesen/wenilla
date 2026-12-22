//! A take: one world session as the server sent it, so a fight that happened once can be filmed
//! any number of times.
//!
//! Layout, all integers little-endian:
//!
//! ```text
//! "WTAKE1\n"   magic
//! u32, bytes   the header, as JSON
//! then until the end of the file, one entry after another:
//!   u64        microseconds since the take began
//!   u16        the server opcode, or `MARK` for a note of the director's
//!   u32, bytes the packet's body, or the note's text
//! ```
//!
//! The file is only ever appended to, so a recording cut short is a shorter take: a reader stops at
//! the first incomplete entry.

use std::io::{BufWriter, Read, Write};
use std::path::Path;

use anyhow::{bail, Context, Result};
use serde::{Deserialize, Serialize};

const MAGIC: &[u8; 7] = b"WTAKE1\n";

/// The opcode of a director's note. No server packet has it: 1.12.1's opcodes end below `0x0500`.
const MARK: u16 = 0xffff;

/// The largest entry a reader believes, above the 23-bit size a server frame can carry. A larger
/// one is a damaged file, and its length must not be allocated.
const MAX_BODY: usize = 1 << 23;

/// Whose session it was.
#[derive(Debug, Clone, PartialEq, Eq, Serialize, Deserialize)]
pub struct Header {
    /// The recording character: the client must be told who it is before the first packet.
    pub self_guid: u64,
    pub name: String,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Entry {
    /// A packet's opcode and body, as they crossed the wire after the header was decrypted.
    Packet { opcode: u16, body: Vec<u8> },
    /// A note the director left, such as `pull`: what a shot can be timed from.
    Mark(String),
}

/// Appends entries to a take file.
pub struct TakeWriter<W: Write> {
    out: W,
}

impl TakeWriter<BufWriter<std::fs::File>> {
    /// Create the file at `path`. An existing take is never overwritten: it may be the only one.
    pub fn create(path: &Path, header: &Header) -> Result<Self> {
        let file = std::fs::File::options()
            .write(true)
            .create_new(true)
            .open(path)
            .with_context(|| format!("creating the take {}", path.display()))?;
        Self::new(BufWriter::new(file), header)
    }
}

impl<W: Write> TakeWriter<W> {
    pub fn new(mut out: W, header: &Header) -> Result<Self> {
        let json = serde_json::to_vec(header)?;
        out.write_all(MAGIC)?;
        out.write_all(&u32::try_from(json.len())?.to_le_bytes())?;
        out.write_all(&json)?;
        Ok(Self { out })
    }

    pub fn packet(&mut self, micros: u64, opcode: u16, body: &[u8]) -> Result<()> {
        self.entry(micros, opcode, body)
    }

    pub fn mark(&mut self, micros: u64, note: &str) -> Result<()> {
        self.entry(micros, MARK, note.as_bytes())
    }

    fn entry(&mut self, micros: u64, opcode: u16, body: &[u8]) -> Result<()> {
        self.out.write_all(&micros.to_le_bytes())?;
        self.out.write_all(&opcode.to_le_bytes())?;
        self.out
            .write_all(&u32::try_from(body.len())?.to_le_bytes())?;
        self.out.write_all(body)?;
        Ok(())
    }

    pub fn flush(&mut self) -> Result<()> {
        Ok(self.out.flush()?)
    }
}

/// A whole take in memory, its entries in the order they arrived.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Take {
    pub header: Header,
    /// `(microseconds since the start, what happened)`.
    pub entries: Vec<(u64, Entry)>,
}

impl Take {
    pub fn open(path: &Path) -> Result<Self> {
        let bytes =
            std::fs::read(path).with_context(|| format!("reading the take {}", path.display()))?;
        Self::parse(&bytes).with_context(|| format!("{}", path.display()))
    }

    pub fn parse(mut bytes: &[u8]) -> Result<Self> {
        let mut magic = [0u8; MAGIC.len()];
        if bytes.read_exact(&mut magic).is_err() || &magic != MAGIC {
            bail!("not a take file (or from another version of the studio)");
        }
        let len = u32_at(&mut bytes).context("the take has no header")? as usize;
        let json = chunk(&mut bytes, len).context("the take's header is cut short")?;
        let header = serde_json::from_slice(json).context("the take's header")?;
        let mut entries = Vec::new();
        while let Some(entry) = next_entry(&mut bytes)? {
            entries.push(entry);
        }
        Ok(Self { header, entries })
    }

    /// Seconds from the start to the last entry.
    pub fn seconds(&self) -> f64 {
        self.entries.last().map_or(0.0, |(at, _)| secs(*at))
    }

    /// The director's notes, as `(seconds, text)`.
    pub fn marks(&self) -> impl Iterator<Item = (f64, &str)> {
        self.entries.iter().filter_map(|(at, e)| match e {
            Entry::Mark(text) => Some((secs(*at), text.as_str())),
            Entry::Packet { .. } => None,
        })
    }

    /// When the note `name` was first left.
    pub fn mark(&self, name: &str) -> Option<f64> {
        self.marks().find(|(_, t)| *t == name).map(|(at, _)| at)
    }
}

fn secs(micros: u64) -> f64 {
    micros as f64 / 1e6
}

/// The next entry, or `None` at the end or at an entry the recording did not finish.
fn next_entry(bytes: &mut &[u8]) -> Result<Option<(u64, Entry)>> {
    let Some(at) = chunk(bytes, 8) else {
        return Ok(None);
    };
    let at = u64::from_le_bytes(at.try_into()?);
    let Some(opcode) = chunk(bytes, 2) else {
        return Ok(None);
    };
    let opcode = u16::from_le_bytes(opcode.try_into()?);
    let Some(len) = u32_at(bytes) else {
        return Ok(None);
    };
    if len as usize > MAX_BODY {
        bail!("the take is damaged: an entry claims {len} bytes");
    }
    let Some(body) = chunk(bytes, len as usize) else {
        return Ok(None);
    };
    let entry = if opcode == MARK {
        Entry::Mark(String::from_utf8_lossy(body).into_owned())
    } else {
        Entry::Packet {
            opcode,
            body: body.to_vec(),
        }
    };
    Ok(Some((at, entry)))
}

fn u32_at(bytes: &mut &[u8]) -> Option<u32> {
    chunk(bytes, 4).map(|b| u32::from_le_bytes([b[0], b[1], b[2], b[3]]))
}

/// The next `n` bytes, or `None` (taking nothing) when fewer are left.
fn chunk<'a>(bytes: &mut &'a [u8], n: usize) -> Option<&'a [u8]> {
    let (head, tail) = bytes.split_at_checked(n)?;
    *bytes = tail;
    Some(head)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn header() -> Header {
        Header {
            self_guid: 7,
            name: "Lens".into(),
        }
    }

    fn sample() -> Vec<u8> {
        let mut out = Vec::new();
        let mut w = TakeWriter::new(&mut out, &header()).unwrap();
        w.packet(0, 0x0236, &[1, 2, 3]).unwrap();
        w.mark(1_500_000, "pull").unwrap();
        w.packet(2_000_000, 0x00a9, &[]).unwrap();
        out
    }

    #[test]
    fn a_take_reads_back_as_it_was_written() {
        let take = Take::parse(&sample()).unwrap();
        assert_eq!(take.header, header());
        assert_eq!(
            take.entries,
            [
                (
                    0,
                    Entry::Packet {
                        opcode: 0x0236,
                        body: vec![1, 2, 3]
                    }
                ),
                (1_500_000, Entry::Mark("pull".into())),
                (
                    2_000_000,
                    Entry::Packet {
                        opcode: 0x00a9,
                        body: vec![]
                    }
                ),
            ]
        );
        assert_eq!(take.mark("pull"), Some(1.5));
        assert_eq!(take.mark("wipe"), None);
        assert_eq!(take.seconds(), 2.0);
    }

    /// A recording killed mid-write loses its last entry and nothing else, wherever the cut fell.
    #[test]
    fn a_take_cut_short_keeps_every_whole_entry() {
        let whole = sample();
        let last_entry = 8 + 2 + 4;
        for cut in 1..=last_entry {
            let take = Take::parse(&whole[..whole.len() - cut]).unwrap();
            assert_eq!(take.entries.len(), 2, "cut {cut} bytes");
        }
    }

    #[test]
    fn a_damaged_length_is_an_error_and_not_an_allocation() {
        let mut bytes = sample();
        bytes.extend_from_slice(&[0; 8]);
        bytes.extend_from_slice(&[0; 2]);
        bytes.extend_from_slice(&u32::MAX.to_le_bytes());
        assert!(Take::parse(&bytes).is_err());
    }

    #[test]
    fn another_file_is_refused() {
        assert!(Take::parse(b"PK\x03\x04 something else").is_err());
        assert!(Take::parse(b"").is_err());
    }
}
