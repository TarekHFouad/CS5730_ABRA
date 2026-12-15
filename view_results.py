from store_data import load_results
from analysis import calculate_random_game_mean, find_best_beta, count_games_outperformed, calculate_random_game_mean_history
from simulation import calculate_avrage_payoff

all_results = load_results("Final_results.pkl")
random_game_summaries = all_results["random_games"]
hand_built_summary = all_results["hand_built"]

beta_values = [0, 5, 10, 15, 20, 22, 23, 24, 30, 50, 100, "decreasing"]
fixed_beta = [0, 5, 10, 15, 20, 22, 23, 24, 30, 50, 100]

num_games = len(random_game_summaries)


print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("Experement Results")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

print("HandBuilt games: 1")
print("Random games: ", num_games)
print("Total games: ", num_games + 1)
print("Number of settings: ", len(beta_values))
print("Starting profiles per game: 27")
print("Repetitions per profile: 20")
print("Updates per simulation: 1000")

total_simulations = (num_games + 1) * len(beta_values) * 27 * 20
 
print("Total simulations: ", total_simulations)
print("Total updates: ", total_simulations * 1000)

#######################################
# Question 1
#####################################

print("Q1")

print("Random Game Results")

print(f"{'beta':<15}{'Mean Payoff':>14}{'Difference':>14}{'Outperform %':>15}{'Escape %':>12}{'Woest PNE %':>15}")

for beta in beta_values:

    mean_payoff = calculate_random_game_mean(random_game_summaries, beta, "mean_payoff")
    mean_payoff_difference = calculate_random_game_mean(random_game_summaries, beta, "mean_payoff_difference")
    outperform_percentage = calculate_random_game_mean(random_game_summaries, beta, "outperform_percentage")
    escape_percentage = calculate_random_game_mean(random_game_summaries, beta, "escape_percentage")
    worst_pne_outperform = calculate_random_game_mean(random_game_summaries, beta, "worst_pne_outperform_percentage")

    print(f"{str(beta):<15}{mean_payoff:>14.2f}"
              f"{mean_payoff_difference:>14.2f}{outperform_percentage:>15.2f}"
              f"{escape_percentage:>12.2f}{worst_pne_outperform:>15.2f}")
    
print()
    
print("HandBuilt Game Results:")

print("Lowest PNE: ", hand_built_summary["lowest_pne"])
print("Highest payoff: ", hand_built_summary["highest_payoff"])
print("Worst PNE profiles: ", hand_built_summary["worst_profiles"])
print()
print(f"{'beta':<15}{'Mean Payoff':>14}{'Difference':>14}{'Outperform %':>15}{'Escape %':>12}{'Woest PNE %':>15}")

for beta in beta_values:
    stats = hand_built_summary["settings"][beta]
    print(f"{str(beta):<15}{stats['mean_payoff']:>14.2f}"
              f"{stats['mean_payoff_difference']:>14.2f}"
              f"{stats['outperform_percentage']:>15.2f}"
              f"{stats['escape_percentage']:>12.2f}"
              f"{stats['worst_pne_outperform_percentage']:>15.2f}")

###################################
# Q 2
###################################
print()
print("Q2")
print()

best_betas, highest_mean = find_best_beta(random_game_summaries)
best_response_mean = calculate_random_game_mean(random_game_summaries, 0, "mean_payoff")
random_mean = calculate_random_game_mean(random_game_summaries, 100, "mean_payoff")

print("Random game results: ")

print("Best fixed beta values: ", best_betas)
print("Highest mean payoff: ", highest_mean)
print("Best Response mean: ", best_response_mean)
print("Random selection mean: ", random_mean)

print("Improvment over Best Response: ", highest_mean - best_response_mean)
print("Improvment over random Selection", highest_mean - random_mean)

for beta in best_betas:
    count = count_games_outperformed(random_game_summaries, beta, 0)
    print(f"Beta {beta} outperformed Best Response in {count}/{num_games} games.")

print() 
    
hand_betas, hand_highest = find_best_beta([hand_built_summary])

print()
print("HandBuilt Game Results:")
print()

print("Best fixed beta values: ", hand_betas)
print("Highest mean payoff: ", hand_highest)
print("Best Response mean", hand_built_summary["settings"][0]["mean_payoff"])
print("Random selection mean: ", hand_built_summary["settings"][100]["mean_payoff"])

print()

################################
# Q 3
################################

print()
print("Q3")
print()

fixed_mean = calculate_random_game_mean(random_game_summaries, 30, "mean_payoff")
decreasing_mean = calculate_random_game_mean(random_game_summaries, "decreasing", "mean_payoff")

print("Random Game Results: ")

print("Best Response: ", best_response_mean)
print("Fixed ABRA (30): ", fixed_mean)
print("Decreasing ABRA: ", decreasing_mean)

print()

print("Decreasing vs Best Response: ", decreasing_mean - best_response_mean)
print("Decreasing vs Fixed Beta: ", decreasing_mean - fixed_mean)
print("Decreasing vs Best Fixed Beta: ", decreasing_mean - highest_mean)

count_best_response = count_games_outperformed(random_game_summaries, "decreasing", 0)

count_fixed = count_games_outperformed(random_game_summaries, "decreasing", 30)

print()

print(f"Decreasing outperformed Best Response in {count_best_response}/{num_games} games.")
print(f"decreasing outperformed Fixed Beta 30 in {count_fixed}/{num_games} games." )

print()

# Hand game

print("HandBuilt Game Results: ")
hand_best_response = hand_built_summary["settings"][0]["mean_payoff"]
hand_fixed = hand_built_summary["settings"][30]["mean_payoff"]
hand_decreasing = hand_built_summary["settings"]["decreasing"]["mean_payoff"]

print("Best response: ", hand_best_response)
print("Fixed ABRA (30): ", hand_fixed)
print("Decreasing ABRA: ", hand_decreasing)

print("Decreasing vs Best Response: ", hand_decreasing - hand_best_response)
print("Decreasing vs Fixed Beta 30: ", hand_decreasing - hand_fixed)

print()
