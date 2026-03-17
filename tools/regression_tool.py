



import pandas as pd
import joblib

# Load model once (pipeline includes preprocessing)
# model = joblib.load(
#     "/home/user/manipal/bengaluru_house_agent/models/model.pkl"
# )
import os
import joblib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "model.pkl")

model = joblib.load(MODEL_PATH)


def predict_price(features: dict) -> dict:
    """
    Runs price prediction using the trained sklearn pipeline.

    Assumptions:
    - Required numeric fields are already present (via conversation memory)
    - Optional categorical fields may be None
    - sanitize_features() enforces the final feature contract
    """

    # 1️⃣ Enforce model feature contract
    features = sanitize_features(features)

    # 2️⃣ Create DataFrame in EXACT training schema order
    X = pd.DataFrame(
        [{
            "area": features["area"],
            "rent": features["rent"],
            "locality": features["locality"],
            "BHK": features["BHK"],
            "facing": features["facing"],
            "bathrooms": features["bathrooms"],
            "parking": features["parking"],
        }]
    )

    # 3️⃣ Run prediction
    prediction = model.predict(X)[0]

    # 4️⃣ Return clean, JSON-safe output
    return {
        "predicted_price_per_sqft": round(float(prediction), 2)
    }

def sanitize_features(features: dict) -> dict:
    # Required numerics are already guaranteed by memory
    features["area"] = int(features["area"])
    features["rent"] = int(features["rent"])
    features["bathrooms"] = int(features["bathrooms"])
    features["BHK"] = int(features["BHK"])

    # Optional categoricals → defaults
    features["facing"] = features.get("facing") or "East"
    features["parking"] = features.get("parking") or "Bike"

    features["locality"] = features.get("locality") or "Whitefield"

    return features