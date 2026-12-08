from fastapi import FastAPI

from app.schemas import PredictRequest, PredictResponse, BatchPredictRequest, BatchPredictResponse
from app.inference import predict, predict_batch, model_config

app = FastAPI()

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.get('/info')
def info():
    return model_config

@app.post('/predict', response_model=PredictResponse)
def predict_endpoint(request: PredictRequest):
    return predict(request.text)

@app.post('/batch_predict', response_model=BatchPredictResponse)
def batch_predict_endpoint(request: BatchPredictRequest):
    return {'predictions': predict_batch(request.texts)}