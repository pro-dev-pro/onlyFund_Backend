from abc import ABC, abstractmethod

from model.Notifications.notifications import Notifications

class INotificationsRepository(ABC):

    @abstractmethod
    def createNotification(self, notification: Notifications):
        pass

    @abstractmethod
    def updateNotification(self, notification: Notifications):
        pass

    @abstractmethod
    def deleteNotifications(self, id: str):
        pass

    @abstractmethod
    def getNotificationbyId(self, id: str):
        pass

    @abstractmethod
    def getNotifications(self):
        pass
