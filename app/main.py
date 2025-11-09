from fastapi import FastAPI
import uvicorn
from routers import student
from fastapi.middleware.cors import CORSMiddleware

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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Include routers
app.include_router(student.router)