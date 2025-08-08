from abc import ABC, abstractmethod
from model.Logs.logHandler import LogHandler

class ILogsRepository(ABC):

    @abstractmethod
    def createLogHandler(self, logHandler: LogHandler):
        pass

    @abstractmethod
    def updateLogHandler(self, logHandler: LogHandler):
        pass

    @abstractmethod
    def deleteLogHandler(self, id: str):
        pass

    @abstractmethod
    def getLogHandlerbyId(self, id: str):
        pass

    @abstractmethod
    def getLogHandler(self):
        pass
