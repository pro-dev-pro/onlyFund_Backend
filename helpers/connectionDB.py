import sqlalchemy as sa
from sqlalchemy.orm import sessionmaker
import os
import sys
from dotenv import load_dotenv
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

engine = create_engine(os.getenv("DB_URL"))
engine.pool_recycle = 7200
engine.pool_size = 35
engine.pool_preheat = True
engine.pool_timeout = 150
Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class ConnectionDB:
    def __init__(self):
        self.engine = engine
        self.Session = Session

    def getSession(self):
        return self.Session()

    def openDb(self):
        return self.engine.connect()

    def closeSession(self, session):
        if session:
            session.close()

    def exeQuery(self, query, params=None, session=None):
        if not session:
            session = self.get_session()

        try:
            with session as conn:
                result = conn.execute(query, params=params)
                return result.fetchall()
        except Exception as e:
            print(f"Error executing query: {e}")
            return None

    def closeDb(self, conn):
        if conn:
            conn.close()
