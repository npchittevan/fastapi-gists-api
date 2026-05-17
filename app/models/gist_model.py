from pydantic import BaseModel
from typing import List, Optional

class Gist(BaseModel):
    id: str
    description: Optional[str]
    url: str

class GistResponse(BaseModel):
    username: str
    count: int
    gists: List[Gist]