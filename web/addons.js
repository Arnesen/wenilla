// Browser addon package cache. The wasm client has no filesystem, so selected files are kept in
// IndexedDB and exposed as a small synchronous read-only map while the client is running.

const DB_NAME = 'wenilla-addon-files';
const DB_VERSION = 1;

function openDb() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, DB_VERSION);
    request.onupgradeneeded = () => {
      const db = request.result;
      if (!db.objectStoreNames.contains('files')) db.createObjectStore('files', { keyPath: 'key' });
      if (!db.objectStoreNames.contains('profiles')) db.createObjectStore('profiles', { keyPath: 'userId' });
    };
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error || new Error('Could not open addon storage'));
  });
}

function requestResult(request) {
  return new Promise((resolve, reject) => {
    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error || new Error('Addon storage request failed'));
  });
}

async function transaction(db, storeName, mode, action) {
  return new Promise((resolve, reject) => {
    const tx = db.transaction(storeName, mode);
    let result;
    try { result = action(tx.objectStore(storeName)); }
    catch (error) { tx.abort(); reject(error); return; }
    tx.oncomplete = () => resolve(result);
    tx.onerror = () => reject(tx.error || new Error('Addon storage transaction failed'));
    tx.onabort = () => reject(tx.error || new Error('Addon storage transaction was aborted'));
  });
}

async function catalog() {
  const response = await fetch('/api/addons/catalog', {
    credentials: 'same-origin', headers: { 'X-Requested-With': 'wenilla' }, cache: 'no-store',
  });
  if (response.status === 401) { location.href = '/login'; throw new Error('Please sign in again.'); }
  if (!response.ok) throw new Error(`Could not load the addon catalog (HTTP ${response.status}).`);
  return response.json();
}

async function getProfile(db, userId, packages) {
  const profile = await requestResult(db.transaction('profiles').objectStore('profiles').get(userId));
  if (!profile) return packages.map((pkg) => pkg.id);
  const current = new Set(profile.selected || []);
  const known = new Set(profile.known || []);
  // Newly installed catalog entries are opted in by default. Existing choices remain unchanged.
  for (const pkg of packages) if (!known.has(pkg.id)) current.add(pkg.id);
  return [...current].filter((id) => packages.some((pkg) => pkg.id === id));
}

async function saveProfile(db, userId, selected, packages) {
  const profile = {
    userId,
    selected: [...new Set(selected)],
    known: packages.map((pkg) => pkg.id),
  };
  await transaction(db, 'profiles', 'readwrite', (store) => store.put(profile));
}

function fileKey(userId, addonId, path) {
  return `${userId}/${addonId}/${path.toLowerCase()}`;
}

async function storedFiles(db, userId) {
  const all = await requestResult(db.transaction('files').objectStore('files').getAll());
  const prefix = `${userId}/`;
  return all.filter((file) => file.key.startsWith(prefix));
}

async function fetchPackage(db, userId, pkg, cached) {
  const old = new Map(cached.filter((file) => file.addonId === pkg.id).map((file) => [file.path, file]));
  if (pkg.files.every((item) => {
    const previous = old.get(item.path);
    return previous && previous.revision === pkg.revision && previous.sha256 === item.sha256;
  })) {
    return pkg.files.map((item) => old.get(item.path));
  }
  const response = await fetch(`/api/addons/${encodeURIComponent(pkg.id)}/bundle`, {
    credentials: 'same-origin', cache: 'no-store',
  });
  if (!response.ok) throw new Error(`Could not download ${pkg.name} (HTTP ${response.status}).`);
  const buffer = await response.arrayBuffer();
  const updated = await unpackBundle(buffer, userId, pkg);
  const keep = new Set(updated.map((file) => file.key));
  await transaction(db, 'files', 'readwrite', (store) => {
    for (const file of cached) {
      if (file.addonId === pkg.id && !keep.has(file.key)) store.delete(file.key);
    }
    for (const file of updated) store.put(file);
  });
  return updated;
}

