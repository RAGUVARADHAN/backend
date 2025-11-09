import random
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from pydantic import BaseModel
from models import model as db 

router=APIRouter(
  prefix='/student',
  tags=['student']
)

@router.get('/get')
def getStudent():
  return{}

class StudentRequest(BaseModel):
  Name:str
  Email:str


@router.post('/add')
def addStudent(payload:StudentRequest,session:Session=Depends(get_db)):
  try:
    student_exist=session.query(db.Student).filter(db.Student.Email==payload.Email).first()

    if student_exist:
      raise HTTPException(status_code=400, detail='Email already exist')
    
    newStudent=db.Student(
      Id=random.randint(10000,99999),
      Name=payload.Name,
      Email=payload.Email
    )

    session.add(newStudent)
    session.commit()
    return{"status_code":200, "message":"success"}
    
  except Exception as ex:
    session.rollback()
    raise HTTPException(status_code=500, detail=str(ex))
  finally:
    session.close()