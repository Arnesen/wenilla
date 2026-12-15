#!/usr/bin/env bash
#
# web-build.sh - build the browser client into web/dist/ (index.html + wasm + glue + .br/.gz).
#
#   scripts/web-build.sh            # WebGPU backend (the world needs it: storage buffers)
#   WEB_BACKEND=webgl2 scripts/web-build.sh   # WebGL2: every browser, glue screens only
#   WEB_PROFILE=ship scripts/web-build.sh    # fat LTO: ~3 % less CPU, 80 -> 70 MB; needs >16 GB RAM
#   WEB_DEBUG=1 scripts/web-build.sh          # keep the wasm name section (symbolic stack traces)
#
# Then serve web/dist with wenilla-host:
#   cargo run --release -p wenilla-host -- --www web/dist --data /path/to/WoW/Data
#
# Prerequisites: scripts/web-setup.sh (rustup target, matching wasm-bindgen-cli, wasi-sdk).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

DIST=web/dist
BACKEND="${WEB_BACKEND:-webgpu}"
# `release` by default. `ship` (fat LTO, one codegen unit) measured ~3 % less CPU per frame on the
# login screen and a 13 % smaller module (80 -> 70 MB), but its single LTO link of the whole
# client needs more memory than a 16 GB GitHub runner has: the realm image build was SIGKILLed
# there (wenilla-realm images run 39849039838). Opt in on a bigger machine.
PROFILE="${WEB_PROFILE:-release}"
case "${PROFILE}" in
  release|ship) ;;
  *) echo "WEB_PROFILE must be release or ship" >&2; exit 1 ;;
esac
WASM="target/wasm32-unknown-unknown/${PROFILE}/wenilla.wasm"
export WASI_SDK="${WASI_SDK:-$(pwd)/tools/wasi-sdk}"

command -v wasm-bindgen >/dev/null || { echo "wasm-bindgen not found — run scripts/web-setup.sh" >&2; exit 1; }
[ -d "${WASI_SDK}" ] || { echo "wasi-sdk not at ${WASI_SDK} — run scripts/web-setup.sh (or set WASI_SDK)" >&2; exit 1; }

# wasm SIMD (simd128): glam's Vec3A/Vec4/Mat3A/Mat4/Quat, so Bevy's GlobalTransform (Affine3A),
# Aabb and frustum math, switch to v128. Measured on glam 0.30's kernels under V8: transform
# composition and frustum-vs-AABB 1.24-1.27x, rig slerp+Mat4 unchanged. Every WebGPU browser has
# it (Chrome 91, Firefox 89, Safari 16.4). Not relaxed-simd: Safari only has it behind a flag, and
# a module it cannot validate is a black screen. A target-scoped variable, so build scripts and
# proc macros stay host code; set it yourself to override.
export CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS="${CARGO_TARGET_WASM32_UNKNOWN_UNKNOWN_RUSTFLAGS--C target-feature=+simd128}"
cargo build --profile "${PROFILE}" --target wasm32-unknown-unknown -p wenilla --no-default-features --features "${BACKEND}"

mkdir -p "${DIST}"
# The name section is half the file (~170 MB -> ~90 MB) and only feeds stack-trace symbols.
strip=(--remove-name-section --remove-producers-section)
[ "${WEB_DEBUG:-0}" = 1 ] && strip=()
wasm-bindgen --target web --no-typescript "${strip[@]}" --out-dir "${DIST}" "${WASM}"
cp web/index.html web/wasi_stubs.js web/boot.js web/platform.js web/bridge.js web/automate.js web/addons.js "${DIST}/"
# The bridge examples (web/README.md § "JavaScript bridge"): a HUD, an idle loop.
mkdir -p "${DIST}/examples" && cp web/examples/*.js "${DIST}/examples/"
# The boot prefetch manifest (see web/boot.js) — optional so a tree that hasn't captured one
# yet still builds; the overlay just skips the data-prefetch line.
for m in web/boot-manifest.json web/world-manifest.json; do if [ -f "$m" ]; then cp "$m" "${DIST}/"; fi; done

# binaryen's wasm-opt -O3 (scripts/web-setup.sh puts it in tools/binaryen): ~35 s, and the
# client is CPU-bound on its one wasm thread, so this is a speed pass, not a size pass —
# measured +6 % frame rate in-world (docs: wenilla perf notes, 2026-08-29). The feature flags
# match what rustc emitted; without them wasm-opt refuses the module. Skipped when absent.
WASM_OPT="${WASM_OPT:-$(pwd)/tools/binaryen/bin/wasm-opt}"
command -v "${WASM_OPT}" >/dev/null || WASM_OPT="$(command -v wasm-opt || true)"
if [ -n "${WASM_OPT}" ] && [ "${WEB_DEBUG:-0}" != 1 ]; then
  "${WASM_OPT}" -O3 --enable-bulk-memory --enable-nontrapping-float-to-int --enable-sign-ext \
    --enable-mutable-globals --enable-reference-types --enable-multivalue --enable-simd \
    "${DIST}/wenilla_bg.wasm" -o "${DIST}/wenilla_bg.wasm.opt"
  mv "${DIST}/wenilla_bg.wasm.opt" "${DIST}/wenilla_bg.wasm"
elif [ "${WEB_DEBUG:-0}" = 1 ]; then
  echo "WEB_DEBUG=1 — skipping wasm-opt to preserve debugging symbols"
else
  echo "wasm-opt not found (scripts/web-setup.sh fetches binaryen) — shipping the unoptimised module"
fi

# Precompressed siblings for wenilla-host's precompressed_br()/gzip(): ~90 MB of wasm goes
# over the wire as ~15 MB without per-request CPU. brotli -q 5 is the speed/size knee.
for f in "${DIST}"/*.wasm "${DIST}"/*.js; do
  command -v brotli >/dev/null && brotli -f -q 5 "$f" -o "$f.br"
  command -v gzip >/dev/null && gzip -kf -6 "$f"
done
ls -la "${DIST}"
