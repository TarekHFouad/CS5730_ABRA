from simulation import run_simulation, calculate_avrage_payoff
from game import create_random_game, creating_hand_built_games, generate_random_game
from analysis import summarize_game_results
def run_repeated_simulation(game, profile, beta, decreasing=False):
    results = []
    
    for i in range(20):
        # Run the simulation and unpack the returned values
        payoffs, escaped = run_simulation(game, profile, beta, decreasing)
        # Calculate the avrage payoff
        avrage_payoff = calculate_avrage_payoff(payoffs)
        # Create a dictonary containing the results
        result_dict = {"payoffs": payoffs,
         "average_payoff": avrage_payoff,
         "escaped": escaped}
        # Append the dictonary to results
        results.append(result_dict)
    return results

def run_game_experiment(game, beta, decreasing=False):
    all_results = []
    
    for profile in game:
        # Run 20 simulations
        results = run_repeated_simulation(game, profile, beta, decreasing)
        # Loop through the returned results
        for result in results:
            #Add the starting profile to each result
            result["starting_profile"] = profile
            # Append the result to all_results
            all_results.append(result)
            
    return all_results

def run_all_settings(game):
    all_settings_results = {}
    
    beta_values = [0, 5, 10, 15, 20, 22, 23, 24, 30, 50, 100]
    
    for beta in beta_values:
        # Run the game experement with this beta
        stored_results = run_game_experiment(game, beta)
        # Store the results in directory using beta as the key
        all_settings_results[beta] = stored_results
    # Run the decreasing ABRA experement
    stored_results_dec = run_game_experiment(game, 30, True)
    #Store the decreasing ABRA results
    all_settings_results["decreasing"] = stored_results_dec
    return all_settings_results

def run_all_experements():
    all_experement_results = {}
    
    # Creating the hand built game and random games
    hand_built_games = creating_hand_built_games()
    random_games = generate_random_game()
    
    # Running the hand games
    print("Running the hand built games here ....")
    
    results = run_all_settings(hand_built_games)
    
    all_experement_results["hand_built"] = summarize_game_results(hand_built_games, results)
    
    del results
    
    # Run random games
    
    random_game_summaries = []
#    for i in range(2):
    for i in range(len(random_games)):
        print("Running random game: ", i+1, "/", len(random_games))
        
        game = random_games[i]
        
        results = run_all_settings(game)
        
        summary = summarize_game_results(game, results)
        
        random_game_summaries.append(summary)
        
        del results
        
    all_experement_results["random_games"] = random_game_summaries
    
    all_experement_results["hand_built_game_table"] = hand_built_games
    all_experement_results["random_game_tables"] = random_games
    return all_experement_results


def analyze_results():
    return