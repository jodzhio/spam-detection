from pathlib import Path
import joblib

import json

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / 'artifacts' / 'pipeline.joblib'
CONFIG_PATH = BASE_DIR / 'artifacts' / 'config.json'

with open(CONFIG_PATH, encoding='utf-8') as f:
    model_config = json.load(f)

pipeline = joblib.load(MODEL_PATH)

def predict_batch(texts: list[str]):
    predictions = pipeline.predict(texts)
    probabilities = pipeline.predict_proba(texts)[:, 1]

    return [
        {
            'label': 'spam' if pred == 1 else 'ham',
            'probability': float(prob)
        }
        for pred, prob in zip(predictions, probabilities)
    ]

def predict(text: str):
    return predict_batch([text])[0]