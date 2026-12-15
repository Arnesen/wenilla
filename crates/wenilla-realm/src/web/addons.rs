//! Operator-managed addon packages and the authenticated browser catalog.

use std::collections::BTreeMap;
use std::io::{Cursor, Read};
use std::path::{Path, PathBuf};
use std::sync::Arc;
use std::sync::Mutex;

use axum::body::Body;
use axum::extract::{DefaultBodyLimit, Multipart, Path as AxumPath, Query, State};
use axum::http::{HeaderMap, HeaderValue, StatusCode, header};
use axum::response::{IntoResponse, Response};
use axum::routing::{get, post};
use axum::{Form, Json, Router};
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};

use crate::session::Session;
use crate::{AppError, AppState, audit, csrf, render, templates};

const MAX_ARCHIVE_BYTES: usize = 32 * 1024 * 1024;
const MAX_UNPACKED_BYTES: usize = 96 * 1024 * 1024;
const MAX_CATALOG_BYTES: usize = 128 * 1024 * 1024;
const MAX_FILES: usize = 4_000;
const MAX_PACKAGES: usize = 32;
const CATALOG_FILE: &str = "catalog.json";

static CATALOG_LOCK: Mutex<()> = Mutex::new(());

#[derive(Clone, Debug, Deserialize, Serialize)]
pub struct AddonFile {
    pub path: String,
    pub size: usize,
    pub sha256: String,
}

#[derive(Clone, Debug, Deserialize, Serialize)]
pub struct AddonPackage {
    pub id: String,
    pub name: String,
    pub version: String,
    pub source_url: String,
    pub license: String,
    pub folders: Vec<String>,
    pub revision: String,
    pub files: Vec<AddonFile>,
}

#[derive(Serialize)]
struct PlayerCatalog {
    user_id: i64,
    packages: Vec<AddonPackage>,
}

#[derive(Deserialize)]
struct DeleteForm {
    _csrf: String,
}

struct ExtractedPackage {
    folders: Vec<String>,
    files: BTreeMap<String, Vec<u8>>,
}

pub fn player_router() -> Router<Arc<AppState>> {
    Router::new()
        .route("/addons", get(player_page))
        .route("/api/addons/catalog", get(player_catalog))
        .route("/api/addons/{id}/bundle", get(player_bundle))
}

pub fn admin_router() -> Router<Arc<AppState>> {
    Router::new()
        .route("/admin/addons", get(admin_page).post(upload))
        .route("/admin/addons/{id}/delete", post(delete))
        .layer(DefaultBodyLimit::max(MAX_ARCHIVE_BYTES + 1024 * 1024))
}

async fn player_page(session: Session, State(state): State<Arc<AppState>>) -> Response {
    render(templates::PlayerAddons {
        realm_name: state.realm_name().await,
        user: session.user,
    })
}

async fn player_catalog(State(state): State<Arc<AppState>>, session: Session) -> Response {
    if !state
        .limiter
        .allow(&format!("addons:catalog:{}", session.id), 60, 60)
    {
        return AppError::TooMany.into_response();
    }
    match read_catalog(&state.cfg.state_dir) {
        Ok(packages) => {
            let mut response = Json(PlayerCatalog {
                user_id: session.user.id,
                packages,
            })
            .into_response();
            no_store(&mut response);
            response
        }
        Err(error) => error.into_response(),
    }
}

async fn player_bundle(
    State(state): State<Arc<AppState>>,
    session: Session,
    AxumPath(id): AxumPath<String>,
) -> Result<Response, AppError> {
    if !state
        .limiter
        .allow(&format!("addons:bundle:{}", session.id), 40, 60)
    {
        return Err(AppError::TooMany);
    }
    if !valid_id(&id) {
        return Err(AppError::NotFound);
    }
    let packages = read_catalog(&state.cfg.state_dir)?;
    if !packages.iter().any(|package| package.id == id) {
        return Err(AppError::NotFound);
    }
    let path = package_dir(&state.cfg.state_dir, &id).join("package.bin");
    let bytes = std::fs::read(path).map_err(|_| AppError::NotFound)?;
    let mut response = Response::new(Body::from(bytes));
    *response.status_mut() = StatusCode::OK;
    response.headers_mut().insert(
        header::CONTENT_TYPE,
        HeaderValue::from_static("application/octet-stream"),
    );
    no_store(&mut response);
    Ok(response)
}

