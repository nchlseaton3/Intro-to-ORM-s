from sqlalchemy import create_engine, Integer, String, ForeignKey, DateTime, Table, Column, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime


# Database setup
engine = create_engine('sqlite:///clinic.db')
Base = declarative_base()

# Association Table – Simple many-to-many (Pets ↔ Veterinarians)
pet_veterinarian = Table(
    "pet_veterinarian",
    Base.metadata,
    Column("pet_id", Integer, ForeignKey("pets.id")),
    Column("veterinarian_id", Integer, ForeignKey("veterinarians.id"))
)

# Owner Model (One-to-Many → Pets)
class Owners(Base):
    __tablename__ = "owners"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    phone: Mapped[str] = mapped_column(String(40), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True)

     # One owner can have many pets
    pets: Mapped[list["Pets"]] = relationship("Pets", back_populates="owner")


# Pet Model (Belongs to one Owner, has many Vets and Appointments)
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

 
# Veterinarian Model (Many-to-many with Pets + One-to-many Appointments)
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


#  #Add to the bottom of page
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


# #Create Session
Session = sessionmaker(bind=engine)
session = Session() 






# Database Population

# Add sample data to demonstrate all relationship types:
# - 3 Owners
# - 6 Pets (dogs, cats, birds)
# - 2 Veterinarians
# - Appointments connecting them
# - Demonstrate both many-to-one and many-to-many relationships

# --- Owners ---
owner1 = Owners(name="Nicholas Eaton", phone="336-555-0101", email="nicholas@example.com")
owner2 = Owners(name="Maya Brown", phone="704-555-0199", email="maya.brown@example.com")
owner3 = Owners(name="Sam Lee", phone="828-555-0166", email="sam.lee@example.com")

# --- Pets ---
pet1 = Pets(name="Rex", species="Dog", breed="German Shepherd", age=5, owner=owner1)
pet2 = Pets(name="Mochi", species="Cat", breed="Siamese", age=3, owner=owner1)
pet3 = Pets(name="Buddy", species="Dog", breed="Golden Retriever", age=2, owner=owner2)
pet4 = Pets(name="Coco", species="Bird", breed="Cockatiel", age=1, owner=owner2)
pet5 = Pets(name="Luna", species="Cat", breed="Maine Coon", age=4, owner=owner3)
pet6 = Pets(name="Rocky", species="Dog", breed="Bulldog", age=6, owner=owner3)

# --- Veterinarians ---
vet1 = Veterinarians(name="Dr. Patel", specialization="General Medicine", email="patel@clinic.com")
vet2 = Veterinarians(name="Dr. Hernandez", specialization="Surgery", email="hernandez@clinic.com")

# --- Many-to-Many Relationships (Pets ↔ Veterinarians) ---
# Each pet can have multiple vets, and each vet can treat multiple pets
pet1.veterinarians.extend([vet1, vet2])  # Rex sees both vets
pet2.veterinarians.append(vet1)          # Mochi sees Dr. Patel
pet3.veterinarians.append(vet2)          # Buddy sees Dr. Hernandez
pet4.veterinarians.append(vet1)          # Coco sees Dr. Patel
pet5.veterinarians.extend([vet1, vet2])  # Luna sees both vets
pet6.veterinarians.append(vet2)          # Rocky sees Dr. Hernandez

# --- Appointments (Association Model) ---
appt1 = Appointments(pet=pet1, veterinarian=vet1, notes="Annual checkup", status="Completed")
appt2 = Appointments(pet=pet2, veterinarian=vet1, notes="Vaccination", status="Scheduled")
appt3 = Appointments(pet=pet3, veterinarian=vet2, notes="Minor surgery follow-up", status="Completed")
appt4 = Appointments(pet=pet4, veterinarian=vet1, notes="Wing trim and grooming", status="Scheduled")
appt5 = Appointments(pet=pet5, veterinarian=vet2, notes="Dental cleaning", status="Scheduled")
appt6 = Appointments(pet=pet6, veterinarian=vet2, notes="Checkup for arthritis", status="Completed")

# --- Add All Records ---
session.add_all([
    owner1, owner2, owner3,
    pet1, pet2, pet3, pet4, pet5, pet6,
    vet1, vet2,
    appt1, appt2, appt3, appt4, appt5, appt6
])
session.commit()



