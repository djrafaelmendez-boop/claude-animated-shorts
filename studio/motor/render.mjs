import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [out, range, scale="0.5"] = process.argv.slice(2);
const [a,b] = range.split("-").map(Number);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
const chromiumOptions = { gl: "swangle" };
const browserExecutable = "/opt/pw-browsers/chromium";
const composition = await selectComposition({ serveUrl, id: "BridgeShort", chromiumOptions, browserExecutable });
const t0=Date.now();
await renderMedia({ composition, serveUrl, codec:"h264", crf:20, outputLocation: out, frameRange:[a,b], scale:Number(scale), chromiumOptions, browserExecutable, concurrency:4, timeoutInMilliseconds:300000,
  onProgress:({renderedFrames})=>{ if(renderedFrames%20===0) console.log(renderedFrames, ((Date.now()-t0)/1000).toFixed(0)+"s"); } });
console.log("done", (Date.now()-t0)/1000);
