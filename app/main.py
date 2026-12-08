from fastapi import FastAPI

from app.schemas import PredictionRequest, PredictionResponse
from app.inference import predict

app = FastAPI()

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/predict', response_model=PredictionResponse)
def predict_endpoint(request: PredictionRequest):
    return predict(request.text)