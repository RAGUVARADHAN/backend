from fastapi import APIRouter

router=APIRouter(
  prefix='/student',
  tags=['student']
)

@router.get('/')
def getStudent():
  return{
    "Name":"Ragu"
  }