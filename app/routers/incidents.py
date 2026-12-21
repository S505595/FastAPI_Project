
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    BackgroundTasks
)

from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.incident import (
    IncidentCreate,
    IncidentUpdate,
    IncidentResponse
)

from app.services import incident_service


router = APIRouter(
    prefix="/incidents",
    tags=["Incident Management"]
)


def send_notification(incident_title: str):

    print(f"Notification: New incident - {incident_title}")


@router.post(
    "/",
    response_model=IncidentResponse,
    status_code=201
)
def create_incident(
    data: IncidentCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):

    incident = incident_service.create_incident(db, data)

    background_tasks.add_task(
        send_notification,
        incident.title
    )

    return incident


@router.get("/", response_model=list[IncidentResponse])
def get_all_incidents(db: Session = Depends(get_db)):

    return incident_service.get_all_incidents(db)


@router.get("/{incident_id}", response_model=IncidentResponse)
def get_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):

    incident = incident_service.get_incident(db, incident_id)

    if not incident:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.patch("/{incident_id}", response_model=IncidentResponse)
def update_incident(
    incident_id: int,
    data: IncidentUpdate,
    db: Session = Depends(get_db)
):

    incident = incident_service.update_incident(
        db,
        incident_id,
        data
    )

    if not incident:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return incident


@router.delete("/{incident_id}")
def delete_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):

    incident = incident_service.delete_incident(
        db,
        incident_id
    )

    if not incident:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    return {"message": "Incident deleted successfully"}