async fn admin_page(
    session: Session,
    State(state): State<Arc<AppState>>,
    Query(flash): Query<crate::web::admin::Flash>,
) -> Result<Response, AppError> {
    Ok(render(templates::AdminAddons {
        realm_name: state.realm_name().await,
        nav: "addons",
        csrf: session.csrf_token.clone(),
        me: session.user,
        packages: read_catalog(&state.cfg.state_dir)?,
        notice: flash.notice,
        error: flash.error,
    }))
}

async fn upload(
    session: Session,
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    mut multipart: Multipart,
) -> Result<Response, AppError> {
    let mut csrf_token = None;
    let mut name = None;
    let mut version = None;
    let mut source_url = None;
    let mut license = None;
    let mut archive = None;

    while let Some(field) = multipart.next_field().await? {
        let field_name = field.name().unwrap_or_default().to_owned();
        match field_name.as_str() {
            "_csrf" => csrf_token = Some(field.text().await?),
            "name" => name = Some(field.text().await?),
            "version" => version = Some(field.text().await?),
            "source_url" => source_url = Some(field.text().await?),
            "license" => license = Some(field.text().await?),
            "archive" => archive = Some(field.bytes().await?.to_vec()),
            _ => {}
        }
    }
    csrf::verify(
        &session,
        csrf_token
            .as_deref()
            .ok_or_else(|| AppError::BadRequest("Missing form token".into()))?,
    )?;

    let name = required_text(name, "Display name", 80)?;
    let version = required_text(version, "Version", 80)?;
    let source_url = required_text(source_url, "Source URL", 500)?;
    let license = required_text(license, "License", 120)?;
    let source = url::Url::parse(&source_url)
        .map_err(|_| AppError::BadRequest("Source URL must be an HTTPS URL".into()))?;
    if source.scheme() != "https"
        || source.host_str().is_none()
        || !source.username().is_empty()
        || source.password().is_some()
    {
        return Err(AppError::BadRequest(
            "Source URL must be an HTTPS URL".into(),
        ));
    }
    let archive = archive.ok_or_else(|| AppError::BadRequest("Choose an addon ZIP file".into()))?;
    if archive.is_empty() || archive.len() > MAX_ARCHIVE_BYTES {
        return Err(AppError::BadRequest(
            "ZIP must be between 1 byte and 32 MiB".into(),
        ));
    }
    let extracted = extract_zip(&archive)?;
    let package = save_package(
        &state.cfg.state_dir,
        name,
        version,
        source_url,
        license,
        extracted,
    )?;
    let ip = crate::session::client_ip(&headers);
    audit::log(
        &state.db,
        Some(session.user.id),
        ip.as_deref(),
        "addons.install",
        Some(&package.name),
        Some(&format!(
            "{} · {} files",
            package.version,
            package.files.len()
        )),
    )
    .await;
    Ok(crate::web::admin::back(
        "/admin/addons",
        Ok(format!("{} installed in the player catalog", package.name)),
    ))
}

async fn delete(
    session: Session,
    State(state): State<Arc<AppState>>,
    headers: HeaderMap,
    AxumPath(id): AxumPath<String>,
    Form(form): Form<DeleteForm>,
) -> Result<Response, AppError> {
    csrf::verify(&session, &form._csrf)?;
    if !valid_id(&id) {
        return Err(AppError::NotFound);
    }
    let name = remove_package(&state.cfg.state_dir, &id)?;
    let ip = crate::session::client_ip(&headers);
    audit::log(
        &state.db,
        Some(session.user.id),
        ip.as_deref(),
        "addons.remove",
        Some(&id),
        name.as_deref(),
    )
    .await;
    Ok(crate::web::admin::back(
        "/admin/addons",
        Ok("Addon package removed from the catalog".into()),
    ))
}

