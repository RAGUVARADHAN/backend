import random
from fastapi import APIRouter, Depends, HTTPException
from fastapi.encoders import jsonable_encoder
from sqlalchemy import func
from sqlalchemy.orm import Session
from database.db import get_db
from pydantic import BaseModel
from models import model as db 

router=APIRouter(
  prefix='/student',
  tags=['student']
)

@router.get('/get')
def getStudent(session:Session=Depends(get_db)):
  try:
    students=session.query(db.Student).all()
    return{"data":students}
  except HTTPException:
    session.rollback()
    raise
  finally:
    session.close()



class StudentRequest(BaseModel):
  Name:str
  Email:str

@router.post('/add')
def addStudent(payload:StudentRequest,session:Session=Depends(get_db)):
  try:
    student_exist=session.query(db.Student).filter(func.lower(db.Student.Email)==func.lower(payload.Email)).first()

    if student_exist:
      raise HTTPException(status_code=400, detail="Email already exists")
    
    newStudent=db.Student(
      Id=random.randint(10000,99999),
      Name=payload.Name.upper(),
      Email=payload.Email
    )

    session.add(newStudent)
    session.commit()
    result=jsonable_encoder(newStudent)
    return{"data":result}
  
  except HTTPException:
    session.rollback()
    raise
  finally:
    session.close()