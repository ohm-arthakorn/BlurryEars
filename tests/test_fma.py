import pandas as pd

from dsp.fma import select_tracks

fake = pd.DataFrame(
    {
        "artist": [f"a{i}" for i in range(10)],
        "genre": ["Rock"] * 5 + ["Pop"] * 5,
        "listens": range(10),
    },
    index=range(10),
)


def test_select_tracks_returns_n_per_genre_times_genres():
    assert select_tracks(fake, 2).shape == (4, 3)


def test_select_tracks_picks_same_count_from_each_genre():
    counts = select_tracks(fake, 2)["genre"].value_counts()
    assert counts["Rock"] == 2
    assert counts["Pop"] == 2


def test_select_tracks_same_seed_gives_same_ids():
    a = select_tracks(fake, 2, seed=0)
    b = select_tracks(fake, 2, seed=0)
    assert a.index.equals(b.index)
