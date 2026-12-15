import matplotlib.pyplot as plt
from store_data import load_results
from analysis import calculate_random_game_mean, calculate_random_game_mean_history
from analysis import calculate_random_game_mean_history

# Any results above 0 means that we were able to get better results thn the worst NE and any bellow means we did not
def plot_mean_payoff_difference(random_game_summaries):
    beta_values = [0,5,10,15,20,22,23,24,30,50,100,"decreasing"]
    
    mean_differences = []
    labels = []
    
    for beta in beta_values:
        # Calc mean payoff diffrence
        mean_difference = calculate_random_game_mean(random_game_summaries, beta, "mean_payoff_difference")
        # Append the diffrence to mean_diffrences
        mean_differences.append(mean_difference)
        # Append the beta as a string to labels
        labels.append(str(beta)) 
        
    # Create the graph
    plt.figure(figsize=(10,5))
    plt.bar(labels, mean_differences)
    
    plt.xlabel("Beta Setting")
    plt.ylabel("Mean Payoff Difference")
    
    plt.title("Mean Payoff Diffrence from lowesr PNE accross 20 random games")
    
    plt.axhline(y=0,color="black")
    
    plt.tight_layout()
    
    plt.savefig("mean_payoff_difference.png", dpi=300)
    
    plt.show()
    plt.close()
    
# This shows the percentage of tests that outperform the worst PNE
def plot_outperform_percentage(random_game_summaries):

    beta_values = [0,5,10,15,20,22,23,24,30,50,100,"decreasing"]

    outperform_percentages = []
    labels = []

    for beta in beta_values:

        # Calculate the outperform percentage for this beta
        percentage = calculate_random_game_mean(random_game_summaries, beta, "outperform_percentage")
        # Store the percentage
        outperform_percentages.append(percentage)
        # Store the beta label
        labels.append(str(beta))

    # Create the bar graph
    plt.figure(figsize=(10, 5))
    plt.bar(labels, outperform_percentages)

    # Label the axes
    plt.xlabel("Beta Setting")
    plt.ylabel("Outperform Percentage (%)")
    plt.title("Percentage of Runs Outperforming Lowest PNE")

    plt.ylim(0, 105)
    plt.tight_layout()
    plt.savefig("outperform_percentage.png", dpi=300)
    plt.show()
    plt.close()

# This shows how often a user escaped WPNE, however, only when started at WPNE
def plot_worst_pne_comparison(random_game_summaries):
    beta_values = [0,5,10,15,20,22,23,24,30,50,100,"decreasing"]
    escape_percentages = []
    outperform_percentages = []
    labels = []

    for beta in beta_values:

        # Calculate the escape percentage
        escape = calculate_random_game_mean(random_game_summaries, beta, "escape_percentage")
        # Calculate the outperform percentage
        outperform = calculate_random_game_mean(random_game_summaries, beta, "worst_pne_outperform_percentage")

        # Store the results
        escape_percentages.append(escape)
        outperform_percentages.append(outperform)
        labels.append(str(beta))

    positions = range(len(beta_values))
    width = 0.4

    plt.figure(figsize=(12, 6))

    # Escape percentage bars
    plt.bar([x - width/2 for x in positions], escape_percentages, width, label="Escaped Worst PNE")
    # Outperform percentage bars
    plt.bar([x + width/2 for x in positions], outperform_percentages, width, label="Outperformed Worst PNE")

    # Add labels and title
    plt.xticks(positions, labels)
    plt.xlabel("Beta Setting")
    plt.ylabel("Percentage (%)")
    plt.title("Escape vs. Outperform Percentage Starting at Worst PNE")

    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    # Save and display the graph
    plt.savefig("worst_pne_comparison.png", dpi=300)
    plt.show()
    plt.close()

# Line graph showing Best response vs mean payoff
def plot_hand_built_mean_payoff(hand_built_summary):
    beta_values = [0,5,10,15,20,22,23,24,30,50,100]
    mean_payoffs = []

    for beta in beta_values:

        # Get the mean payoff for this beta
        mean_payoff = hand_built_summary["settings"][beta]["mean_payoff"]

        # Store the mean payoff
        mean_payoffs.append(mean_payoff)

    # Create the line graph
    plt.figure(figsize=(10, 5))
    plt.plot(beta_values, mean_payoffs, marker="o")

    # Add Best Response reference line
    plt.axhline(y=mean_payoffs[0], linestyle="--", label="Best Response")

    # Label the axes
    plt.xlabel("Beta Value")
    plt.ylabel("Mean Payoff")

    plt.title("Fixed Beta vs. Mean Payoff - Hand-Built Game")

    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    plt.savefig("hand_built_mean_payoff.png", dpi=300)
    plt.show()
    plt.close()
