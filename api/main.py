from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from model.recommender import recommend as recommend_movie

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/recommend")
def get_recommend(movie: str):

    result = recommend_movie(movie)

    return {
        "recommendations": result
    }