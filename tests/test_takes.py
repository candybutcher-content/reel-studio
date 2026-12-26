import numpy as np
import pytest

from editor.cut import autocut, check_cut

LINE = "so I built a bot that writes openers"


def cut(*parts, script="", gap=0.5, speeds=None, levels=None):
    words, t = [], 0
    samples = np.zeros(5000, np.float32)
    for i, part in enumerate(parts):
        step = speeds[i] if speeds else 0.1
        for word in part.split():
            end = t + step
            words.append({"w": word, "s": t, "e": end})
            samples[int(t * 1000):int(end * 1000)] = levels[i] if levels else 0.1
            t = end
        t += gap
    frames = round((words[-1]["e"] + 0.2) * 30)
    segs = autocut(words, samples, 1000, frames, script.split() or None)
    check_cut(segs, frames)
    assert len(segs) == len(parts)
    return segs


@pytest.mark.parametrize("last", [
    "so I built a bot that wr",
    "so I built a bot that writes op",
    "so I built a bot",
    "so I um built a bot that writes openers",
    "so I built a a bot that writes openers",
    "so I built I built a bot that writes openers",
    "so I built a bot that wr- writes openers",
])
def test_clean_first_take(last):
    a, b = cut(LINE, last)
    assert a["keep"] and "better" not in a
    assert not b["keep"] and b["reason"] == "retake" and b["better"] == a["id"]


def test_split_and_broken_attempts_point_to_middle():
    a, b, c, d = cut("so I", "built a bot that writes openers", LINE, "so I built a bot that")
    assert c["keep"]
    for s in (a, b, d):
        assert not s["keep"] and s["reason"] == "retake" and s["better"] == c["id"]


def test_split_last_loses_to_continuous():
    a, b, c = cut(LINE, "so I built a bot", "that writes openers")
    assert a["keep"] and b["better"] == c["better"] == a["id"]


def test_equal_split_attempts_keep_last_and_link_to_start():
    a, b, c, d = cut("so I built", "a bot that writes openers", "so I built a bot", "that writes openers")
    assert c["keep"] and d["keep"]
    assert a["better"] == b["better"] == c["id"]


def test_script_protects_missing_word_even_with_bad_audio():
    a, b = cut(LINE, "so I built a bot that writes", script="Intro. " + LINE + ". Bye.", levels=[1, 0.1])
    assert a["keep"] and b["better"] == a["id"]


def test_scripted_echo():
    phrase = "here we go"
    assert all(s["keep"] for s in cut(phrase, "take a look", phrase, script="Here we go! Take a look. Here we go."))


def test_script_prefers_exact_line_over_extra_words():
    a, b = cut(LINE, LINE + " for you", script=LINE)
    assert a["keep"] and b["better"] == a["id"]


def test_script_protects_internal_omission():
    a, b = cut(LINE, "so I built a bot that openers", script=LINE, levels=[1, 0.1])
    assert a["keep"] and b["better"] == a["id"]


def test_script_protects_a_word_that_looks_like_a_restart():
    line = "we can go google it"
    a, b = cut(line, "we can google it", script=line)
    assert a["keep"] and b["better"] == a["id"]


def test_separate_lines_and_standalone_filler():
    a, b, c, d, e = cut("here we go", "um", "here we go", "try this now", "try this now")
    assert b["reason"] == "filler" and "better" not in b
    assert a["better"] == c["id"] and d["better"] == e["id"]
    assert c["keep"] and e["keep"]


@pytest.mark.parametrize("parts", [
    ("No code.", "No servers.", "No budget."),
    ("one two", "one two three"),
    ("now it can see", "now it can tap buttons for you"),
    ("Claude reads your files.", "Claude writes the code."),
])
def test_distinct_lines(parts):
    assert all(s["keep"] for s in cut(*parts))


def test_far_apart():
    assert all(s["keep"] for s in cut("here we go", "here we go", gap=26))


@pytest.mark.parametrize("speed,level,keep_last", [
    (0.04, 0.1, False), (0.2, 0.1, False), (0.1, 0.01, False),
    (0.1, 0.5, False), (0.1, 1, False), (0.11, 0.11, True),
])
def test_delivery(speed, level, keep_last):
    intro, a, b = cut("first some context", LINE, LINE, speeds=[0.1, 0.1, speed], levels=[0.1, 0.1, level])
    assert intro["keep"] and b["keep"] == keep_last and a["keep"] != keep_last


def test_small_word_or_misheard_name_is_still_the_same_line():
    a, b = cut("Claude Code is a terminal tool that", "cloud Code is the terminal tool that writes files")
    assert a["better"] == b["id"] and b["keep"]


def test_a_line_tried_for_longer_than_the_window_keeps_one_take():
    segs = cut(*["First we have Claude"] * 4, gap=12)
    assert [s["keep"] for s in segs] == [False, False, False, True]
