from fastapi import APIRouter, Request, HTTPException, Query
from models.nmea_sentence import NMEASentence, NewNMEASentence
from services.NMEA_sentence_service import NMEA_sentence_service
from typing import List, Optional
from datetime import datetime

nmea_sentence_route = APIRouter(prefix="/nmea")


@nmea_sentence_route.get("/sentences", response_model=List[NMEASentence])
async def get_nmea_sentences():
    """Get all NMEA sentences"""
    return NMEA_sentence_service.getNMEASentences()


@nmea_sentence_route.get("/sentences/{id}", response_model=NMEASentence)
async def get_nmea_sentence_by_id(id: str):
    """Get a specific NMEA sentence by ID"""
    try:
        return NMEA_sentence_service.getNMEASentenceById(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Sentence not found: {str(e)}")


@nmea_sentence_route.get("/sentences/range/by-date", response_model=List[NMEASentence])
async def get_nmea_sentences_by_date(
    start_date: str = Query(..., description="Start date in YYYY-MM-DD format", example="2026-01-24"),
    end_date: Optional[str] = Query(None, description="End date in YYYY-MM-DD format (optional, defaults to start_date)", example="2026-01-25"),
    start_time: str = Query("00:00:00", description="Start time in HH:MM:SS format", example="00:00:00"),
    end_time: str = Query("23:59:59", description="End time in HH:MM:SS format", example="23:59:59")
):
    """
    Get NMEA sentences within a date range.
    
    Examples:
    - Single day: ?start_date=2026-01-24
    - Date range: ?start_date=2026-01-24&end_date=2026-01-25
    - Specific time range: ?start_date=2026-01-24&start_time=08:00:00&end_time=17:00:00
    """
    try:
        # Validate date format
        datetime.strptime(start_date, "%Y-%m-%d")
        if end_date:
            datetime.strptime(end_date, "%Y-%m-%d")
        
        # Validate time format
        datetime.strptime(start_time, "%H:%M:%S")
        datetime.strptime(end_time, "%H:%M:%S")
        
        return NMEA_sentence_service.getNMEASentencesByCreatedAt(
            start_date=start_date,
            end_date=end_date,
            start_time=start_time,
            end_time=end_time
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid date/time format: {str(e)}")


@nmea_sentence_route.post("/sentences", status_code=201)
async def create_nmea_sentence(sentence: NewNMEASentence):
    """Create a new NMEA sentence"""
    NMEA_sentence_service.createNMEASentence(sentence)
    return {"message": "Sentence created successfully"}


@nmea_sentence_route.post("/sentences/bulk", status_code=201)
async def create_nmea_sentences(sentences: List[NewNMEASentence]):
    """Create multiple NMEA sentences"""
    count = NMEA_sentence_service.createNMEASentences(sentences)
    return {"message": f"{count} sentences created successfully", "count": count}


@nmea_sentence_route.delete("/sentences/{id}", status_code=204)
async def delete_nmea_sentence(id: str):
    """Delete a NMEA sentence by ID"""
    try:
        NMEA_sentence_service.deleteNMEASentence(id)
    except Exception as e:
        raise HTTPException(status_code=404, detail=f"Sentence not found: {str(e)}")