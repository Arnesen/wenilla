//! Avian's second mass pass over streamed colliders, switched off.

use avian3d::dynamics::rigid_body::mass_properties::MassPropertySystems;
use bevy::prelude::*;

/// Stop avian recomputing a changed collider's mass each fixed tick. The collider's insert hook has
/// computed it already, nothing reads it with `MassPropertyPlugin` disabled, and for a terrain tile
/// it is two walks over up to 65k triangles outside the attach budget. Remove with the disabled
/// plugins when a dynamic body enters the world.
pub(crate) fn skip_mass_recompute(app: &mut App) {
    app.configure_sets(
        FixedPostUpdate,
        MassPropertySystems::UpdateColliderMassProperties.run_if(|| false),
    );
}

#[cfg(test)]
mod tests {
    use super::*;
    use avian3d::prelude::{Collider, ColliderBackendPlugin, ColliderMassProperties};

    /// Clear a fresh collider's mass and run one fixed tick: is it still clear?
    fn stays_clear(skip: bool) -> bool {
        let mut app = App::new();
        app.add_plugins((
            TaskPoolPlugin::default(),
            ColliderBackendPlugin::<Collider>::default(),
        ));
        if skip {
            skip_mass_recompute(&mut app);
        }
        let e = app
            .world_mut()
            .spawn((Collider::cuboid(1.0, 2.0, 3.0), Transform::default()))
            .id();
        let mut mass = app
            .world_mut()
            .get_mut::<ColliderMassProperties>(e)
            .expect("a collider requires its mass properties");
        assert_ne!(*mass, ColliderMassProperties::ZERO, "the insert hook's own");
        *mass = ColliderMassProperties::ZERO;
        app.world_mut().run_schedule(FixedPostUpdate);
        app.world().get::<ColliderMassProperties>(e) == Some(&ColliderMassProperties::ZERO)
    }

    #[test]
    fn the_fixed_tick_leaves_a_new_colliders_mass_alone() {
        assert!(stays_clear(true));
        assert!(!stays_clear(false), "avian's own tick recomputes it");
    }
}
