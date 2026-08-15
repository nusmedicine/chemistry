// Resolve widget assets relative to the bundle's own URL.
//
// The post-build step copies interactive/dist and interactive/public next to
// chem-widgets.js in the site root, so an asset such as "structures/water.sdf"
// always lives beside the bundle — whether the site is served from "/" or from
// a subpath like "/chemistry/" (GitHub Pages project site). Content directives
// may still write absolute paths ("/structures/water.sdf"); the leading slash is
// dropped so they resolve against the same base.
const BASE = new URL(/* @vite-ignore */ '.', import.meta.url).href;

export function assetUrl(path) {
  return new URL(String(path).replace(/^\/+/, ''), BASE).href;
}
