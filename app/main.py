from fastapi import FastAPI
import uvicorn
from routers import student

app=FastAPI()

@app.get('/')
def root():
  return "Welcome to FastAPI"

if __name__ == "__main__":
    uvicorn.run(
        "main:app",      
        host="0.0.0.0",      # Accessible from any IP
        port=8000,           # Port number
        reload=True          # Auto-reload
    )

#Include routers
app.include_router(student.router)