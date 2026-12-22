// Synthesises one MP3 per narration paragraph (Microsoft Edge TTS via node-edge-tts).
// Usage: node voix.mjs <narration-en.md> <out_dir> <path/to/node-edge-tts>
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
const [src, outDir, lib] = process.argv.slice(2);
const { EdgeTTS } = createRequire(import.meta.url)(lib);
const paras = fs.readFileSync(src, "utf8").split(/\n\*\*[^*]+\*\*\n/).slice(1)
  .map(p => p.trim().replace(/\*/g, "").replace(/\bTMA-1017\b|\b1017\b/g, "ten seventeen")
                    .replace(/\/v1/g, "slash v1"));
fs.mkdirSync(outDir, { recursive: true });
const tts = new EdgeTTS({ voice: "en-US-AndrewNeural", lang: "en-US", outputFormat: "audio-24khz-48kbitrate-mono-mp3", timeout: 30000 });
for (const [i, t] of paras.entries()) {
  const f = path.join(outDir, `v${String(i + 1).padStart(2, "0")}.mp3`);
  if (fs.existsSync(f) && fs.statSync(f).size > 20000 && !process.env.FORCE) { console.log(f, "kept"); continue; }
  let ok = false;
  for (let a = 1; a <= 3 && !ok; a++) {
    try { await tts.ttsPromise(t, f); ok = fs.statSync(f).size > 20000; }
    catch (e) { console.error(`attempt ${a} ${f}: ${String(e.message || e).slice(0, 120)}`); }
    if (!ok) await new Promise(r => setTimeout(r, 4000 * a));
  }
  if (!ok) { console.error(`FAILED ${f}`); process.exitCode = 1; continue; }
  console.log(f, fs.statSync(f).size);
  await new Promise(r => setTimeout(r, 1500));
}
