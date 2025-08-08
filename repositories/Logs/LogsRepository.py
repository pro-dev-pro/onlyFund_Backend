import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys
from model.Logs.logHandler import LogHandler
from repositories.Logs.ILogsRepository import ILogsRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def log_list_json(obj):
    return {"id": obj.id, "code": obj.message, "message": obj.message, "exception": obj.exception, "createdBy": obj.createdBy, "updatedBy": obj.updatedBy, "createdAt": obj.createdAt.strftime("%Y-%m-%d"), "updatedAt": obj.updatedAt.strftime("%Y-%m-%d")}

class LogsRepository(ILogsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createLogHandler(self, logHandler: LogHandler):
        session = self.cn.getSession()
        try:
            session.add(logHandler)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating log: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateLogHandler(self, logHandler: LogHandler):
        session = self.cn.getSession()
        try:
            old_logHandler = session.query(
                LogHandler).filter_by(id=logHandler.id).first()
            old_logHandler.code = logHandler.code
            old_logHandler.message = logHandler.message
            old_logHandler.exception = logHandler.exception
            old_logHandler.updatedBy = logHandler.updatedBy
            old_logHandler.updatedAt = func.now()
            old_logHandler.isActive = logHandler.isActive
            session.commit()
            return old_logHandler
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteLogHandler(self, id: str):
        session = self.cn.getSession()
        try:
            logHandler = session.query(LogHandler).filter_by(id=id).first()
            session.delete(logHandler)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting log: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getLogHandlerbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(LogHandler).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getLogHandler(self):
        session = self.cn.getSession()
        try:
            list = session.query(LogHandler).all()
            json_array_string = json.dumps([log_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
            