from algorithms import abra_update, decreasing_beta

def run_simulation(game, profile, beta, decreasing=False):
    payoffs = []
    
    starting_profile = profile # Record the starting profile
    left_starting_profile = False # If the player ever left the starting profile
    
    for t in range(1, 1001):
        #Determin the beta value for this update
        if decreasing:
            current_beta = decreasing_beta(t)
        else:
            current_beta = beta
            
        # Call abr_update and update current profile
        profile = abra_update(game, profile, current_beta)
        
        if profile != starting_profile:
            left_starting_profile = True
        
        # Append the current payoff to payoffs
        payoffs.append(game[profile])
        
        
    return payoffs, left_starting_profile

def calculate_avrage_payoff(payoffs):
    final_payoffs = payoffs[750:]
    
    avrage_payoff = sum(final_payoffs) / len(final_payoffs)
    
    return avrage_payoff