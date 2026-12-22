//! When the splice is worth its while: how many conversions it may take on, and which text it may
//! convert without touching the link spans.

use benilla_ui::script::{ExtractedQuad, QuadContent};
use benilla_ui::widget::FrameHandle;

/// Whether the `changed` entries of `now` are too many to splice: more than `floor`, and more than
/// half the list, past which a full conversion costs about the same.
///
/// Only entries that draw count. A frame's own slot converts to nothing, yet every moving
/// nameplate brings two. A dropped entry costs nothing either, and an entry whose content changed
/// is both changed and dropped, so counting those too would halve the bound.
pub(super) fn over_bound(now: &[ExtractedQuad], changed: &[usize], floor: usize) -> bool {
    let work = changed
        .iter()
        .filter(|&&j| !matches!(now[j].content, QuadContent::Frame))
        .count();
    work > floor.max(now.len() / 2)
}

/// Whether a text entry puts no span in the link set, which the splice keeps as it was: it has no
/// frame to own one (`link_owner`), or its text opens none. Asked of the entries that leave too,
/// so a line losing its link takes the full conversion.
pub(super) fn owns_no_link(text: Option<&str>, link_owner: Option<FrameHandle>) -> bool {
    link_owner.is_none() || !text.is_some_and(|t| t.contains("|H"))
}

#[cfg(test)]
mod tests {
    use bevy::prelude::*;
    use bevy::window::PrimaryWindow;

    use benilla_ui::script::UiScript;

    use super::super::{paint_script, tick_script, UiQuads};
    use super::*;
    use crate::portrait::PortraitImages;
    use crate::ui_script::{UiCostWanted, UiFrameCost};

    /// The headless UI pass around a boot script, its cost meter on.
    fn app(lua: &str) -> App {
        let script = UiScript::new().unwrap();
        script.run(lua).unwrap();
        let mut app = App::new();
        app.insert_non_send_resource(script);
        app.init_resource::<UiQuads>();
        app.init_resource::<crate::ui_script::UiPassState>();
        app.init_resource::<Assets<Image>>();
        app.init_resource::<PortraitImages>();
        app.init_resource::<crate::portrait::BoothPanes>();
        app.init_resource::<crate::portrait::PaneRequests>();
        app.init_resource::<crate::ui_models::UiModelTiles>();
        app.init_resource::<crate::minimap::MinimapWidget>();
        app.init_resource::<UiFrameCost>();
        app.insert_resource(UiCostWanted(true));
        app.init_resource::<Time>();
        app.init_resource::<Time<Real>>();
        app.init_resource::<crate::ui_script::UiClock>();
        app.init_resource::<benilla_world::frame_pace::FrameStep>();
        app.init_resource::<crate::ui_script::UiScaleCvar>();
        app.world_mut().spawn((
            Window {
                resolution: UVec2::new(1024, 768).into(),
                ..default()
            },
            PrimaryWindow,
        ));
        app.add_systems(Update, (tick_script, paint_script).chain());
        app
    }

    fn run(app: &mut App, lua: &str) {
        app.world_mut()
            .non_send_resource_mut::<UiScript>()
            .run(lua)
            .unwrap();
        app.update();
    }

    /// The last frame's conversions through the splice, 0 when it converted in full.
    fn spliced(app: &App) -> usize {
        app.world().resource::<UiFrameCost>().spliced
    }

    const BOXES: &str = r#"
        boxes, frames = {}, {}
        for i = 1, 100 do
          local f = CreateFrame("Frame", "B" .. i)
          f:SetPoint("TOPLEFT", i * 8, 0)
          f:SetWidth(8); f:SetHeight(8)
          local t = f:CreateTexture(nil, "ARTWORK")
          t:SetTexture(1, 0, 0)
          t:SetAllPoints()
          frames[i], boxes[i] = f, t
        end
    "#;