# Line graph showing BR vs ABRA for random games
def plot_random_games_mean_payoff(random_game_summaries):
    beta_values = [0,5,10,15,20,22,23,24,30,50,100]
    mean_payoffs = []

    for beta in beta_values:
        # Calculate the mean payoff across all random games
        mean_payoff = calculate_random_game_mean(random_game_summaries, beta, "mean_payoff")

        # Store the mean payoff
        mean_payoffs.append(mean_payoff)

    # Create the line graph
    plt.figure(figsize=(10, 5))
    plt.plot(beta_values, mean_payoffs, marker="o")

    # Add Best Response reference line
    plt.axhline(y=mean_payoffs[0], linestyle="--", label="Best Response")

    # Label the axes
    plt.xlabel("Beta Value")
    plt.ylabel("Mean Payoff")

    plt.title("Fixed Beta vs. Mean Payoff Across 20 Random Games")

    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    # Save and display the graph
    plt.savefig("random_games_mean_payoff.png", dpi=300)
    plt.show()
    plt.close()
    
#
def plot_mean_payoff_history(random_game_summaries):

    # Calculate the mean payoff history for each method
    best_response_history = calculate_random_game_mean_history(random_game_summaries, 0)

    fixed_abra_history = calculate_random_game_mean_history(random_game_summaries, 30)

    decreasing_abra_history = calculate_random_game_mean_history(random_game_summaries, "decreasing")

    # Create the update numbers for the x-axis
    updates = range(1, 1001)

    # Create the graph
    plt.figure(figsize=(12, 6))

    # Plot the three methods
    plt.plot(updates, best_response_history, label="Best Response")

    plt.plot(updates, fixed_abra_history, label="Fixed ABRA (Beta = 30)")

    plt.plot(updates, decreasing_abra_history, label="Decreasing ABRA")

    # Mark where decreasing beta reaches zero
    plt.axvline(x=800, linestyle="--", color="gray", label="Decreasing Beta Reaches 0")

    # Label the axes
    plt.xlabel("Update Number")
    plt.ylabel("Mean Payoff")

    plt.title("Mean Payoff Over 1000 Updates Across 20 Random Games")

    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    # Save and display the graph
    plt.savefig("mean_payoff_history.png", dpi=300)
    plt.show()
    plt.close()

#
def plot_hand_built_mean_payoff_history(hand_built_summary):

    # Retrieve the mean payoff histories
    best_response_history = hand_built_summary["settings"][0]["mean_payoff_history"]
    fixed_abra_history = hand_built_summary["settings"][30]["mean_payoff_history"]
    decreasing_abra_history = hand_built_summary["settings"]["decreasing"]["mean_payoff_history"]

    # Create the update numbers
    updates = range(1, 1001)

    # Create the graph
    plt.figure(figsize=(12, 6))

    plt.plot(updates, best_response_history, label="Best Response")

    plt.plot(updates, fixed_abra_history, label="Fixed ABRA (Beta = 30)")

    plt.plot(updates, decreasing_abra_history, label="Decreasing ABRA")

    # Mark when beta reaches zero
    plt.axvline(x=800, linestyle="--", color="gray", label="Decreasing Beta Reaches 0")

    # Add reference lines for the three PNE payoffs
    plt.axhline(y=100, linestyle=":", color="gray")
    plt.axhline(y=75, linestyle=":", color="gray")
    plt.axhline(y=50, linestyle=":", color="gray")

    plt.xlabel("Update Number")
    plt.ylabel("Mean Payoff")
    plt.title("Mean Payoff Over 1000 Updates - Hand-Built Game")

    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()

    plt.savefig("hand_built_mean_payoff_history.png", dpi=300)
    plt.show()
    plt.close()

if __name__ == "__main__":
    all_results = load_results("Final_results.pkl")
    random_game_summaries = all_results["random_games"]
    hand_built_summary = all_results["hand_built"]
    
    plot_mean_payoff_difference(random_game_summaries)
    plot_outperform_percentage(random_game_summaries)
    plot_worst_pne_comparison(random_game_summaries)
    plot_hand_built_mean_payoff(hand_built_summary)
    plot_random_games_mean_payoff(random_game_summaries)
    plot_mean_payoff_history(random_game_summaries)
    plot_hand_built_mean_payoff_history(hand_built_summary)