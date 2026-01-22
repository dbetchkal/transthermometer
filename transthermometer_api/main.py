from fastapi import APIRouter, FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome, boss!"}