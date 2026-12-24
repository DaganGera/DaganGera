"""Turn captured frames into a looping AVIF and a still WebP.

    python scripts/encode.py <frames dir> <name> [crf]

The last few frames are dissolved into the first ones, so the loop has no jump.
The loop is then turned so that it begins on its best frame, which is also the
still that readers get if they prefer less motion. Needs Pillow and ffmpeg.
"""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

src, name, crf = Path(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "30"
out = Path(__file__).parent.parent / "assets"
info = json.loads((src / "info.json").read_text())
N, K = info["frames"], info["fade"]
start = max(info["start"], K) if N > 48 else 0  # never begin inside the dissolve
size = Image.open(src / "0000.png").size
size = (size[0] // 2 * 2 - 2, size[1] // 2 * 2 - 2)  # even, and clear of the page edge
frame = lambda i: Image.open(src / f"{i:04d}.png").convert("RGB").crop((0, 0, *size))

frame(start).save(out / f"{name}.webp", quality=88, method=6)
if N > 48:
    ff = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{size[0]}x{size[1]}", "-r", str(info["fps"]), "-i", "-",
         "-vf", "scale=out_color_matrix=bt709:out_range=pc,format=yuv420p10le", "-color_primaries", "bt709", "-color_trc", "iec61966-2-1",
         "-colorspace", "bt709", "-color_range", "pc", "-c:v", "libsvtav1", "-preset", "5", "-crf", crf, "-svtav1-params", "tune=0:lp=5", "-g", "240", "-loop", "0", str(out / f"{name}.avif")],
        stdin=subprocess.PIPE)
    for j in range(N):
        i = (start + j) % N
        f = frame(i)
        if i < K:
            f = Image.blend(frame(N + i), f, (i + 1) / (K + 1))
        ff.stdin.write(f.tobytes())
    ff.stdin.close()
    if ff.wait():
        sys.exit("ffmpeg failed")
print(name, *(f"{p.suffix[1:]} {p.stat().st_size // 1024} KB" for p in sorted(out.glob(f"{name}.[aw]*"))))
