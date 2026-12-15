import pytest
from game import creating_hand_built_games, get_neighboring_profiles, is_a_pne, find_all_pne

game = creating_hand_built_games()

def test_games_size():
    assert len(game) == 27

def test_unanimous_profiles():
    assert game[(0,0,0)] == 100
    assert game[(1,1,1)] == 50
    assert game[(2,2,2)] == 75

def test_calculated_payoff():
    assert game[(0,1,1)] == 17
    
def test_payoff_range():
    for payoff in game.values():
        assert 0 <= payoff <= 100
        
def test_non_unanimou_profiles():
    for profile, payoff in game.items():
        if profile not in [(0,0,0), (1,1,1),(2,2,2)]:
            assert payoff <= 31
            
def test_neighbors():
    next_door_neighbors = get_neighboring_profiles((1,1,1))
    
    # 6 surounding neighbors for (1,1,1)
    assert len(next_door_neighbors) == 6 
    
    assert (0,1,1) in next_door_neighbors
    assert (2,1,1) in next_door_neighbors
    assert (1,0,1) in next_door_neighbors
    assert (1,2,1) in next_door_neighbors
    assert (1,1,0) in next_door_neighbors
    assert (1,1,2) in next_door_neighbors
    
def test_is_pne():
    assert is_a_pne(game, (0,0,0))
    assert is_a_pne(game, (1,1,1))
    assert is_a_pne(game, (2,2,2))
    assert not is_a_pne(game, (0,1,1))
    
def test_find_all_pne():
    equalibria = find_all_pne(game)
    
    assert len(equalibria) == 3
    assert (0,0,0) in equalibria
    assert (1,1,1) in equalibria
    assert (2,2,2) in equalibria