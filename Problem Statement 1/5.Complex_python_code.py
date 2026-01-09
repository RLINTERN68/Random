import requests
import sqlite3
from typing import List,Dict
API_URL="http://127.0.0.1:8000/analytics"
DATABASE_NAME="analytics.db"
class DataIngestionPipeline:
    def __init__(self, api_url: str, db_name:str):
        self.api_url=api_url
        self.db_name=db_name

    def fetch_data(self) -> List[Dict]:
        response=requests.get(self.api_url,timeout=10)
        response.raise_for_status()
        return response.json()

    def validate_data(self,records:List[Dict]) -> List[Dict]:
        validated=[]
        for r in records:
            if "id" in r and "value" in r:
                validated.append(r)
        return validated

    def store_data(self,records:List[Dict]):
        conn=sqlite3.connect(self.db_name)
        cursor=conn.cursor()
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS analytics(
        id INTEGER PRIMARY KEY,
        value REAL
        )
        ''')
        cursor.executemany(
            "INSERT OR REPLACE INTO metrices (id,value) VALUES(?,?)",
            [(r["id"],r["value"]) for r in records]          
        )
        conn.commit()
        conn.commit()

    def run(self):
        raw_data=self.fetch_data()
        clean_data=self.validate_data(raw_data)
        self.store_data(clean_data)

if __name__=="__main__":
    pipeline=DataIngestionPipeline(API_URL,DATABASE_NAME)
    pipeline.run()
