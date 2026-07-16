from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from cars import CarModel
from drivers import DriverModel

class BookingModel(Base):
    __tablename__ = 'booking_table'
    id = Column(Integer, primary_key=True)
    driver_id  = Column(Integer, ForeignKey('driver_table.id'))
    car_id = Column(Integer, ForeignKey('car_table.id'))

    driver = relationship(
        "DriverModel", 
        back_populates="bookings",
        uselist=False
    )

    car = relationship(
        "CarModel", 
        back_populates="bookings",
        uselist=False
    )