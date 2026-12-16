#!/usr/bin/env python3
"""Assemble the short: trim each rendered segment to its voice line, lay the voice lines on the cuts,
duck the music under the voice, normalize to about -14 LUFS, and mux. Usage: python3 assemble.py"""
import json, subprocess, os

FPS = 30
GAP = 0.35   # pause after each line (s)
LEAD = 0.07  # voice starts ~2 frames after the cut
OUT = "out/final"
os.makedirs(OUT, exist_ok=True)

def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).decode())

# (line, [(video file, frames to take from its start), ...], extra frames after the line)
PLAN = [
    (1, [("out/partA.mp4", 130), ("out/seg_b/seg_01.mp4", None)], 0),
    (2, [("out/seg_b/seg_02.mp4", None)], 0),
    (3, [("out/seg_a/seg_01.mp4", None)], 0),
    (4, [("out/seg_b/seg_03.mp4", None)], 0),
    (5, [("out/seg_b/seg_04.mp4", None)], "all"),   # keep the whole collapse after the line
    (6, [("out/seg_a/seg_02.mp4", None)], 0),
    (7, [("out/seg_a/seg_03.mp4", None)], 0),
    (8, [("out/seg_a/seg_04.mp4", None)], 0),
    (9, [("out/seg_a/seg_05.mp4", None)], 36),     # 1.2 s hold on the ending
]

pieces, t, cues = [], 0.0, []
for line, srcs, extra in PLAN:
    voice = f"voz/final/{line:02d}.wav"
    need = round((dur(voice) + GAP) * FPS) + (extra if isinstance(extra, int) else 0)
    avail = sum((n if n else round(dur(f) * FPS)) for f, n in srcs)
    if extra == "all":
        need = max(need, avail)
    left = need
    for i, (f, n) in enumerate(srcs):
        take = min(left, n if n else round(dur(f) * FPS))
        if i == len(srcs) - 1:
            take = left  # last source: pad by holding the last frame if short
        p = f"{OUT}/p{len(pieces):02d}.mp4"
        real = round(dur(f) * FPS) if not n else n
        pad = max(0, take - real)
        vf = f"trim=end_frame={min(take, real)},setpts=PTS-STARTPTS" + (f",tpad=stop_mode=clone:stop={pad}" if pad else "") + ",fps=30,format=yuv420p"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", vf, "-an", "-c:v", "libx264", "-crf", "18", "-preset", "fast", p], check=True)
        pieces.append(p)
        left -= take
        if left <= 0:
            break
    cues.append((line, t + LEAD))
    t += need / FPS

with open(f"{OUT}/list.txt", "w") as fh:
    fh.write("\n".join(f"file '{os.path.abspath(p)}'" for p in pieces))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt", "-c", "copy", f"{OUT}/video_mudo.mp4"], check=True)
total = dur(f"{OUT}/video_mudo.mp4")

# voice track: each line delayed to its cue
inputs, filt = [], []
for i, (line, at) in enumerate(cues):
    inputs += ["-i", f"voz/final/{line:02d}.wav"]
    ms = int(at * 1000)
    filt.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
n = len(cues)
filt.append("".join(f"[v{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,apad,atrim=0:{total:.3f}[voice]")
# music: fade in/out, ducked under the voice (sidechain), then mix and normalize
inputs += ["-i", "voz/musica.mp3"]
filt.append(f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{total:.3f},afade=t=in:d=0.4,afade=t=out:st={total-2.5:.3f}:d=2.5,volume=0.5[mus]")
filt.append("[voice]asplit=2[vo][vsc]")
filt.append("[mus][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]")
filt.append("[vo][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[mix]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[mix]", "-c:a", "pcm_s16le", f"{OUT}/mix.wav"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{OUT}/video_mudo.mp4", "-i", f"{OUT}/mix.wav", "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", f"{OUT}/seguro_de_vida.mp4"], check=True)
json.dump({"cues": cues, "total": total}, open(f"{OUT}/cues.json", "w"), indent=1)
print("total", round(total, 2), "s; cues", [(l, round(a, 2)) for l, a in cues])
