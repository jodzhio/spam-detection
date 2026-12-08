from pathlib import Path
import joblib

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / 'artifacts' / 'pipeline.joblib'

pipeline = joblib.load(MODEL_PATH)

def predict(text: str):
    prediction = pipeline.predict([text])[0]
    probability = pipeline.predict_proba([text])[0][1]

    return {
        'label': 'spam' if prediction == 1 else 'ham',
        'probability': float(probability)
    }