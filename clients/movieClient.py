import httpx
from fastapi import HTTPException
from appsettings import AppSettings

class MovieClient:

    async def search_movie(
        self,
        title: str,
        page: int,
        http_client: httpx.AsyncClient
    ) -> dict:

        response = await http_client.get(
            f"{AppSettings.TMDB_BASE_URL}/search/movie",
            params={
                "api_key": AppSettings.TMDB_API_KEY,
                "query": title,
                "page": page,
                "language": AppSettings.LANGUAGE
            },
            timeout=AppSettings.TIMEOUT_SECONDS
        )

        response.raise_for_status()
        data = response.json()

        if not data.get("results"):
            raise HTTPException(
                status_code=404,
                detail=f"No se encontraron películas con el título '{title}'"
            )

        return data
    
    async def get_actor_movies(
        self,
        actor_name: str,
        http_client: httpx.AsyncClient
    ) -> dict:
        #  Buscar al actor por nombre
        search_response = await http_client.get(
            f"{AppSettings.TMDB_BASE_URL}/search/person",
            params={
                "api_key": AppSettings.TMDB_API_KEY,
                "language": AppSettings.LANGUAGE,
                "query": actor_name
            },
            timeout=AppSettings.TIMEOUT_SECONDS
        )

        search_response.raise_for_status()
        search_data = search_response.json()

        if not search_data.get("results"):
            raise HTTPException(
                status_code=404,
                detail=f"No se encontró ningún actor con el nombre '{actor_name}'"
            )

        actor_id = search_data["results"][0]["id"]  

        #  Obtener las películas en las que ha participado
        credits_response = await http_client.get(
            f"{AppSettings.TMDB_BASE_URL}/person/{actor_id}/movie_credits",
            params={
                "api_key": AppSettings.TMDB_API_KEY,
                "language": AppSettings.LANGUAGE
            },
            timeout=AppSettings.TIMEOUT_SECONDS
        )

        credits_response.raise_for_status()
        credits_data = credits_response.json()

        
        movies = [
            {
                "id": movie.get("id"),
                "title": movie.get("title"),
                "overview": movie.get("overview"),
                "release_date": movie.get("release_date"),
                "vote_average": movie.get("vote_average")
            }
            for movie in credits_data.get("cast", [])
        ]

        return {"actor": actor_name, "movies": movies}
