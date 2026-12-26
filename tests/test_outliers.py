from tools.outliers import rank


def videos(*views):
    return [{"title": str(v), "views": v} for v in views]


def test_videos_are_ranked_against_their_own_channel():
    median, hits = rank(videos(100, 100, 100, 100, 100, 100, 350, 900), 3)
    assert median == 100
    assert [(v["views"], v["multiple"]) for v in hits] == [(900, 9.0), (350, 3.5)]


def test_a_channel_with_few_videos_or_no_views_has_no_outliers():
    assert rank(videos(1, 1, 500), 3) == (None, [])
    assert rank(videos(*[0] * 8), 3) == (0, [])
