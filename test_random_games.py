import pytest
from game import create_random_game, get_neighboring_profiles, is_a_pne, find_all_pne, generate_random_game

game = create_random_game()
games = generate_random_game()

def test_games_size():
    assert len(game) == 27
    
def test_diffrent_payouts():
    assert len(set(game.values())) == 27

def test_payout_range():
    assert min(game.values()) == 0
    assert max(game.values()) == 100
    
def test_payout_values():
    for payoff in game.values():
        assert 0 <= payoff <=100
        
def test_num_of_games():
    assert len(games) ==20
    
def test_lowest_pne():
    for game in games:
        equalibria = find_all_pne(game)
        lowest_pne = min(game[p] for p in equalibria)
        
        assert lowest_pne <= 60
        
def test_diff_games():
    for i in range(len(games)):
        for j in range(i + 1, len(games)):
            assert games[i] != games[j]