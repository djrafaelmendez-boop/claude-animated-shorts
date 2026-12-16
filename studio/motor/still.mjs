import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [prefix, frames, scale="0.5"] = process.argv.slice(2);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), publicDir: path.resolve("public") });
const chromiumOptions = { gl: "swangle" };
const inputProps = process.env.DPR ? { post: { dpr: Number(process.env.DPR) } } : {};
const composition = await selectComposition({ serveUrl, id: "BridgeShort", chromiumOptions, browserExecutable: "/opt/pw-browsers/chromium", inputProps });
for (const f of frames.split(",").map(Number)) {
  const t0=Date.now();
  await renderStill({ composition, serveUrl, frame: f, output: `${prefix}${f}.jpg`, imageFormat:"jpeg", scale:Number(scale), chromiumOptions, browserExecutable:"/opt/pw-browsers/chromium", timeoutInMilliseconds:300000, inputProps: process.env.DPR ? { post: { dpr: Number(process.env.DPR) } } : {}, onBrowserLog:(l)=>{if(l.type==="error")console.log(l.text.slice(0,200))} });
  console.log("still", f, (Date.now()-t0)/1000);
}
