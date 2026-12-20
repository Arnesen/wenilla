// Night-sky stars (`Stars.m2`): each batch's texels blended premultiplied in gamma space, over or
// added by the batch's blend mode, as the reference blends them. The stock texture is white dots, so its colour is the alpha alone; a
// replacement texture keeps its colours. Depth is the far pin in `sky_vertex.wgsl`.

#import bevy_pbr::{
    pbr_fragment::pbr_input_from_standard_material,
    forward_io::VertexOutput,
    pbr_types,
}

// The batch's second texture stage (`StarExt::mask`), white for a one-texture batch: modulated
// into colour and alpha (combine 1), on the mesh's UV set 1.
@group(#{MATERIAL_BIND_GROUP}) @binding(100) var mask_texture: texture_2d<f32>;
@group(#{MATERIAL_BIND_GROUP}) @binding(101) var mask_sampler: sampler;

@fragment
fn fragment(in: VertexOutput, @builtin(front_facing) is_front: bool) -> @location(0) vec4<f32> {
    let pbr_input = pbr_input_from_standard_material(in, is_front);
    // The texel × the per-frame `base_color` (white, its alpha the star curve's fade).
    var c = pbr_input.material.base_color;
#ifdef VERTEX_UVS_B
    c = c * textureSample(mask_texture, mask_sampler, in.uv_b);
#endif
    // An additive batch (M2 blend 3/4, `AlphaMode::Add`) rides the premultiplied pipeline with
    // its alpha replaced by 0, so it adds `rgb·a` and covers nothing, as bevy's own shader does.
    let mode = pbr_input.material.flags & pbr_types::STANDARD_MATERIAL_FLAGS_ALPHA_MODE_RESERVED_BITS;
    if mode == pbr_types::STANDARD_MATERIAL_FLAGS_ALPHA_MODE_ADD {
        return vec4<f32>(c.rgb * c.a, 0.0);
    }
    return vec4<f32>(c.rgb * c.a, c.a); // premultiplied, raw gamma
}
