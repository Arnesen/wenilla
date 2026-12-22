//! The frames a message-frame pass has to look at.

use crate::layout::Rect;
use crate::script::Model;
use crate::widget::FrameHandle;

/// Every resolved frame whose kind updates itself, and its rect, both message classes among them,
/// hidden ones included: the arena's short list, where `frame_rects` holds the whole interface.
pub(super) fn framed(model: &Model) -> impl Iterator<Item = (&FrameHandle, &Rect)> {
    model
        .arena
        .walked_kinds()
        .iter()
        .filter_map(move |fh| Some((fh, model.frame_rects.get(fh)?)))
}

#[cfg(test)]
mod tests {
    use crate::script::UiScript;
    use crate::widget::FrameHandle;

    /// The short list names the very message frames the whole-interface scan did.
    #[test]
    fn it_holds_every_resolved_message_frame() {
        let mut s = UiScript::new().unwrap();
        s.run(
            r#"
            for i, kind in ipairs({"Frame", "ScrollingMessageFrame", "MessageFrame", "Button",
                                   "ScrollingMessageFrame", "StatusBar"}) do
              local f = CreateFrame(kind, "F" .. i)
              f:SetPoint("TOPLEFT", 10 * i, 0); f:SetWidth(100); f:SetHeight(50)
            end
            F5:Hide()
            CreateFrame("ScrollingMessageFrame", "Unplaced")
        "#,
        )
        .unwrap();
        s.resolve();
        let model = s.model_ref();
        let messages = |rows: Vec<(FrameHandle, crate::layout::Rect)>| {
            let mut names: Vec<_> = rows
                .into_iter()
                .filter_map(|(fh, r)| {
                    let f = model.arena.frame(fh)?;
                    f.kind_state.message_lines()?;
                    Some((f.name.clone(), format!("{r:?}")))
                })
                .collect();
            names.sort();
            names
        };
        let all = messages(model.frame_rects.iter().map(|(&h, &r)| (h, r)).collect());
        let short = messages(super::framed(&model).map(|(&h, &r)| (h, r)).collect());
        assert!(all.len() >= 2, "{all:?}");
        assert_eq!(short, all);
    }
}
