from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from drivers import DriverModel

class FleetModel(Base):
    __tablename__ = 'fleet_table'
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    drivers = relationship(
        'DriverModel',
        back_populates='fleet',
        uselist=False
    )