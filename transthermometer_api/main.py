from fastapi import APIRouter, FastAPI
from routes.NMEA_sentence_route import nmea_sentence_route

app = FastAPI()

app.include_router(nmea_sentence_route)

@app.get("/")
def read_root():
    return {"message": "Welcome, boss!"}