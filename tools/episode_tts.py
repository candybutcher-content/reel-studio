import asyncio
import json
import sys
from pathlib import Path

import edge_tts
from mutagen.mp3 import MP3

ROOT = Path(__file__).resolve().parents[1]
VOICE, RATE = "en-US-AndrewNeural", "+4%"
PAD = 0.45


async def speak(text, path):
    for attempt in range(30):
        starts = []
        try:
            comm = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
            with path.open("wb") as f:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        starts.append(chunk["offset"] / 1e7)
            return starts
        except Exception as e:
            print(f"retry {attempt + 1} for {path.name}: {e!r}", flush=True)
            await asyncio.sleep(min(5 + attempt * 5, 60))
    raise RuntimeError(f"TTS failed for {path}")


def timings(tokens, starts, length):
    if len(starts) == len(tokens):
        return starts
    weights = [len(tok) + 1 for tok in tokens]
    total = sum(weights)
    out, acc = [], 0.0
    for w in weights:
        out.append(length * acc / total)
        acc += w
    return out


async def main(episode):
    script = json.loads((ROOT / "youtube" / "episodes" / episode / "script.json").read_text(encoding="utf-8"))
    audio_dir = ROOT / "engine" / "public" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    beats = []
    for i, b in enumerate(script):
        path = audio_dir / f"{i:03d}.mp3"
        starts = await speak(b["text"], path)
        await asyncio.sleep(2)
        length = MP3(path).info.length
        tokens = b["text"].split()
        words = [{"w": w, "t": round(t, 3)} for w, t in zip(tokens, timings(tokens, starts, length))]
        beats.append(b | {"audio": f"audio/{i:03d}.mp3", "dur": round(length + b.get("pad", PAD), 3), "words": words})
        print(f"{i:03d} {b['img']} {length:5.2f}s", flush=True)
    out = ROOT / "engine" / "out" / "props.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"beats": beats}, ensure_ascii=False), encoding="utf-8")
    print(f"total {sum(b['dur'] for b in beats) / 60:.2f} min")


asyncio.run(main(sys.argv[1]))
