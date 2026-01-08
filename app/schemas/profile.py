from pydantic import BaseModel
from typing import Optional, List

class ProfileCreate(BaseModel):
    username: str
    notes: Optional[str] = None
    tags: Optional[List[str]] = None


class ProfileResponse(BaseModel):
    username: str
    github_id: int
    public_repos: int
    followers: int
    following: int
    profile_url: str
    notes: Optional[str]
    tags: Optional[list]

    class Config:
        from_attributes = True
