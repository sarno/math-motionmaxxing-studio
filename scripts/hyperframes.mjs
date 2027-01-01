#!/usr/bin/env node
// Repo-local entry point for the pinned HyperFrames CLI. No global install needed.
import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const cli = fileURLToPath(new URL('../tools/hyperframes/node_modules/hyperframes/dist/cli.js', import.meta.url));
if (!existsSync(cli)) {
  console.error('HyperFrames belum terpasang. Jalankan dari root repo: npm ci --prefix tools/hyperframes');
  process.exit(1);
}
const result = spawnSync(process.execPath, [cli, ...process.argv.slice(2)], { stdio: 'inherit' });
if (result.error) console.error(result.error.message);
process.exit(result.status ?? 1);
