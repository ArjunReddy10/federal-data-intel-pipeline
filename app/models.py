from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Agency(Base):
    __tablename__ = "agencies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    region = Column(String, index=True)

    events = relationship("Event", back_populates="agency")


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    agency_id = Column(Integer, ForeignKey("agencies.id"))
    date = Column(Date, index=True)
    category = Column(String, index=True)
    severity = Column(Float)
    metric_value = Column(Float)

    agency = relationship("Agency", back_populates="events")