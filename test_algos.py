from game import creating_hand_built_games
from algorithms import get_eligible_profiles, abra_update, decreasing_beta

game = creating_hand_built_games()


def test_beta_22():
    assert get_eligible_profiles(game, (1,1,1), 0, 22) == [(1,1,1)]


def test_beta_23():
    assert get_eligible_profiles(game, (1,1,1), 0, 23) == [
        (1,1,1), (2,1,1)
    ]


def test_beta_100():
    assert len(get_eligible_profiles(game, (1,1,1), 0, 100)) == 3


def test_best_response():
    for i in range(100):
        assert abra_update(game, (1,1,1), 0) == (1,1,1)


def test_decreasing_beta():
    assert decreasing_beta(1) == 30
    assert decreasing_beta(800) == 0
    assert decreasing_beta(1000) == 0