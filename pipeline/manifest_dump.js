#!/usr/bin/env node
/* Dump the asset entries out of the compiled manifest chunk as JSON.
   The bundle is the source of truth for what the app loads, so the register is
   built from it rather than from a list kept by hand.
   Usage: node pipeline/manifest_dump.js [siteRoot] > out.json */
const fs = require('fs'), path = require('path');
const root = path.resolve(process.argv[2] || '.');
const dir = path.join(root, 'assets');
const chunk = fs.readdirSync(dir).find(f => /^assetManifest-.*\.js$/.test(f));
if (!chunk) { console.error('no assetManifest chunk in ' + dir); process.exit(2); }
const s = fs.readFileSync(path.join(dir, chunk), 'utf8');
const i = s.indexOf('var E=[{id:');
if (i < 0) { console.error('asset array not found in ' + chunk); process.exit(2); }
const start = s.indexOf('[', i);
let d = 0, end = -1;
for (let j = start; j < s.length; j++) {
  const c = s[j];
  if (c === '[') d++;
  else if (c === ']') { d--; if (!d) { end = j + 1; break; } }
}
if (end < 0) { console.error('unbalanced asset array'); process.exit(2); }
const assets = eval(s.slice(start, end));
process.stdout.write(JSON.stringify({ chunk, assets }, null, 1));
