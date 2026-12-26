import datetime as dt

import pytest

from tools import morning

TODAY = dt.date(2026, 12, 26)


def reel(title, posted, views, skip=40, saved=20, days=("2026-12-26",)):
    n = {"views": views, "reach": 1000, "saved": saved, "shares": 0, "ig_reels_avg_watch_time": 9000, "reels_skip_rate": skip}
    return {"title": title, "link": "https://x", "posted": posted, "length": 30, "days": {d: n for d in days}}


def test_verdicts_and_reasons():
    h = {"followers": {"2026-12-25": 90, "2026-12-26": 100}, "reels": {
        "a": reel("hit", "2026-12-01", 5000, saved=80), "b": reel("plain", "2026-12-02", 1000), "c": reel("plain two", "2026-12-03", 1100),
        "d": reel("dud", "2026-12-04", 200, skip=80), "e": reel("new", "2026-12-26", 10)}}
    s = morning.summary(h, TODAY, ["04-stack"])
    assert {r["title"]: r["verdict"] for r in s["rows"]} == {"hit": "popped", "plain": "normal", "plain two": "normal", "dud": "flopped", "new": "too early"}
    assert "saved" in s["popped"][0]["why"] and "3 seconds" in s["flopped"][0]["why"]
    text = morning.message(s)
    assert "100 (+10)" in text and "04-stack" in text and "hint" in text


def test_reels_are_compared_at_the_same_age():
    old = reel("old", "2026-12-01", 9000)
    old["days"] = {"2026-12-04": {"views": 300}, "2026-12-26": {"views": 9000}}
    assert morning.at_age(old, 3)["views"] == 300
    assert morning.at_age(old, 1)["views"] == 300
    assert morning.at_age(old, 40)["views"] == 9000


def test_captions_cannot_inject_markup():
    s = morning.summary({"reels": {"a": reel("<script>x", "2026-12-01", 5)}}, TODAY, [])
    assert "<script>" not in morning.page(s)


def test_one_missing_metric_does_not_lose_the_rest(monkeypatch):
    def get(path, token, metric):
        if "reels_skip_rate" in metric:
            raise morning.Refused("not available")
        return {"data": [{"name": n, "values": [{"value": 7}]} for n in metric.split(",")]}

    monkeypatch.setattr(morning, "get", get)
    found = morning.numbers("1", "t")
    assert found["views"] == 7 and "reels_skip_rate" not in found


@pytest.mark.parametrize("days, renewed", [(3, False), (10, True)])
def test_token_is_renewed_every_week(tmp_path, monkeypatch, days, renewed):
    monkeypatch.setattr(morning, "LOGIN", tmp_path / "i.json")
    morning.save(morning.LOGIN, {"token": "old", "saved": (TODAY - dt.timedelta(days)).isoformat()})
    monkeypatch.setattr(morning, "get", lambda *a, **k: {"access_token": "new"})
    assert morning.fresh_token(TODAY) == ("new" if renewed else "old")
