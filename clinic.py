from sqlalchemy import create_engine, Integer, String, ForeignKey, DateTime, Table, Column, Text
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Mapped, mapped_column
from datetime import datetime


# Database setup
engine = create_engine('sqlite:///clinic.db', echo=True)
Base = declarative_base()


#Create Sessions
Session = sessionmaker(bind=engine)
session = Session() 

 #Add to the bottom of page
Base.metadata.create_all(bind=engine)