fn required_text(value: Option<String>, label: &str, max: usize) -> Result<String, AppError> {
    let value = value.unwrap_or_default().trim().to_owned();
    if value.is_empty() || value.chars().count() > max {
        return Err(AppError::BadRequest(format!(
            "{label} is required and must be at most {max} characters"
        )));
    }
    Ok(value)
}

fn extract_zip(bytes: &[u8]) -> Result<ExtractedPackage, AppError> {
    let mut zip = zip::ZipArchive::new(Cursor::new(bytes))
        .map_err(|_| AppError::BadRequest("The upload is not a valid ZIP archive".into()))?;
    if zip.is_empty() || zip.len() > MAX_FILES {
        return Err(AppError::BadRequest(
            "ZIP must contain between 1 and 4,000 entries".into(),
        ));
    }
    let mut entries = BTreeMap::new();
    let mut unpacked = 0usize;
    for index in 0..zip.len() {
        let entry = zip
            .by_index(index)
            .map_err(|_| AppError::BadRequest("ZIP directory is damaged".into()))?;
        if entry.is_dir() {
            continue;
        }
        if entry
            .unix_mode()
            .is_some_and(|mode| mode & 0o170000 == 0o120000)
        {
            return Err(AppError::BadRequest("ZIP symlinks are not allowed".into()));
        }
        let Some(path) = safe_zip_path(entry.name())? else {
            continue;
        };
        if path.rsplit_once('.').is_some_and(|(_, ext)| {
            ext.eq_ignore_ascii_case("mpq") || ext.eq_ignore_ascii_case("dbc")
        }) {
            return Err(AppError::BadRequest(
                "Addon uploads must not contain MPQ or DBC game data".into(),
            ));
        }
        let size = usize::try_from(entry.size())
            .map_err(|_| AppError::BadRequest("ZIP entry is too large".into()))?;
        if size > MAX_UNPACKED_BYTES || unpacked.saturating_add(size) > MAX_UNPACKED_BYTES {
            return Err(AppError::BadRequest(
                "Unpacked addon files exceed 96 MiB".into(),
            ));
        }
        let mut content = Vec::with_capacity(size.min(1024 * 1024));
        entry
            .take((MAX_UNPACKED_BYTES - unpacked + 1) as u64)
            .read_to_end(&mut content)
            .map_err(|_| AppError::BadRequest("ZIP contains a damaged file".into()))?;
        if content.len() > size || unpacked.saturating_add(content.len()) > MAX_UNPACKED_BYTES {
            return Err(AppError::BadRequest(
                "Unpacked addon files exceed 96 MiB".into(),
            ));
        }
        unpacked += content.len();
        if entries.insert(path.clone(), content).is_some() {
            return Err(AppError::BadRequest(format!(
                "ZIP contains a duplicate path: {path}"
            )));
        }
    }

    let mut roots = BTreeMap::<String, String>::new();
    for path in entries.keys() {
        let Some(filename) = path.rsplit('/').next() else {
            continue;
        };
        let Some((stem, ext)) = filename.rsplit_once('.') else {
            continue;
        };
        if !ext.eq_ignore_ascii_case("toc") {
            continue;
        }
        let Some((parent, _)) = path.rsplit_once('/') else {
            continue;
        };
        let Some(folder) = parent.rsplit('/').next() else {
            continue;
        };
        let wrapped = ["-master", "-main", "-develop"].iter().any(|suffix| {
            folder
                .to_ascii_lowercase()
                .strip_suffix(suffix)
                .is_some_and(|base| base.eq_ignore_ascii_case(stem))
        });
        if stem.eq_ignore_ascii_case(folder) || wrapped {
            roots.insert(parent.to_ascii_lowercase(), stem.to_owned());
        }
    }
    if roots.is_empty() {
        return Err(AppError::BadRequest(
            "ZIP must include folders with matching Folder/Folder.toc files".into(),
        ));
    }
    let mut folders = BTreeMap::new();
    let mut files = BTreeMap::new();
    for (root, folder) in roots {
        if folders
            .insert(folder.to_ascii_lowercase(), folder.clone())
            .is_some()
        {
            return Err(AppError::BadRequest(format!(
                "ZIP contains duplicate addon folder {folder}"
            )));
        }
        let prefix = format!("{root}/");
        for (path, content) in &entries {
            let Some(relative) = path
                .to_ascii_lowercase()
                .strip_prefix(&prefix)
                .map(str::to_owned)
            else {
                continue;
            };
            if !allowed_addon_file(&relative) {
                continue;
            }
            let install_path = format!("{folder}/{relative}");
            if files
                .insert(install_path.clone(), content.clone())
                .is_some()
            {
                return Err(AppError::BadRequest(format!(
                    "ZIP has a duplicate file path: {install_path}"
                )));
            }
        }
    }
    if files.is_empty() {
        return Err(AppError::BadRequest(
            "No loadable addon files were found in the ZIP".into(),
        ));
    }
    Ok(ExtractedPackage {
        folders: folders.into_values().collect(),
        files,
    })
}

