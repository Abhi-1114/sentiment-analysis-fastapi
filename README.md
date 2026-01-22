# Sentiment Analysis Backend Service (FastAPI)

This project is a backend service built using FastAPI that provides a REST API
for real-time sentiment analysis of text input.

The focus of this project is on backend API design and server-side integration
of machine learning inference, rather than standalone model training.

## Features
- Asynchronous REST API built with FastAPI
- Real-time sentiment prediction endpoint
- Clean backend project structure
- Request validation using Pydantic schemas
- Machine learning inference integrated into server-side logic

## Tech Stack
- Python
- FastAPI
- Asyncio
- Scikit-learn
- NLTK
- Uvicorn

## API Endpoints

### Health Check
GET /

### Predict Sentiment
POST /predict

Request:
{
  "text": "I enjoy building backend systems"
}

Response:
{
  "sentiment": "Positive"
}

## Learning Outcome
This project helped me understand backend API design, asynchronous Python,
integration of AI models into backend
