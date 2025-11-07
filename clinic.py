from sqlalchemy import create_engine, Integer, String, ForeignKey, DateTime, Table, Column, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime


# Database setup
engine = create_engine('sqlite:///clinic.db', echo=True)
Base = declarative_base()

# Association Table – Simple many-to-many (Pets ↔ Veterinarians)
pet_veterinarian = Table(
    "pet_veterinarian",
    Base.metadata,
    Column("pet_id", Integer, ForeignKey("pets.id")),
    Column("veterinarian_id", Integer, ForeignKey("veterinarians.id"))
)

# Owner Model 
class Owners(Base):
    __tablename__ = "owners"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    phone: Mapped[str] = mapped_column(String(40), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True)

     # One owner can have many pets
    pets: Mapped[list["Pets"]] = relationship("Pets", back_populates="owner")


# Pet Model 
class Pets(Base):
    __tablename__ = "pets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    species: Mapped[str] = mapped_column(String(80), nullable=False)
    breed: Mapped[str] = mapped_column(String(120))
    age: Mapped[int] = mapped_column(Integer)

    owner_id: Mapped[int] = mapped_column(Integer, ForeignKey("owners.id"))

    # Relationships
    owner: Mapped["Owners"] = relationship("Owners", back_populates="pets")

    # Many-to-many with Veterinarians (simple association table)
    veterinarians: Mapped[list["Veterinarians"]] = relationship(
        "Veterinarians",
        secondary=pet_veterinarian,
        back_populates="pets"
    )

    # One-to-many with Appointment (association model)
    appointments: Mapped[list["Appointments"]] = relationship(
        "Appointments", back_populates="pet"
    )

 
# Veterinarian Model
class Veterinarians(Base):
    __tablename__ = "veterinarians"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    specialization: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(200), unique=True)  

     # Many-to-many with Pets
    pets: Mapped[list["Pets"]] = relationship(
        "Pets",
        secondary=pet_veterinarian,
        back_populates="veterinarians"
    )

    # One-to-many with Appointment
    appointments: Mapped[list["Appointments"]] = relationship(
        "Appointments", back_populates="veterinarian"
    )
 

# Appointment Model (Association Model – Pet ↔ Vet + extra fields)
class Appointments(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True)
    pet_id: Mapped[int] = mapped_column(Integer, ForeignKey("pets.id"))
    veterinarian_id: Mapped[int] = mapped_column(Integer, ForeignKey("veterinarians.id"))
    appointment_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    notes: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(30), default="Scheduled")

     # Relationships
    pet: Mapped["Pets"] = relationship("Pets", back_populates="appointments")
    veterinarian: Mapped["Veterinarians"] = relationship("Veterinarians", back_populates="appointments")




#Create Session
Session = sessionmaker(bind=engine)
session = Session() 

 #Add to the bottom of page
Base.metadata.create_all(bind=engine)
