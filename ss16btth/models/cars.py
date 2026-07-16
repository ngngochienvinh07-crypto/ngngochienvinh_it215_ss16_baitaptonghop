from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from drivers import DriverModel

class CarModel(Base):
    __tablename__ = 'car_table'
    id = Column(Integer, primary_key=True)
    license_plate = Column(String(20), nullable=False)
    status = Column(String(20))

    drivers = relationship(
        'DriverModel',
        secondary='booking_table',
        back_populates='cars',
        uselist=False
    )

    bookings = relationship(
        "BookingModel", 
        back_populates="car",
        uselist=False
    )