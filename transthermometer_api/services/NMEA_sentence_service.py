from services.sqlite_service import sqlite_service
from models.nmea_sentence import NMEASentence, NewNMEASentence
from typing import List, Optional
from uuid import uuid4
from datetime import datetime

class NMEASentenceService():

    def getNMEASentences(self) -> List[NMEASentence]:
        with sqlite_service.get_db() as db:
            query = "SELECT * FROM nmea_sentence"
            cursor = db.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()
            return [NMEASentence(**dict(row)) for row in rows]

    def getNMEASentenceById(self, id: str) -> NMEASentence:
        with sqlite_service.get_db() as db:
            query = "SELECT * FROM nmea_sentence WHERE id = ?"
            params = (id, )
            cursor = db.cursor()
            cursor.execute(query, params)
            row = cursor.fetchone()
            if not row:
                raise ValueError(f"No sentence found with id {id}")
            return NMEASentence(**dict(row))

    def getNMEASentencesByCreatedAt(
        self, 
        start_date: str, 
        end_date: Optional[str] = None,
        start_time: str = "00:00:00",
        end_time: str = "23:59:59"
    ) -> List[NMEASentence]:
        """
        Get NMEA sentences by date range.
        
        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format (optional, defaults to start_date)
            start_time: Start time in HH:MM:SS format (default: 00:00:00)
            end_time: End time in HH:MM:SS format (default: 23:59:59)
        """
        with sqlite_service.get_db() as db:
            if end_date is None:
                end_date = start_date
            
            start_timestamp = f"{start_date} {start_time}"
            end_timestamp = f"{end_date} {end_time}"
            
            query = """
                SELECT * FROM nmea_sentence 
                WHERE created_at >= ? AND created_at <= ?
                ORDER BY created_at ASC
            """
            params = (start_timestamp, end_timestamp)
            
            cursor = db.cursor()
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return [NMEASentence(**dict(row)) for row in rows]

    def createNMEASentence(self, sentence: NewNMEASentence) -> None:
        with sqlite_service.get_db() as db:
            query = """
                INSERT INTO nmea_sentence (id, sentence)
                VALUES (?, ?)
            """
            params = (f"{uuid4()}", sentence.sentence)
            cursor = db.cursor()
            cursor.execute(query, params)
            db.commit()

    def createNMEASentences(self, sentences: List[NewNMEASentence]) -> int:
        with sqlite_service.get_db() as db:
            query = """
                INSERT INTO nmea_sentence (id, sentence)
                VALUES (?, ?)
            """
            params_list = [
                (
                    f"{uuid4()}",
                    sentence.sentence
                )
                for sentence in sentences
            ]
            cursor = db.cursor()
            cursor.executemany(query, params_list)
            db.commit()
            return cursor.rowcount

    def deleteNMEASentence(self, id: str) -> None:
        with sqlite_service.get_db() as db:
            query = "DELETE FROM nmea_sentence WHERE id = ?"
            params = (id, )
            cursor = db.cursor()
            cursor.execute(query, params)
            db.commit()
            if cursor.rowcount == 0:
                raise ValueError(f"No sentence found with id {id}")

NMEA_sentence_service = NMEASentenceService()