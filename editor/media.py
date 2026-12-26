import hashlib
import json
import subprocess
import wave

import numpy as np

from .cut import tighten, unheard
from .project import FPS, H, W, save

CLIPS = {".mp4", ".mov", ".mkv", ".m4v", ".webm"}
VOICE = (
    "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,"
    "loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000"
)


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def probe(path, entries, *args):
    out = subprocess.run(
        ["ffprobe", "-v", "error", *args, "-show_entries", entries, "-of", "json", str(path)],
        check=True, capture_output=True, text=True,
    )
    return json.loads(out.stdout)


def file_hash(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha1").hexdigest()[:12]


def raw_clips(project):
    return sorted(p for p in (project / "raw").iterdir() if p.suffix.lower() in CLIPS)


def ingest(project):
    clips = raw_clips(project)
    if not clips:
        raise SystemExit(f"no footage in {project / 'raw'}")
    media = project / "media"
    media.mkdir(exist_ok=True)
    parts, labels, inputs, expected = [], "", [], 0
    for i, clip in enumerate(clips):
        inputs += ["-i", clip]
        info = probe(clip, "stream=codec_type:format=duration")
        if not any(s["codec_type"] == "audio" for s in info["streams"]):
            raise SystemExit(f"{clip.name} has no audio track")
        # Phone audio starts up to 0.15 s after the video. Padding it to zero here keeps one clock for
        # word times, cuts and frames, and apad/atrim keeps later clips in sync after the concat.
        n = int(float(info["format"]["duration"]) * FPS)
        expected += n
        parts.append(
            f"[{i}:v]fps={FPS}:start_time=0,scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={W}:{H},setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,trim=end_frame={n},setpts=PTS-STARTPTS[v{i}];"
            f"[{i}:a]aresample=48000:async=1:first_pts=0,aformat=channel_layouts=mono,apad,atrim=end_sample={n * 48000 // FPS}[a{i}]"
        )
        labels += f"[v{i}][a{i}]"
    graph = ";".join(parts) + (
        f";{labels}concat=n={len(clips)}:v=1:a=1[v][a];[v]split[full][s];[s]scale=540:960[small];"
        f"[a]{VOICE},asplit=3[a1][a2][a3]"
    )
    ffmpeg(
        *inputs, "-filter_complex", graph,
        "-map", "[full]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-g", "15", media / "source.mp4",
        "-map", "[small]", "-map", "[a1]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26", "-g", "15",
        "-c:a", "aac", "-movflags", "+faststart", media / "preview.mp4",
        "-map", "[a2]", "-c:a", "pcm_s16le", media / "voice.wav",
        "-map", "[a3]", "-ar", "16000", "-c:a", "pcm_s16le", media / "speech.wav",
    )
    frames = int(probe(media / "source.mp4", "stream=nb_frames", "-select_streams", "v")["streams"][0]["nb_frames"])
    samples, rate = read_wav(media / "speech.wav")
    if frames != expected or abs(len(samples) / rate - frames / FPS) > 1 / FPS:
        raise SystemExit(f"footage came out as {frames} frames and {len(samples) / rate:.3f} s of sound, expected {expected} frames")
    hop = rate // 50
    n = len(samples) // hop
    peaks = np.abs(samples[: n * hop].reshape(n, hop)).max(axis=1)
    save(media / "source.json", {
        "id": file_hash(media / "source.mp4") + file_hash(media / "voice.wav"),
        "frames": frames,
        "clips": [{"name": c.name, "size": c.stat().st_size, "mtime": c.stat().st_mtime_ns} for c in clips],
        "peaks": [round(float(p), 2) for p in peaks],
    })
    return frames


def read_wav(path):
    with wave.open(str(path), "rb") as f:
        rate = f.getframerate()
        return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768, rate


def transcribe(project, model="small", prompt=""):
    from faster_whisper import WhisperModel

    samples, rate = read_wav(project / "media" / "speech.wav")
    whisper = WhisperModel(model, device="cpu", compute_type="int8")

    def hear(start, end):
        segments, _ = whisper.transcribe(
            samples[int(start * rate) : int(end * rate)], word_timestamps=True, beam_size=5, initial_prompt=prompt or None,
            condition_on_previous_text=False,
        )
        words = []
        for w in (w for s in segments for w in s.words):
            text = w.word.strip()
            if text.startswith("-") and words:
                words[-1]["w"] += text
                words[-1]["e"] = round(min(end, start + float(w.end)), 3)
            elif text:
                words.append({"w": text, "s": round(min(end, start + float(w.start)), 3), "e": round(min(end, start + float(w.end)), 3)})
        return words

    words = tighten(hear(0, len(samples) / rate), samples, rate)
    for a, b in unheard(words, samples, rate):
        words += [w for w in hear(max(0, a - 0.2), b + 0.2) if a <= (w["s"] + w["e"]) / 2 <= b]
    words.sort(key=lambda w: w["s"])
    save(project / "words.json", words)
    return words
