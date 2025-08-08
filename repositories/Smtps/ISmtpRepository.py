from abc import ABC, abstractmethod
from model.Smtps.smtpConfig import SmtpConfig


class ISmtpRepository(ABC):

    @abstractmethod
    def createSmtp(self, mtSmtp: SmtpConfig):
        pass

    @abstractmethod
    def updateSmtp(self, mtSmtp: SmtpConfig):
        pass

    @abstractmethod
    def deleteSmtps(self, id: str):
        pass

    @abstractmethod
    def getSmtpbyId(self, id: str):
        pass

    @abstractmethod
    def getSmtpbyDefault(self):
        pass

    @abstractmethod
    def getSmtps(self):
        pass