fn safe_zip_path(raw: &str) -> Result<Option<String>, AppError> {
    let path = raw.replace('\\', "/");
    if path.starts_with('/')
        || path.contains(':')
        || path.len() > 4096
        || path.chars().any(char::is_control)
    {
        return Err(AppError::BadRequest(
            "ZIP contains an absolute or drive-qualified path".into(),
        ));
    }
    let mut parts = Vec::new();
    for part in path.trim_end_matches('/').split('/') {
        if part.is_empty() || part == "." || part == ".." || part.len() > 255 {
            return Err(AppError::BadRequest("ZIP contains an unsafe path".into()));
        }
        if part.starts_with('.') {
            return Ok(None);
        }
        parts.push(part);
    }
    Ok((!parts.is_empty()).then(|| parts.join("/")))
}

fn allowed_addon_file(path: &str) -> bool {
    let Some((_, ext)) = path.rsplit_once('.') else {
        return true;
    };
    !matches!(
        ext.to_ascii_lowercase().as_str(),
        "exe" | "dll" | "so" | "dylib" | "bat" | "cmd" | "ps1" | "com" | "msi" | "wasm"
    )
}

fn save_package(
    state_dir: &Path,
    name: String,
    version: String,
    source_url: String,
    license: String,
    extracted: ExtractedPackage,
) -> Result<AddonPackage, AppError> {
    let _guard = CATALOG_LOCK
        .lock()
        .unwrap_or_else(std::sync::PoisonError::into_inner);
    let mut packages = read_catalog_unlocked(state_dir)?;
    let catalog_bytes: usize = packages
        .iter()
        .flat_map(|package| &package.files)
        .map(|file| file.size)
        .fold(0usize, usize::saturating_add);
    let new_bytes: usize = extracted.files.values().map(Vec::len).sum();
    if packages.len() >= MAX_PACKAGES {
        return Err(AppError::BadRequest(format!(
            "The addon catalog is limited to {MAX_PACKAGES} packages"
        )));
    }
    if catalog_bytes.saturating_add(new_bytes) > MAX_CATALOG_BYTES {
        return Err(AppError::BadRequest(
            "The catalog's unpacked addon files would exceed 128 MiB".into(),
        ));
    }
    let package_root = packages_root(state_dir).join("packages");
    std::fs::create_dir_all(&package_root)?;
    let id = crate::secrets::random_string(crate::secrets::ALNUM, 16);
    let destination = package_root.join(&id);
    let staged = package_root.join(format!(".upload-{id}"));
    std::fs::create_dir(&staged)?;

    let result = (|| -> Result<AddonPackage, AppError> {
        let mut files = Vec::with_capacity(extracted.files.len());
        let mut bundle = Vec::new();
        bundle.extend_from_slice(b"WADDON1\0");
        let count = u32::try_from(extracted.files.len())
            .map_err(|_| AppError::BadRequest("Too many addon files".into()))?;
        bundle.extend_from_slice(&count.to_le_bytes());
        let mut revision = Sha256::new();
        for (relative, bytes) in extracted.files {
            let path_bytes = relative.as_bytes();
            let path_len = u16::try_from(path_bytes.len()).map_err(|_| {
                AppError::BadRequest("Addon file path is longer than 65,535 bytes".into())
            })?;
            let data_len = u32::try_from(bytes.len())
                .map_err(|_| AppError::BadRequest("Addon file is too large".into()))?;
            let digest = hex::encode(Sha256::digest(&bytes));
            revision.update(relative.as_bytes());
            revision.update(digest.as_bytes());
            bundle.extend_from_slice(&path_len.to_le_bytes());
            bundle.extend_from_slice(&data_len.to_le_bytes());
            bundle.extend_from_slice(path_bytes);
            bundle.extend_from_slice(&bytes);
            files.push(AddonFile {
                path: relative,
                size: bytes.len(),
                sha256: digest,
            });
        }
        files.sort_by(|a, b| a.path.cmp(&b.path));
        let folders: Vec<_> = extracted.folders.into_iter().collect();
        for package in &packages {
            for folder in &folders {
                if package
                    .folders
                    .iter()
                    .any(|existing| existing.eq_ignore_ascii_case(folder))
                {
                    return Err(AppError::BadRequest(format!(
                        "Addon folder {folder} is already in {}. Remove or replace that package first.",
                        package.name
                    )));
                }
            }
        }
        let package = AddonPackage {
            id: id.clone(),
            name,
            version,
            source_url,
            license,
            folders,
            revision: hex::encode(revision.finalize()),
            files,
        };
        std::fs::write(staged.join("package.bin"), bundle)?;
        std::fs::rename(&staged, &destination)?;
        packages.push(package.clone());
        if let Err(error) = write_catalog_unlocked(state_dir, &packages) {
            let _ = std::fs::remove_dir_all(&destination);
            return Err(error);
        }
        Ok(package)
    })();
    if result.is_err() {
        let _ = std::fs::remove_dir_all(staged);
    }
    result
}

