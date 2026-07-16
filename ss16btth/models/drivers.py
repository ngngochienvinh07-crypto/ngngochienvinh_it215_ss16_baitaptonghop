from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from fleets import FleetModel
from cars import CarModel
from booking import BookingModel

class DriverModel(Base):
    __tablename__ = 'driver_table'
    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20))
    fleet_id = (Integer, ForeignKey('fleet_table.id'))

    fleet = relationship(
        'FleetModel',
        secondary="booking_table",
        back_populates='drivers',
        uselist=False
    )

    cars = relationship(
        'CarModel',
        back_populates='drivers',
        uselist=False
    )

    bookings = relationship(
        "BookingModel", 
        back_populates="driver"
    )

    