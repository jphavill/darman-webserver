from database import get_db
from fastapi import APIRouter, Depends
from services.sprints import list_locations
from sqlalchemy.orm import Session

router = APIRouter(prefix="/v1/locations", tags=["locations"])


@router.get("", response_model=list[str])
def list_locations_route(db: Session = Depends(get_db)) -> list[str]:
    return list_locations(db=db)
