from typing import Annotated

from app.db.database import get_db
from app.models.incident import Incident
from app.schemas.incident import IncidentCreate, IncidentUpdate
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

app = FastAPI(
    title="NEXORA AI",
    description="Autonomous IT Operations & Intelligent Incident Resolution Platform",
    version="0.1.0",
)


@app.get("/")
def home():
    return {"message": "Welcome to NEXORA AI", "status": "running"}


@app.get("/health")
def health_check():
    return {"service": "NEXORA AI", "status": "healthy", "version": "0.1.0"}


@app.get("/incidents")
def get_incidents(db: Annotated[Session, Depends(get_db)]):
    records = db.scalars(select(Incident)).all()
    return [
        {
            "id": record.id,
            "title": record.title,
            "description": record.description,
            "severity": record.severity,
            "service": record.service,
            "source": record.source,
            "assigned_agent": record.assigned_agent,
            "created_at": record.created_at,
        }
        for record in records
    ]


@app.get("/incidents/{incident_id}")
def get_incident(
    incident_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    record = db.scalars(select(Incident).where(Incident.id == incident_id)).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail=f"Incident with ID {incident_id} not found",
        )

    return {
        "id": record.id,
        "title": record.title,
        "description": record.description,
        "severity": record.severity,
        "service": record.service,
        "source": record.source,
        "assigned_agent": record.assigned_agent,
        "created_at": record.created_at,
    }


@app.put("/incidents/{incident_id}")
def update_incident(
    incident_id: int,
    incident_update: IncidentUpdate,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        record = db.get(Incident, incident_id)
        if record is None:
            raise HTTPException(
                status_code=404,
                detail=f"Incident with ID {incident_id} not found",
            )

        update_data = incident_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(record, field, value)

        db.commit()
        db.refresh(record)
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to update incident",
        ) from exc

    return {
        "id": record.id,
        "title": record.title,
        "description": record.description,
        "severity": record.severity,
        "service": record.service,
        "source": record.source,
        "assigned_agent": record.assigned_agent,
        "created_at": record.created_at,
    }


@app.delete("/incidents/{incident_id}")
def delete_incident(
    incident_id: int,
    db: Annotated[Session, Depends(get_db)],
):
    try:
        record = db.get(Incident, incident_id)
        if record is None:
            raise HTTPException(
                status_code=404,
                detail=f"Incident with ID {incident_id} not found",
            )

        db.delete(record)
        db.commit()
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to delete incident",
        ) from exc

    return {"message": f"Incident with ID {incident_id} deleted successfully"}


@app.post("/incidents", status_code=201)
def create_incident(
    incident: IncidentCreate,
    db: Annotated[Session, Depends(get_db)],
):
    db_incident = Incident(**incident.model_dump())

    try:
        db.add(db_incident)
        db.commit()
        db.refresh(db_incident)
    except SQLAlchemyError as exc:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Failed to create incident",
        ) from exc

    return {
        "message": "Incident created successfully",
        "incident": {
            "id": db_incident.id,
            "title": incident.title,
            "description": incident.description,
            "severity": incident.severity,
            "service": incident.service,
            "source": incident.source,
            "assigned_agent": db_incident.assigned_agent,
            "created_at": db_incident.created_at,
        },
    }
