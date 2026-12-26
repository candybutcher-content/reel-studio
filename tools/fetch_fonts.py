import io
import urllib.request
import zipfile
from pathlib import Path

# The Fontshare licence allows use but not redistribution, so the files are downloaded instead of committed.
OUT = Path(__file__).resolve().parents[1] / "engine" / "public" / "fonts"
FONTS = {"tanker": ["Tanker-Regular.woff2"], "satoshi": ["Satoshi-Bold.woff2", "Satoshi-Black.woff2"]}

OUT.mkdir(parents=True, exist_ok=True)
for family, names in FONTS.items():
    with urllib.request.urlopen(f"https://api.fontshare.com/v2/fonts/download/{family}", timeout=60) as r:
        archive = zipfile.ZipFile(io.BytesIO(r.read()))
    for name in names:
        member = next(m for m in archive.namelist() if m.endswith("/" + name))
        (OUT / name).write_bytes(archive.read(member))
        print(name)
