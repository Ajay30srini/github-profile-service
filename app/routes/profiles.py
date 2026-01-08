from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.db import models
from app.schemas.profile import ProfileCreate, ProfileResponse

router = APIRouter(prefix="/profiles", tags=["profiles"])


@router.post("", response_model=ProfileResponse, status_code=status.HTTP_201_CREATED)
def create_profile(payload: ProfileCreate, db: Session = Depends(get_db)):
    existing = db.query(models.GitHubProfile).filter(
        models.GitHubProfile.username == payload.username
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Profile already exists")

    profile = models.GitHubProfile(
        username=payload.username,
        github_id=0,
        public_repos=0,
        followers=0,
        following=0,
        profile_url=f"https://github.com/{payload.username}",
        notes=payload.notes,
        tags=payload.tags,
    )

    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


@router.get("/{username}", response_model=ProfileResponse)
def get_profile(username: str, db: Session = Depends(get_db)):
    profile = db.query(models.GitHubProfile).filter(
        models.GitHubProfile.username == username
    ).first()

    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile
