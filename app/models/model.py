from sqlalchemy import Column, Integer, String
from app.database.db import Base 

class Student(Base):
  __tablename__="Student"

  Id=Column(Integer, primary_key=True, index=True)
  Name=Column(String, nullable=False)
  Email=Column(String, unique=True, nullable=False)
  Age = Column(Integer, nullable=False)
