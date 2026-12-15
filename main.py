from game import creating_hand_built_games, get_neighboring_profiles, find_all_pne, generate_random_game
from algorithms import get_player_profiles, get_eligible_profiles, abra_update, decreasing_beta
from simulation import run_simulation, calculate_avrage_payoff
from experiments import run_repeated_simulation, run_game_experiment, run_all_settings, run_all_experements
from analysis import caluclate_mean_payoff, calculate_outperform_percentage, find_worst_pne, calculate_escape_percentage, get_worst_pne_results, summarize_game_results
from store_data import save_results, load_results

import random
def main_testing_sec():
        game = creating_hand_built_games()

        for profile, payoff in game.items():
            print(profile, payoff)
            
        print("Total profiles: ", len(game))

        neighbors = get_neighboring_profiles((1, 1, 1))

        for profile in neighbors:
            print(profile)
            
        equilibria = find_all_pne(game)

        for profile in equilibria:
            print(profile, game[profile])
            
        lowest_pne = min(game[p] for p in equilibria)
        highest_payoff = max(game.values())

        print("Lowest PNE: ", lowest_pne)
        print("Highest Payoff: ", highest_payoff)    

        games = generate_random_game()

        print("Total games:", len(games))

        for random_game in games:
            equilibria = find_all_pne(random_game)
            lowest_pne = min(random_game[p] for p in equilibria)
            
            print("Lowest PNE: ", lowest_pne)


        #Abra implementation
        print(get_player_profiles((1, 1, 1), 0))

        print(get_eligible_profiles(game, (1,1,1), 0, 22))
        print(get_eligible_profiles(game, (1,1,1), 0, 23))
        print(get_eligible_profiles(game, (1,1,1), 0, 100))

        print("ABRA update function")
        profile = (1,1,1)

        for i in range(20):
            new_profile = abra_update(game, profile, 23)
            print(new_profile, game[new_profile])
            
        for t in [1,200,400,600,799,800,801,1000]:
            print(t,decreasing_beta(t))
            

        # Best Response
        best_response_results, best_response_escaped = run_simulation(game, (1,1,1), 0)
        # Fixed ABRA
        fixed_abra_results, fixed_abra_escaped = run_simulation(game, (1,1,1), 23)
        # Decreasing ABRA
        decreasing_abra_results, decreasing_abra_escaped = run_simulation(game, (1,1,1), 30, True)

        print("Best Response length:", len(best_response_results))
        print("Fixed ABRA length:", len(fixed_abra_results))
        print("Decreasing ABRA length:", len(decreasing_abra_results))


        print("Best Response: ", calculate_avrage_payoff(best_response_results))
        print("Fixed ABRA: ", calculate_avrage_payoff(fixed_abra_results))
        print("Decreasing ABRA: ", calculate_avrage_payoff(decreasing_abra_results))

        print("Best Response Escaped: ", best_response_escaped)
        print("Fixed ABRA Escaped: ", fixed_abra_escaped)
        print("Decreasing ABRA Escaped: ", decreasing_abra_escaped)


        payoffs, escaped = run_simulation(game, (1,1,1), 0)

        print("Average payoff:", calculate_avrage_payoff(payoffs))
        print("Escaped:", escaped)

        print()

        results = run_repeated_simulation(game,(1,1,1), 0)
        print("Total runs: ", len(results))

        for result in results:
            print(result["average_payoff"], result["escaped"])
            
        print()

        results_23 = run_repeated_simulation(game,(1,1,1), 23)
        print("Total runs: ", len(results_23))

        for result in results_23:
            print(result["average_payoff"], result["escaped"])
            
        results_100 = run_repeated_simulation(game,(1,1,1), 100)
        print("Total runs: ", len(results_100))

        for result in results_100:
            print(result["average_payoff"], result["escaped"])
            
        print()

        results_games = run_game_experiment(game, 0)
        print("Total runs: ", len(results_games))

        for result in results_games:
            print(result["starting_profile"], result["average_payoff"],result["escaped"])
            
        print()

        results_settings = run_all_settings(game)

        print("Total settings: ", len(results_settings))

        for setting, runs in results_settings.items():
            print("setting: ", setting, "Total runs: ", len(runs))
            
        print()

        all_results = results_settings

        summary = summarize_game_results(game, all_results)
        print("lowest PNE: ", summary["lowest_pne"])
        print("Highest payoff: ", summary["highest_payoff"])

        for setting, statistics in summary["settings"].items():
            
            
            print("Setting: ", setting)
            print("Mean payoff: ", statistics["mean_payoff"])
            print("Outperform percentage:", statistics["outperform_percentage"])
            print("Escape percentage:", statistics["escape_percentage"])
            print("History length:", len(statistics["mean_payoff_history"]))
            print()
            print()
        print(find_worst_pne(game))

        random.seed(42)

        all_results = run_all_experements()

        print("handBuilt games complete")
        print("Random games completed", len(all_results["random_games"]))

        save_results(all_results, "test_results.pkl")
        print("Results saved successfully")

def main_experement_function_run():
    random.seed(42)
    
    all_results = run_all_experements()
    
    save_results(all_results, "Final_results.pkl")
    
    print("Hand-built game completed")
    print("Random games completed:", len(all_results["random_games"]))
    
    print("All results saved successfully")

if __name__ == "__main__":
    #main_testing_sec()
    main_experement_function_run()