import random

def creating_hand_built_games():
    ''' This function creates the handmade games for the project
    It will egennerate all the tables then overwtie 000, 111, 222'''
    game = {}
    
    for x in range(3):
        for y in range(3):
            for z in range(3):
                game[(x,y,z)] = 10 + 5*x +4*y +3*z
                
    game[(0,0,0)] = 100
    game[(1,1,1)] = 50
    game[(2,2,2)] = 75
    
    return game

def get_neighboring_profiles(profile):
    neighbors = []
    
    for player in range(3):
        for action in range(3):
            
            if action != profile[player]:
                new_profile = list(profile)
                new_profile[player] = action
                
                neighbors.append(tuple(new_profile))
    return neighbors

def is_a_pne(game, profile):
    current_payoff = game[profile]
    
    for neighbor in get_neighboring_profiles(profile):
        if game[neighbor] > current_payoff:
            return False
    return True

def find_all_pne(game):
    equilibria = []
    
    for profile in game:
        if is_a_pne(game, profile):
            equilibria.append(profile)
    return equilibria

def create_random_game():
    game = {}
    
    payoffs = list(range(27))
    random.shuffle(payoffs)
    
    index = 0
    
    for x in range(3):
        for y in range(3):
            for z in range(3):
                game[(x,y,z)] = (payoffs[index] * 100) //26
                index+=1
    return game
    
def generate_random_game():
    list_of_games = []

    index = 0
    while len(list_of_games) < 20:
        game =create_random_game()
        
        equilibria = find_all_pne(game)
        
        lowest_pne = min(game[p] for p in equilibria)
        
        if lowest_pne <= 60 and game not in list_of_games:
            list_of_games.append(game)
    return list_of_games