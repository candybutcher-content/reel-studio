from types import SimpleNamespace

import numpy as np
import pytest

from editor.music import count_words, pick, rank, tempo


@pytest.mark.parametrize("bpm", [80, 100, 124, 150])
def test_tempo_of_a_drum_beat(bpm):
    rate, rng = 16000, np.random.default_rng(1)
    x = rng.normal(0, 0.002, 25 * rate)
    for t in np.arange(0, 24.8, 60 / bpm):
        i = int(t * rate)
        x[i : i + 1600] += rng.normal(0, 0.4, 1600) * np.exp(-np.arange(1600) / 300)
    assert tempo(x.astype(np.float32), rate) == pytest.approx(bpm, abs=2)


def test_a_calm_instrumental_beats_a_song_with_words():
    calm = {"title": "calm", "words": 0, "clash": 0.1, "swing": 1.5}
    sung = {"title": "sung", "words": 45, "clash": 0.1, "swing": 1.5}
    harsh = {"title": "harsh", "words": 0, "clash": 0.5, "swing": 5}
    assert [s["title"] for s in rank([sung, harsh, calm])] == ["calm", "harsh", "sung"]


def test_only_the_song_asked_for_is_picked():
    song = lambda artist, title: {"artistName": artist, "trackName": title, "previewUrl": "x"}
    found = [song("sped now", "Better Days"), song("LAKEY INSPIRED", "Better Days (Remix)"), song("LAKEY INSPIRED", "Better Days"), song("LAKEY INSPIRED", "Better Days Ahead")]
    assert pick("Lakey Inspired - Better Days", found) is found[2]
    assert pick("Tycho - Awake", found) is None


def test_a_repeated_made_up_phrase_is_not_singing():
    heard = lambda *texts: [SimpleNamespace(text=t, no_speech_prob=0.3, avg_logprob=-0.4, compression_ratio=1.5) for t in texts]
    assert count_words(heard(*[" 1 tbh"] * 14)) == 0
    assert count_words(heard(" Can I get an amen?", " Pray for better days")) == 9
