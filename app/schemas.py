from pydantic import BaseModel, Field
from typing import Literal

class PredictRequest(BaseModel):
    text: str = Field(min_length=1, max_length=1000)

class PredictResponse(BaseModel):
    label: Literal['spam', 'ham']
    probability: float

class BatchPredictRequest(BaseModel):
    texts: list[str]

class BatchPredictResponse(BaseModel):
    predictions: list[PredictResponse]