//! Browser addon files arrive in a synchronous in-memory view after the page has hydrated them
//! from IndexedDB. IndexedDB itself is asynchronous; the addon loader and asset opens are not.

/// Addon folder names currently present in the browser's hydrated store.
#[cfg(target_arch = "wasm32")]
pub fn browser_addon_directories() -> Vec<String> {
    use js_sys::{Array, Function, Reflect};
    use wasm_bindgen::JsCast;
    use wasm_bindgen::JsValue;

    let Some(store) = store() else {
        return Vec::new();
    };
    let Ok(list) = Reflect::get(&store, &JsValue::from_str("directories")) else {
        return Vec::new();
    };
    let Ok(list) = list.dyn_into::<Function>() else {
        return Vec::new();
    };
    let Ok(value) = list.call0(&store) else {
        return Vec::new();
    };
    Array::from(&value)
        .iter()
        .filter_map(|value| value.as_string())
        .collect()
}

/// Read a path relative to `Interface/AddOns/` from the browser's hydrated store.
#[cfg(target_arch = "wasm32")]
pub fn browser_addon_read(path: &str) -> Option<Vec<u8>> {
    use js_sys::{Function, Reflect, Uint8Array};
    use wasm_bindgen::JsCast;
    use wasm_bindgen::JsValue;

    let path = safe_relative_path(path)?;
    let store = store()?;
    let read = Reflect::get(&store, &JsValue::from_str("read")).ok()?;
    let read = read.dyn_into::<Function>().ok()?;
    let bytes = read.call1(&store, &JsValue::from_str(&path)).ok()?;
    if bytes.is_null() || bytes.is_undefined() {
        return None;
    }
    Some(Uint8Array::new(&bytes).to_vec())
}

#[cfg(target_arch = "wasm32")]
fn store() -> Option<wasm_bindgen::JsValue> {
    use js_sys::Reflect;
    use wasm_bindgen::JsValue;

    let window = web_sys::window()?;
    let value = Reflect::get(&window, &JsValue::from_str("__wenilla_addons")).ok()?;
    (!value.is_null() && !value.is_undefined()).then_some(value)
}

/// Refuse empty, dot and parent components before a path reaches either the browser map or disk.
#[cfg(any(target_arch = "wasm32", test))]
fn safe_relative_path(path: &str) -> Option<String> {
    let path = path.replace('\\', "/");
    if path.is_empty()
        || path.starts_with('/')
        || path
            .split('/')
            .any(|part| part.is_empty() || part == "." || part == ".." || part.starts_with('.'))
    {
        return None;
    }
    Some(path.to_ascii_lowercase())
}

/// Native callers use the filesystem path on [`LooseFiles`](crate::LooseFile); there is no
/// hydrated browser store in a native process.
#[cfg(not(target_arch = "wasm32"))]
pub fn browser_addon_directories() -> Vec<String> {
    Vec::new()
}

/// See [`browser_addon_directories`].
#[cfg(not(target_arch = "wasm32"))]
pub fn browser_addon_read(_path: &str) -> Option<Vec<u8>> {
    None
}

#[cfg(test)]
mod tests {
    use super::safe_relative_path;

    #[test]
    fn paths_are_normalized_and_confined_to_the_addons_root() {
        assert_eq!(
            safe_relative_path("pfUI\\modules\\init.lua").as_deref(),
            Some("pfui/modules/init.lua")
        );
        for path in [
            "",
            "/pfui/a.lua",
            "../a.lua",
            "pfui/../a.lua",
            "pfui/.hidden",
        ] {
            assert_eq!(safe_relative_path(path), None, "accepted {path:?}");
        }
    }
}
