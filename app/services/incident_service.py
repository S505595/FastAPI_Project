
from sqlalchemy.orm import Session

from app.models.incident import Incident
from app.schemas.incident import IncidentCreate, IncidentUpdate


def create_incident(db: Session, data: IncidentCreate):

    incident = Incident(**data.model_dump())

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return incident


def get_all_incidents(db: Session):

    return db.query(Incident).all()


def get_incident(db: Session, incident_id: int):

    return db.query(Incident).filter(
        Incident.id == incident_id
    ).first()


def update_incident(
    db: Session,
    incident_id: int,
    data: IncidentUpdate
):

    incident = get_incident(db, incident_id)

    if not incident:
        return None

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(incident, key, value)

    db.commit()
    db.refresh(incident)

    return incident


def delete_incident(db: Session, incident_id: int):

    incident = get_incident(db, incident_id)

    if not incident:
        return None

    db.delete(incident)
    db.commit()

    return incident
