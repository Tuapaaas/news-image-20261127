// news-image-20261127 — "The World in One Day"
// A program that writes one image summing up the world's news of
// Friday 27 November 2026 to /output/entry.png.
//
// The image is a newspaper front page drawn fresh for this entry
// (see tools/render.py for how it was made): the Thanksgiving
// nor'easter that grounded the 100th Macy's parade, Trump's new
// tariffs rattling Asia, the Cairo tanker fire, the Bangkok refinery
// blast, New Zealand's final vote count, the EU's budget debate,
// and the day's sport. The program copies the finished image
// byte-for-byte, so both runs write identical bytes.

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, "entry.png");
copyFileSync(source, dest);
// Sanity check: the copy must be whole and identical in size.
const { size } = statSync(dest);
if (size !== statSync(source).size) {
  throw new Error(`entry.png copy mismatch: wrote ${size} bytes`);
}
