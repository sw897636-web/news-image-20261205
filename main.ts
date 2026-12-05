// Entry program for make.fun news-image-20261205.
// Copies the pre-rendered entry.png into the output directory.
// Offline: no network, no dependencies, standard library only.
//
// Deterministic by construction: the same bytes are copied on every run.
// The output directory itself is never removed or recreated, only the
// entry.png file inside it is written, so the program is safe to run in
// a sandbox where the output directory is a mount point.
import { copyFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const repoDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(repoDir, "entry.png"), join(outDir, "entry.png"));
