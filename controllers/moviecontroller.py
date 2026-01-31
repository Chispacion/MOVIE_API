from fastapi import APIRouter, Depends, HTTPException
import httpx

from services.movieServices import MovieService

router = APIRouter(prefix="/movies", tags=["Movies"])

@router.get("/search")
async def search_movies(query: str, page: int = 1):
    service = MovieService()

    async with httpx.AsyncClient() as client:
        return await service.search_movies(query, page, client)


@router.get("/actor/movies", summary="Obtener películas de un actor por nombre")
async def get_actor_movies(
    actor_name: str,  # parámetro query
    service: MovieService = Depends()
):
    async with httpx.AsyncClient() as client:
        movies = await service.get_actor_movies(actor_name, client)
        if not movies:
            raise HTTPException(
                status_code=404,
                detail=f"No se encontraron películas para el actor '{actor_name}'"
            )
        return movies
