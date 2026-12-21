
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from app.database import Base


class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(150), nullable=False)

    description = Column(String(500), nullable=False)

    service_name = Column(String(100), nullable=False)

    severity = Column(String(20), nullable=False)

    status = Column(
        String(30),
        default="open",
        nullable=False
    )

    assigned_to = Column(String(100), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