fn remove_package(state_dir: &Path, id: &str) -> Result<Option<String>, AppError> {
    let _guard = CATALOG_LOCK
        .lock()
        .unwrap_or_else(std::sync::PoisonError::into_inner);
    let mut packages = read_catalog_unlocked(state_dir)?;
    let Some(index) = packages.iter().position(|package| package.id == id) else {
        return Err(AppError::NotFound);
    };
    let package = packages.remove(index);
    write_catalog_unlocked(state_dir, &packages)?;
    let _ = std::fs::remove_dir_all(package_dir(state_dir, id));
    Ok(Some(package.name))
}

fn read_catalog(state_dir: &Path) -> Result<Vec<AddonPackage>, AppError> {
    let _guard = CATALOG_LOCK
        .lock()
        .unwrap_or_else(std::sync::PoisonError::into_inner);
    read_catalog_unlocked(state_dir)
}

fn read_catalog_unlocked(state_dir: &Path) -> Result<Vec<AddonPackage>, AppError> {
    let path = packages_root(state_dir).join(CATALOG_FILE);
    match std::fs::read(path) {
        Ok(bytes) => Ok(serde_json::from_slice(&bytes)?),
        Err(error) if error.kind() == std::io::ErrorKind::NotFound => Ok(Vec::new()),
        Err(error) => Err(error.into()),
    }
}

