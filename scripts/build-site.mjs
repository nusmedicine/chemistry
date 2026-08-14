/**
 * Full site build: widget bundle -> myst html -> widget injection.
 *
 * myst's dev-server teardown sometimes reports a bogus nonzero exit even when
 * the static export succeeded; a plain `&&` chain then silently skips the
 * widget injection. This orchestrator verifies the actual build output
 * instead of trusting the exit code.
 */
import { spawnSync } from 'node:child_process';
import { existsSync, statSync } from 'node:fs';

const started = Date.now();

const widgets = spawnSync('npm', ['run', 'build:widgets'], {
  stdio: 'inherit',
  shell: true,
});
if (widgets.status) process.exit(widgets.status);

const myst = spawnSync('npx', ['myst', 'build', '--html'], {
  stdio: 'inherit',
  shell: true,
});

const marker = '_build/html/index.html';
const fresh = existsSync(marker) && statSync(marker).mtimeMs >= started;
if (!fresh) {
  console.error(
    `myst build produced no fresh output (exit ${myst.status}); aborting before injection.`
  );
  process.exit(myst.status || 1);
}
if (myst.status) {
  console.warn(`myst exited ${myst.status} but output is fresh — continuing.`);
}

await import('./postbuild-widgets.mjs');
