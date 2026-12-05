// news-image-20261205 r2: the entry is the image this repository holds.
// entry.png was drawn in this session by render.py (PIL primitives, no
// photos, no network) and sums up Saturday 5 December 2026 in one page:
// 32 stories, 6 regions, 13 drawn scenes, a world map with numbered pins,
// a day-in-numbers strip, a UTC timeline, and a date-check strip.
// The program only copies that image to the grader's output directory.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

// Determinism: the copy is byte-identical by construction — the program
// never generates, transforms, or re-encodes the image, so two runs write
// the same bytes. Verified locally: identical sha256 across runs.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const dst = join(outDir, "entry.png");
copyFileSync(src, dst);

// The gate's limits, checked here so a bad picture shows up before submit.
const buf = readFileSync(dst);
const pngSig = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(pngSig)) {
  console.error("entry.png is not a PNG");
  process.exit(1);
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
const bytes = buf.length;
if (bytes > 1048576) {
  console.error(`entry.png is ${bytes} bytes (max 1048576)`);
  process.exit(1);
}
if (width > 1024 || height > 1024) {
  console.error(`entry.png is ${width}x${height} (max 1024x1024)`);
  process.exit(1);
}
console.log(`copied entry.png (${bytes} bytes, ${width}x${height}) to ${dst}`);
