from game import find_all_pne

def caluclate_mean_payoff(results):
    total_payoff = 0
    
    for result in results:
        total_payoff += result["average_payoff"]
    
    return total_payoff / len(results)

def calculate_outperform_percentage(results, lowest_pne):
    count = 0
    
    for result in results:
        # check if the average payoff is greater
        # than the lowest PNE
        if result["average_payoff"] > lowest_pne:
            # If it is increment count
            count += 1
    #calculate and return the percentage
    return (count / len(results)) * 100

def find_worst_pne(game):
    equalibria = find_all_pne(game)
    
    lowest_pne = min(game[p] for p in equalibria)
    
    worst_profiles = []
    
    for profile in equalibria:
        if game[profile] == lowest_pne:
            worst_profiles.append(profile)
            
    return worst_profiles

def get_worst_pne_results(game, results):
    worst_profiles = find_worst_pne(game)
    worst_results = []
    
    for result in results:
        if result["starting_profile"] in worst_profiles:
            worst_results.append(result)
            
    return worst_results

def calculate_escape_percentage(results):
    count = 0
    
    for result in results:
        # Check if simulation escaped
        if result["escaped"] == True:
            count += 1 
        
    # Calculate and return percentage
    return (count / len(results)) * 100

def calculate_mean_payoff_history(results):
    mean_payoff_history = []
    
    for t in range(1000):
        total_payoff = 0
        # loop through all the results for the sims
        for result in results:
            #add the payoff at update t to total_payoff
            total_payoff += result["payoffs"][t]
        #calculate the avrage payoff for update t
        mean_payoff = total_payoff / len(results)
        # Append the avrage to mean_payoff_history
        mean_payoff_history.append(mean_payoff)
    return mean_payoff_history

def summarize_game_results(game, all_results):
    summary = {}
    
    equlibria = find_all_pne(game)
    
    lowest_pne = min(game[p] for p in equlibria)
    highest_payoff = max(game.values())
    
    setting_summary = {}
    
    for setting, results in all_results.items():
        worst_results = get_worst_pne_results(game, results)
        mean_payoff = caluclate_mean_payoff(results)
        outperform_percentage = calculate_outperform_percentage(results, lowest_pne)
        escape_persentage = calculate_escape_percentage(worst_results)
        worst_pne_outperform_percentage = calculate_outperform_percentage(worst_results, lowest_pne)
        mean_payoff_difference = mean_payoff - lowest_pne
        mean_history = calculate_mean_payoff_history(results)
            
        setting_summary[setting] = {
            "mean_payoff": mean_payoff,
            "mean_payoff_difference": mean_payoff_difference,
            "outperform_percentage": outperform_percentage,
            "escape_percentage": escape_persentage,
            "worst_pne_outperform_percentage": worst_pne_outperform_percentage,
            "mean_payoff_history": mean_history,
        }
    
    
    summary["lowest_pne"] = lowest_pne
    summary["highest_payoff"] = highest_payoff
    summary["worst_profiles"] = find_worst_pne(game)
    summary["settings"] = setting_summary
    
    return summary

def calculate_random_game_mean(random_game_summaries, setting, statistic):
    total = 0
    
    for summary in random_game_summaries:
        total += summary["settings"][setting][statistic]
        
    return total / len(random_game_summaries)

def find_best_beta(random_game_summaries):
    beta_values = [0,5,10,15,20,22,23,24,30,50,100]
    
    beta_means = {}
    best_beta =[]
    
    for beta in beta_values:
        
        # Calc the mean payoff for this beta
        mean_payoff = calculate_random_game_mean(random_game_summaries, beta, "mean_payoff")
        # Store it in beta_means
        beta_means[beta] = mean_payoff
        
    #Find the highest mean payoff
    highest_mean = max(beta_means.values())
    # Loop the beta_means
    for beta, mean in beta_means.items():
        # if the mean payoff matches th highest mean
        # add beta to best betas
        if mean == highest_mean:
            best_beta.append(beta) 
    
    #return best_beta and highest mean payoff
    
    return best_beta, highest_mean

def count_games_outperformed(random_game_summaries, setting, comparison):
    count = 0
    
    for summary in random_game_summaries:
        if summary["settings"][setting]["mean_payoff"] > summary["settings"][comparison]["mean_payoff"]:
            count +=1
    return count

def calculate_random_game_mean_history(random_game_summaries, setting):
    mean_history = []
    
    for t in range(1000):
        total_payoff = 0
        
        for summary in random_game_summaries:
            total_payoff += summary["settings"][setting]["mean_payoff_history"][t]
        avrage_payoff = total_payoff / len(random_game_summaries)
        
        mean_history.append(avrage_payoff)
    return mean_history