async function unpackBundle(buffer, userId, pkg) {
  const view = new DataView(buffer);
  const magic = new TextDecoder().decode(new Uint8Array(buffer, 0, Math.min(8, buffer.byteLength)));
  if (magic !== 'WADDON1\0' || buffer.byteLength < 12) throw new Error(`${pkg.name}: invalid package bundle.`);
  let offset = 8;
  const count = view.getUint32(offset, true); offset += 4;
  if (count !== pkg.files.length) throw new Error(`${pkg.name}: bundle file list does not match the catalog.`);
  const expected = new Map(pkg.files.map((file) => [file.path.toLowerCase(), file]));
  const seen = new Set();
  const decoder = new TextDecoder('utf-8', { fatal: true });
  const files = [];
  for (let index = 0; index < count; index += 1) {
    if (offset + 6 > buffer.byteLength) throw new Error(`${pkg.name}: truncated package bundle.`);
    const pathLength = view.getUint16(offset, true); offset += 2;
    const dataLength = view.getUint32(offset, true); offset += 4;
    if (!pathLength || offset + pathLength + dataLength > buffer.byteLength) {
      throw new Error(`${pkg.name}: invalid file boundary in package bundle.`);
    }
    const path = decoder.decode(new Uint8Array(buffer, offset, pathLength)).replaceAll('\\', '/');
    offset += pathLength;
    const metadata = expected.get(path.toLowerCase());
    if (!metadata || seen.has(path.toLowerCase()) || dataLength !== metadata.size) {
      throw new Error(`${pkg.name}: unexpected file in package bundle.`);
    }
    seen.add(path.toLowerCase());
    const bytes = new Uint8Array(buffer, offset, dataLength);
    offset += dataLength;
    const digest = [...new Uint8Array(await crypto.subtle.digest('SHA-256', bytes))]
      .map((value) => value.toString(16).padStart(2, '0')).join('');
    if (digest !== metadata.sha256) throw new Error(`Checksum mismatch for ${pkg.name}/${metadata.path}.`);
    files.push({
      key: fileKey(userId, pkg.id, metadata.path), userId, addonId: pkg.id,
      path: metadata.path, revision: pkg.revision, sha256: metadata.sha256,
      bytes: buffer.slice(offset - dataLength, offset),
    });
  }
  if (offset !== buffer.byteLength || seen.size !== expected.size) {
    throw new Error(`${pkg.name}: package bundle has trailing or missing data.`);
  }
  return files;
}

function installMemoryView(files) {
  const byPath = new Map();
  const directories = new Set();
  for (const file of files) {
    const path = file.path.replaceAll('\\', '/');
    byPath.set(path.toLowerCase(), new Uint8Array(file.bytes));
    directories.add(path.split('/', 1)[0]);
  }
  window.__wenilla_addons = Object.freeze({
    directories: () => [...directories],
    read: (path) => byPath.get(String(path).replaceAll('\\', '/').toLowerCase()) || null,
  });
}

async function syncSelection(catalogData, selected) {
  const db = await openDb();
  const userId = catalogData.user_id;
  const packages = catalogData.packages.filter((pkg) => selected.includes(pkg.id));
  const cached = await storedFiles(db, userId);
  const active = [];
  for (const pkg of packages) active.push(...await fetchPackage(db, userId, pkg, cached));
  const keep = new Set(packages.map((pkg) => pkg.id));
  await transaction(db, 'files', 'readwrite', (store) => {
    for (const file of cached) if (!keep.has(file.addonId)) store.delete(file.key);
  });
  await saveProfile(db, userId, selected, catalogData.packages);
  installMemoryView(active);
}

export async function loadAddonSettings() {
  const data = await catalog();
  const db = await openDb();
  const selected = await getProfile(db, data.user_id, data.packages);
  return { data, selected };
}

export async function applyAddonSelection(data, selected) {
  await syncSelection(data, selected);
}

export async function prepareAddons() {
  try {
    const { data, selected } = await loadAddonSettings();
    await syncSelection(data, selected);
    return { count: selected.length };
  } catch (error) {
    // The local dev host has no authenticated catalog; cached browser files still remain usable.
    if (/HTTP 404/.test(String(error))) {
      window.__wenilla_addons ||= Object.freeze({ directories: () => [], read: () => null });
      return { count: 0 };
    }
    throw error;
  }
}
