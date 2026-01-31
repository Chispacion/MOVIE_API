import httpx
from fastapi import HTTPException
from clients.movieClient import MovieClient
from DTOs.movieDtos import MovieResponseDTO
from appsettings import AppSettings


class MovieService:

    def __init__(self):
        if not AppSettings.TMDB_API_KEY:
            raise HTTPException(
                status_code=500,
                detail="TMDB_API_KEY no está configurada"
            )
        self.client = MovieClient()

    async def search_movies(
        self,
        query: str,
        page: int,
        http_client: httpx.AsyncClient
    ):
        data = await self.client.search_movie(query, page, http_client)

        return [
            MovieResponseDTO(
                id=m["id"],
                title=m["title"],
                overview=m.get("overview"),
                release_date=m.get("release_date"),
                vote_average=m["vote_average"]
            )
            for m in data["results"]
        ]

    async def get_actor_movies(
        self,
        actor_name: str,
        http_client: httpx.AsyncClient
    ):
        # Llamamos al cliente para obtener películas del actor
        data = await self.client.get_actor_movies(actor_name, http_client)

        movies = data.get("movies", [])

        # Mapear y filtrar películas con id válidos
        return [
            MovieResponseDTO(
                id=m["id"],
                title=m.get("title", ""),
                overview=m.get("overview"),
                release_date=m.get("release_date"),
                vote_average=float(m.get("vote_average") or 0.0)
            )
            for m in movies if m.get("id") is not None
        ]