fn write_catalog_unlocked(state_dir: &Path, packages: &[AddonPackage]) -> Result<(), AppError> {
    let root = packages_root(state_dir);
    std::fs::create_dir_all(&root)?;
    let bytes = serde_json::to_vec_pretty(packages)?;
    let temp = root.join(format!(".{CATALOG_FILE}.tmp"));
    std::fs::write(&temp, bytes)?;
    std::fs::rename(temp, root.join(CATALOG_FILE))?;
    Ok(())
}

fn packages_root(state_dir: &Path) -> PathBuf {
    state_dir.join("addons")
}

fn package_dir(state_dir: &Path, id: &str) -> PathBuf {
    packages_root(state_dir).join("packages").join(id)
}

fn valid_id(id: &str) -> bool {
    (8..=32).contains(&id.len()) && id.bytes().all(|byte| byte.is_ascii_alphanumeric())
}

fn no_store(response: &mut Response) {
    response.headers_mut().insert(
        header::CACHE_CONTROL,
        HeaderValue::from_static("private, no-store"),
    );
}

#[cfg(test)]
mod tests {
    use std::io::{Cursor, Write};

    use super::{allowed_addon_file, extract_zip, safe_zip_path};

    fn archive(entries: &[(&str, &[u8])]) -> Vec<u8> {
        let mut zip = zip::ZipWriter::new(Cursor::new(Vec::new()));
        for (path, bytes) in entries {
            zip.start_file(path, zip::write::SimpleFileOptions::default())
                .unwrap();
            zip.write_all(bytes).unwrap();
        }
        zip.finish().unwrap().into_inner()
    }

    #[test]
    fn archive_paths_are_confined_and_hidden_metadata_is_ignored() {
        assert_eq!(
            safe_zip_path("repo/pfUI/pfUI.toc").unwrap().as_deref(),
            Some("repo/pfUI/pfUI.toc")
        );
        assert_eq!(safe_zip_path("repo/.git/config").unwrap(), None);
        for path in [
            "/etc/passwd",
            "C:/outside",
            "repo/../escape.lua",
            "repo//file.lua",
        ] {
            assert!(safe_zip_path(path).is_err(), "accepted {path:?}");
        }
    }

    #[test]
    fn package_contents_are_limited_to_client_addon_file_types() {
        assert!(allowed_addon_file("pfUI/modules/init.lua"));
        assert!(allowed_addon_file("pfUI/media/font.ttf"));
        assert!(allowed_addon_file("pfUI/LICENSE"));
        assert!(!allowed_addon_file("pfUI/install.exe"));
    }

    #[test]
    fn zip_roots_are_trimmed_and_addon_files_keep_their_top_level_folder() {
        let archive = archive(&[
            ("source/pfUI-master/pfUI.toc", b"## Interface: 11200\n"),
            ("source/pfUI-master/pfUI.lua", b"-- addon\n"),
            ("source/pfUI-master/tools/install.exe", b"ignored"),
            ("source/README.md", b"not an addon file"),
        ]);
        let extracted = extract_zip(&archive).unwrap();
        assert_eq!(extracted.folders, vec!["pfUI".to_string()]);
        assert_eq!(extracted.files.len(), 2);
        assert_eq!(extracted.files["pfUI/pfui.toc"], b"## Interface: 11200\n");
        assert_eq!(extracted.files["pfUI/pfui.lua"], b"-- addon\n");
    }

    #[test]
    fn zip_slip_paths_are_rejected_before_writing() {
        let archive = archive(&[("../escape.lua", b"not written")]);
        assert!(extract_zip(&archive).is_err());
    }

    #[test]
    fn addon_archives_cannot_ship_game_data() {
        let archive = archive(&[
            ("pfUI/pfUI.toc", b"## Interface: 11200\n"),
            ("pfUI/data.MPQ", b"client archive"),
        ]);
        assert!(extract_zip(&archive).is_err());
    }
}
