
import json
import os

def save_candidate_data(data):
    os.makedirs("data", exist_ok=True)
    with open("data/candidates.json", "a") as f:
        json.dump(data, f)
        f.write("\n")
