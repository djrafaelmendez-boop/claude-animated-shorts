// Renders the segments of plan.json (one per voice line) with a single bundle, then concatenates them.
// usage: node render_plan.mjs <plan.json> <outDir> [scale]
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

const [planPath, outDir, scale = "0.5"] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
fs.mkdirSync(outDir, { recursive: true });
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
const chromiumOptions = { gl: "swangle" };
const browserExecutable = "/opt/pw-browsers/chromium";
const inputProps = { post: { dpr: 1 } };
const composition = await selectComposition({ serveUrl, id: "BridgeShort", chromiumOptions, browserExecutable, inputProps });
const parts = [];
let i = 0;
for (const seg of plan.segments) {
  i++;
  const out = path.join(outDir, `seg_${String(i).padStart(2, "0")}.mp4`);
  parts.push(out);
  if (fs.existsSync(out)) { console.log("skip", out); continue; } // resumable
  const t0 = Date.now();
  await renderMedia({ composition, serveUrl, codec: "h264", crf: 18, outputLocation: out + ".tmp.mp4", frameRange: [seg.from, seg.to],
    scale: Number(scale), chromiumOptions, browserExecutable, concurrency: 4, timeoutInMilliseconds: 300000, muted: true, inputProps });
  fs.renameSync(out + ".tmp.mp4", out);
  console.log(`seg ${i} (${seg.line}) frames ${seg.from}-${seg.to} done in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
fs.writeFileSync(path.join(outDir, "list.txt"), parts.map((p) => `file '${path.resolve(p)}'`).join("\n"));
execFileSync("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", path.join(outDir, "list.txt"), "-c", "copy", path.join(outDir, "video_mudo.mp4")]);
console.log("ALL DONE");
