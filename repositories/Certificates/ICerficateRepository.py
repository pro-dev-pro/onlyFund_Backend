from abc import ABC, abstractmethod
from model.Certicates.Cerficate import Cerficate


class ICerficateRepository(ABC):

    @abstractmethod
    def createCerficate(self, cerficate: Cerficate):
        pass

    @abstractmethod
    def updateCerficate(self, cerficate: Cerficate):
        pass

    @abstractmethod
    def deleteCerficates(self, id: str):
        pass

    @abstractmethod
    def getCerficatebyId(self, id: str):
        pass

    @abstractmethod
    def getCerficatebyName(self, name: str):
        pass

    @abstractmethod
    def getCerficatebyUserName(self, username: str):
        pass

    @abstractmethod
    def getCerficates(self):
        pass
