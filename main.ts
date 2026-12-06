// news-image-20261206 — entry program (Node 22, standard library only).
//
// The image this entry submits is committed in this repository as entry.png:
// a front page drawn for Sunday 6 December 2026 (Fort Hood execution, the
// Fujian tunnel fire, the Reko Diq mine attack, the F-16 down near Hormuz,
// the UK spy chief's Ukraine toll, plus the House result in the ticker).
// It was drawn by draw.py in this same repository. This program's only job
// is to place a byte-identical copy at /output/entry.png, so both grader
// runs write exactly the same bytes.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const source = join(repoDir, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Read the PNG header ourselves and refuse to copy a picture the gate
// would reject, so a local run shows the problem before submission.
const head = readFileSync(source).subarray(0, 33);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((byte, i) => head[i] === byte);
if (!isPng || head.toString("ascii", 12, 16) !== "IHDR") {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
const width = head.readUInt32BE(16);
const height = head.readUInt32BE(20);
const bytes = statSync(source).size;
if (bytes > 1048576 || width > 1024 || height > 1024) {
  console.error(`entry.png is ${bytes} bytes, ${width}x${height} px — over the gate limits`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`wrote entry.png (${bytes} bytes, ${width}x${height} px) to ${outDir}`);
