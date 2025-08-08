
import json
from model.Notifications.notifications import Notifications
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Notifications.INotificationsRepository import INotificationsRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def to_list_json(obj):
    return {"id": obj.id, "title": obj.title, "details": obj.details, "userId": obj.userId, "notificationStatusId": obj.notificationStatusId, "notificationTypeId": obj.notificationTypeId, "isActive": obj.isActive, "createdAt": obj.createdAt.strftime("%Y-%m-%d"), "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"), "createdBy": obj.createdBy, "updatedBy": obj.updatedBy}

class NotificationsRepository(INotificationsRepository):

    def __init__(self):
        self.cn = ConnectionDB()
    
    def createNotification(self, notification: Notifications):
        session = self.cn.getSession()
        try:
            session.add(notification)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating notification: {e}")
        finally:
            self.cn.closeSession(session)
    
    def updateNotification(self, notification: Notifications):
        session = self.cn.getSession()
        try:
            old_notification = session.query(Notifications).filter_by(id=notification.id).first()
            old_notification.title = notification.title
            old_notification.details = notification.details
            old_notification.userId = notification.userId
            old_notification.notificationStatusId = notification.notificationStatusId
            old_notification.notificationTypeId = notification.notificationTypeId
            old_notification.updatedBy = notification.updatedBy
            old_notification.updatedAt = func.now()
            old_notification.isActive = notification.isActive
            session.commit()
            return old_notification
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def deleteNotifications(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Notifications).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting notification: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getNotificationbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Notifications).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
    
    def getNotifications(self):
        session = self.cn.getSession()
        try:
            list = session.query(Notifications).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
