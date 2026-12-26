import json
import re
import tempfile
import urllib.parse
import urllib.request
from functools import cache
from pathlib import Path

import numpy as np

from .check import sound
from .media import ffmpeg, read_wav

UNDER = 20


def plain(text):
    return re.sub(r"[^\w ]", "", re.sub(r"[(\[].*?[)\]]", "", text).lower()).strip()


def pick(query, found):
    # The search also returns covers, sped up versions and other songs with the same name.
    artist, _, title = query.partition(" - ")
    fits = [s for s in found if s.get("previewUrl") and plain(artist) in plain(s["artistName"]) and plain(s["trackName"]) == plain(title)]
    return min(fits, key=lambda s: len(s["trackName"]), default=None)


def find_song(query):
    url = "https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": query.replace(" - ", " "), "media": "music", "entity": "song", "limit": 25, "country": "IN"})
    with urllib.request.urlopen(url, timeout=20) as r:
        return pick(query, json.load(r)["results"])


def tempo(samples, rate):
    hop = rate // 100
    n = len(samples) // hop
    spectrum = np.abs(np.fft.rfft(samples[: n * hop].reshape(n, hop) * np.hanning(hop), axis=1))
    onset = np.maximum(np.diff(np.log1p(100 * spectrum), axis=0), 0).sum(1)
    onset = onset - onset.mean()
    size = 2 ** int(np.ceil(np.log2(2 * len(onset))))
    echo = np.fft.irfft(np.abs(np.fft.rfft(onset, size)) ** 2)[:400]
    # A beat also echoes at two and four times its length. Between 70 and 160 a minute one of the octaves fits.
    bpm = np.arange(70, 160.5, 0.5)
    lag = 6000 / bpm
    at = lambda x: np.interp(x, np.arange(len(echo)), echo)
    score = (at(lag) + 0.5 * at(2 * lag) + 0.25 * at(3 * lag)) * np.exp(-0.5 * (np.log2(bpm / 110) / 0.6) ** 2)
    return float(bpm[score.argmax()])


@cache
def whisper():
    from faster_whisper import WhisperModel

    return WhisperModel("base", device="cpu", compute_type="int8", cpu_threads=4)


def count_words(segments):
    # On music without singing Whisper repeats one made-up phrase, so each text counts once and a few words count as none.
    texts = {s.text.strip().lower() for s in segments if s.no_speech_prob < 0.6 and s.avg_logprob > -1 and s.compression_ratio < 2.4}
    n = sum(len(t.split()) for t in texts)
    return n if n >= 4 else 0


def lyrics(wav):
    # The voice filter hides some singing, and without it some rap is missed. Each pass finds what the other does not.
    options = {"condition_on_previous_text": False, "beam_size": 1, "temperature": 0}
    return max(count_words(whisper().transcribe(str(wav), **options, **extra)[0]) for extra in ({"vad_filter": True}, {"max_new_tokens": 60}))


def measure(audio, voice_lufs):
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "song.wav"
        ffmpeg("-i", audio, "-vn", "-ac", 1, "-ar", 16000, "-c:a", "pcm_s16le", wav)
        samples, rate = read_wav(wav)
        words = lyrics(wav)
    _, lufs, _ = sound(audio)
    power = np.abs(np.fft.rfft(samples)) ** 2
    hz = np.fft.rfftfreq(len(samples), 1 / rate)
    level = 10 * np.log10((samples[: len(samples) // rate * rate].reshape(-1, rate) ** 2).mean(1) + 1e-9)
    return {
        "bpm": round(tempo(samples, rate)), "words": words,
        # Speech is understood by its 1 to 4 kHz part, so music that is loud there covers it.
        "clash": round(float(power[(hz >= 1000) & (hz < 4000)].sum() / power.sum()), 3),
        "swing": round(float(level.std()), 1),
        "volume": max(1, min(100, round(100 * 10 ** ((voice_lufs - UNDER - lufs) / 20)))),
    }


def rank(songs):
    # Words fight the voice most. After that: music in the voice's range, then sudden loud and quiet parts.
    return sorted(songs, key=lambda s: min(s["words"], 40) / 10 + 6 * s["clash"] + s["swing"] / 4)


def suggest(reel, queries):
    voice = sound(reel)[1]
    songs, missing = [], []
    for query in queries:
        song = find_song(query)
        if not song:
            missing.append(query)
            continue
        with tempfile.TemporaryDirectory() as tmp:
            audio = Path(tmp) / "preview.m4a"
            with urllib.request.urlopen(song["previewUrl"], timeout=30) as r:
                audio.write_bytes(r.read())
            songs.append({"asked": query, "title": song["trackName"], "artist": song["artistName"], "link": song["trackViewUrl"], **measure(audio, voice)})
    return rank(songs), missing
