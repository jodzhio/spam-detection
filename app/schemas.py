from pydantic import BaseModel, Field
from typing import Literal

class PredictionRequest(BaseModel):
    text: str = Field(min_length=1, max_length=1000)

class PredictionResponse(BaseModel):
    label: Literal['spam', 'ham']
    probability: float