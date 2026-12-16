# Flags glitch frames: a frame that differs much more from both neighbours than they differ from each other.
import subprocess, sys, numpy as np
p = sys.argv[1]; W, H = 90, 160
raw = subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"scale={W}:{H}","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True).stdout
f = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
bad = []
for i in range(1, len(f)-1):
    a = np.abs(f[i]-f[i-1]).mean(); b = np.abs(f[i]-f[i+1]).mean(); c = np.abs(f[i-1]-f[i+1]).mean()
    if min(a, b) > 3*c + 4: bad.append(i)
print(p, len(f), "frames, glitches:", bad)
