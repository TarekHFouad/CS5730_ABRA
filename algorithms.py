import game
import random
def get_player_profiles(profile, player):
    possible_profiles = []
    
    for action in range(3):
        new_profile = list(profile)
        new_profile[player] = action
        
        possible_profiles.append(tuple(new_profile))
    return possible_profiles

def get_eligible_profiles(game, profile, player, beta_value):
    
    eligible_profiles = []
    possible_profiles = get_player_profiles(profile, player)
    
    max_payoff = max(game[p] for p in possible_profiles)
    
    threshold = max_payoff - beta_value
    
    for prof in possible_profiles:
        if game[prof] >= threshold:
            eligible_profiles.append(prof)
    
    return eligible_profiles

def abra_update(game, profile, beta):
    player_picked = random.randint(0,2)
    
    eligible_profiles = get_eligible_profiles(game, profile, player_picked, beta)
    
    selected_eligible_profiles = random.choice(eligible_profiles)
    
    return selected_eligible_profiles

def decreasing_beta(t):
    
    if t > 800:
        return 0
    else:
        return 30*((800-t)/799)


