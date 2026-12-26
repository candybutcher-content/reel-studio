import sys
from pathlib import Path

from PIL import Image

src = Path(sys.argv[1])
files = sorted(src.glob("*.png"))
cols, rows, w, h = 4, 3, 480, 270
for n in range(0, len(files), cols * rows):
    sheet = Image.new("RGB", (cols * w, rows * h))
    for k, f in enumerate(files[n : n + cols * rows]):
        sheet.paste(Image.open(f).convert("RGB").resize((w, h)), ((k % cols) * w, (k // cols) * h))
    sheet.save(src.parent / f"sheet-{src.name}-{n // (cols * rows):02d}.png")
