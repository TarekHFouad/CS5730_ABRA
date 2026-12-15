import pickle

def save_results(results, filename="experiment_results.pkl"):
    with open(filename, "wb") as file: # wb is for binary
        pickle.dump(results, file) # saves python object to a file
        
def load_results(filename="experiment_results.pkl"):
    with open(filename, "rb") as file: # read that saved binary
        results = pickle.load(file) # loads the python object we saved
        
    return results