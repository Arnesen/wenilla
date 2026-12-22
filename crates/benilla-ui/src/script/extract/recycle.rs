//! Last frame's render list, taken apart for this frame's: its buffer and its strings. A steady
//! interface extracts the same paths and texts every frame, and without this each one is an
//! allocation made to be compared and freed.

use crate::order::ZTarget;
use crate::script::{ExtractedQuad, QuadContent};

/// The strings of a spent list, last entry's first, so popping hands each entry of a like list a
/// string that already fits.
#[derive(Default)]
pub(super) struct Strings(Vec<String>);

impl Strings {
    /// A copy of `s` in a spent string's allocation.
    pub(super) fn copy(&mut self, s: &Option<String>) -> Option<String> {
        let s = s.as_deref()?;
        Some(match self.0.pop() {
            Some(mut spent) => {
                spent.clear();
                spent.push_str(s);
                spent
            }
            None => s.to_owned(),
        })
    }
}

/// `old` emptied, with room for `n` entries, and the strings it held.
pub(super) fn take_apart(mut old: Vec<ExtractedQuad>, n: usize) -> (Vec<ExtractedQuad>, Strings) {
    let mut strings = Vec::with_capacity(old.len());
    for eq in old.iter_mut().rev() {
        // The reverse of the order the extract copies them in.
        match &mut eq.content {
            QuadContent::Texture { path, .. } => strings.extend(path.take()),
            // A region's; a message frame's lines are not copied through here.
            QuadContent::Text { text, font, .. } if matches!(eq.target, ZTarget::Region(_)) => {
                strings.extend(font.take());
                strings.extend(text.take());
            }
            _ => {}
        }
    }
    old.clear();
    old.reserve(n);
    (old, Strings(strings))
}

#[cfg(test)]
mod tests {
    use crate::script::UiScript;

    use super::*;

    const UI: &str = r#"
        f = CreateFrame("Frame", "F")
        f:SetPoint("TOPLEFT", 0, 0); f:SetWidth(200); f:SetHeight(100)
        for i = 1, 6 do
          local t = f:CreateTexture("T" .. i, "ARTWORK")
          t:SetTexture("Interface\\Art\\" .. i); t:SetAllPoints()
          local s = f:CreateFontString("S" .. i, "OVERLAY")
          s:SetFont("Fonts\\FRIZQT__.TTF", 10 + i); s:SetText("line " .. i); s:SetAllPoints()
        end
        CreateFrame("ScrollingMessageFrame", "CF")
        CF:SetPoint("BOTTOMLEFT", 0, 0); CF:SetWidth(300); CF:SetHeight(100)
        CF:AddMessage("hello", 1, 1, 1)
    "#;

    /// Whatever the spent list held, the new one reads as a fresh extract does.
    #[test]
    fn a_reused_list_equals_a_fresh_one() {
        let mut script = UiScript::new().unwrap();
        script.run(UI).unwrap();
        script.resolve();
        let mut held = script.extract();
        for step in [
            "",
            "S3:SetText('a much longer line than the one before it')",
            "S3:SetText('x') T2:SetTexture(1, 0, 0)",
            "S1:SetText(nil) T5:Hide() CF:AddMessage('there', 1, 1, 1)",
            "f:Hide()",
            "f:Show() T5:Show() S1:SetText('back')",
        ] {
            script.run(step).unwrap();
            script.resolve();
            let fresh = script.extract();
            held = script.extract_reusing(held);
            assert_eq!(held, fresh, "after {step:?}");
        }
        assert!(held.len() > 12);
    }

    #[test]
    fn a_like_list_takes_its_own_strings_back() {
        let mut script = UiScript::new().unwrap();
        script.run(UI).unwrap();
        script.resolve();
        let text_at = |list: &[ExtractedQuad]| {
            list.iter()
                // A message frame's line is no string of the list's.
                .filter(|q| matches!(q.target, ZTarget::Region(_)))
                .find_map(|q| match &q.content {
                    QuadContent::Text { text: Some(t), .. } => Some(t.as_ptr()),
                    _ => None,
                })
                .expect("a text")
        };
        let first = script.extract();
        let (list, text) = (first.as_ptr(), text_at(&first));
        let second = script.extract_reusing(first);
        assert_eq!((second.as_ptr(), text_at(&second)), (list, text));
    }

    #[test]
    fn a_spent_string_is_overwritten_whole() {
        let mut strings = Strings(vec!["something longer".into()]);
        assert_eq!(strings.copy(&None), None);
        assert_eq!(strings.copy(&Some("ab".into())).as_deref(), Some("ab"));
        assert_eq!(strings.copy(&Some("cd".into())).as_deref(), Some("cd"));
    }
}
