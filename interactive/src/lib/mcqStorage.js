// Shared MCQ progress storage. Keys hash the full question payload, so editing
// a question invalidates its stored answers. All writes announce themselves on
// window so page-level views (chem-progress) can update live.

export const CHANGE_EVENT = 'chem-mcq-change';

export function hashPayload(s) {
  let h = 5381;
  for (let i = 0; i < s.length; i++) h = ((h * 33) ^ s.charCodeAt(i)) >>> 0;
  return h.toString(36);
}

export function storageKey(data) {
  return `chem-mcq:${location.pathname}:${hashPayload(data)}`;
}

export function loadState(key) {
  try {
    const raw = localStorage.getItem(key);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export function saveState(key, state) {
  try {
    localStorage.setItem(key, JSON.stringify(state));
  } catch {
    /* storage unavailable — quiz still works, unsaved */
  }
  window.dispatchEvent(new CustomEvent(CHANGE_EVENT));
}

export function clearState(key) {
  try {
    localStorage.removeItem(key);
  } catch {
    /* ignore */
  }
  window.dispatchEvent(new CustomEvent(CHANGE_EVENT));
}
