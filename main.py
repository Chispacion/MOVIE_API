from fastapi import FastAPI
from controllers.moviecontroller import router as movie_router

app = FastAPI(
     title="Movie API"
)

@app.get("/")
def root():
    return {"status": "API Movie funcionando "}

app.include_router(movie_router)
