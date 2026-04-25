from fastapi import FastAPI
from weather import fetch_weather, extract_weather, analyze
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for dev)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Weather API is running"}


@app.get("/weather/{city}")
def get_weather(city: str):
    data = fetch_weather(city)

    if not data:
        return {"error": "Could not fetch weather"}

    weather = extract_weather(data)
    analysis = analyze(weather)

    return {
        "weather": weather,
        "analysis": analysis
    }
    