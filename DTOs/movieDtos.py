from pydantic import BaseModel
from typing import List, Optional

class MovieResponseDTO(BaseModel):
    id: Optional[int]          
    title: str
    overview: Optional[str]
    release_date: Optional[str]
    vote_average: Optional[float]  

class MovieListResponseDTO(BaseModel):
    page: int
    total_pages: int
    total_results: int
    results: List[MovieResponseDTO]
