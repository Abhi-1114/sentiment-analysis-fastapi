from fastapi import FastAPI
from app.schemas import TextInput, SentimentResponse
from app.model import predict_sentiment

app = FastAPI(title="Sentiment Analysis API")

@app.get("/")
def home():
    return {"message": "API is running 🚀"}

@app.post("/predict", response_model=SentimentResponse)
def predict(data: TextInput):
    result = predict_sentiment(data.text)
    return {"sentiment": result}
