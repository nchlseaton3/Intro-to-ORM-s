from sqlalchemy import create_engine, Integer, String, ForeignKey, DateTime, Table, Column, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime


# Database setup
engine = create_engine('sqlite:///clinic.db', echo=True)
Base = declarative_base()


# Owner Model 
class Owners(Base):
    __tablename__ = "owners"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    phone: Mapped[str] = mapped_column(String(40), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True)

   
# Pet Model 
class Pets(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    species: Mapped[str] = mapped_column(String(80), nullable=False)
    breed: Mapped[str] = mapped_column(String(120))
    age: Mapped[int] = mapped_column(Integer)

 
# Veterinarian Model
class Veterinarians(Base):
    __tablename__ = "veterinarians"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    specialization: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(200), unique=True)   

# Appointment Model (Association Model – Pet ↔ Vet + extra fields)
class Appointments(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey("pets.id"))
    veterinarian_id: Mapped[int] = mapped_column(Integer, ForeignKey("veterinarians.id"))
    appointment_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    notes: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(30), default="Scheduled")






#Create Session
Session = sessionmaker(bind=engine)
session = Session() 

 #Add to the bottom of page
Base.metadata.create_all(bind=engine)
