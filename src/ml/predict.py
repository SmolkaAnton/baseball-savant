import pickle
from typing import Dict

MODEL_PATH = "src/ml/artifacts/model.pkl"

def predict_player_stats(player_id: int, start_year: int) -> Dict:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    # Placeholder: replace with real prediction logic
    return {
        "player_id": player_id,
        "predictions": [
            {"season": start_year, "AVG": 0.275, "HR": 28, "OBP": 0.345},
            {"season": start_year + 1, "AVG": 0.280, "HR": 30, "OBP": 0.350},
            {"season": start_year + 2, "AVG": 0.278, "HR": 27, "OBP": 0.348},
        ],
    }