    /// Forty tinted textures counted twice make eighty, over the bound; forty moved frames bring
    /// their own slots besides. Both splice, to what a fresh conversion draws.
    #[test]
    fn a_crowd_of_changes_splices_to_the_full_conversion() {
        let mut spliced_app = app(BOXES);
        spliced_app.update();
        let paint = "for i = 1, 40 do boxes[i]:SetVertexColor(0, 1, 0) end";
        run(&mut spliced_app, paint);
        assert_eq!(spliced(&spliced_app), 40);
        let slide = "for i = 1, 40 do frames[i]:SetPoint('TOPLEFT', i * 8, -50) end";
        run(&mut spliced_app, slide);
        assert_eq!(spliced(&spliced_app), 80, "each frame's slot and its box");

        let mut full = app(&format!("{BOXES}\n{paint}\n{slide}"));
        full.update();
        assert_eq!(spliced(&full), 0);
        assert!(
            spliced_app.world().resource::<UiQuads>().quads
                == full.world().resource::<UiQuads>().quads
        );
    }

    #[test]
    fn the_bound_counts_drawing_entries_against_the_list() {
        let mut script = UiScript::new().unwrap();
        script.run(BOXES).unwrap();
        script.resolve();
        let list = script.extract();
        let of = |drawing: bool| -> Vec<usize> {
            (0..list.len())
                .filter(|&j| matches!(list[j].content, QuadContent::Frame) != drawing)
                .collect()
        };
        let (draws, slots) = (of(true), of(false));
        assert!(draws.len() >= 100 && slots.len() >= 100);
        assert!(!over_bound(&list, &slots, 0), "slots convert to nothing");
        assert!(!over_bound(&list, &draws[..64], 64));
        let half = list.len() / 2;
        assert!(!over_bound(&list, &draws[..half.min(draws.len())], 64));
        // A short list: the floor holds, and one past it is over.
        let short: Vec<ExtractedQuad> = draws.iter().map(|&j| list[j].clone()).collect();
        let all: Vec<usize> = (0..short.len()).collect();
        assert!(!over_bound(&short, &all[..64], 64));
        assert!(over_bound(&short, &all[..65], 64));
    }

    /// A chat line with no link splices; one that brings a link, and one that takes a link away,
    /// replace the span set and convert in full.
    #[test]
    fn a_message_line_splices_unless_a_link_comes_or_goes() {
        let mut app = app(r#"
            CreateFrame("ScrollingMessageFrame", "CF")
            CF:SetPoint("BOTTOMLEFT", 32, 90)
            CF:SetWidth(430); CF:SetHeight(120)
            CF:AddMessage("hello", 1, 1, 1)
        "#);
        app.update();
        app.update();
        run(&mut app, r#"CF:AddMessage("there", 1, 1, 1)"#);
        assert!(spliced(&app) > 0, "plain lines");
        run(&mut app, r#"CF:AddMessage("|Hitem:1|h[Axe]|h", 1, 1, 1)"#);
        assert_eq!(spliced(&app), 0, "a link came");
        run(&mut app, "CF:Clear()");
        let cost = app.world().resource::<UiFrameCost>();
        assert_eq!((cost.spliced, cost.dropped), (0, 0), "a link went");
        assert!(!cost.skipped, "and the frame did convert");
    }

    #[test]
    fn only_an_owned_link_counts() {
        assert!(owns_no_link(Some("|Hitem:1|h[x]|h"), None));
        assert!(owns_no_link(None, None));
        let script = UiScript::new().unwrap();
        script.run(r#"CreateFrame("Frame", "F")"#).unwrap();
        let owner = script.frame_handle("F");
        assert!(owner.is_some());
        assert!(owns_no_link(Some("|cffff0000plain|r"), owner));
        assert!(owns_no_link(None, owner));
        assert!(!owns_no_link(Some("a |Hplayer:Bob|h[Bob]|h"), owner));
    }
}
