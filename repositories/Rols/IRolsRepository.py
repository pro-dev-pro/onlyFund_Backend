from abc import ABC, abstractmethod
from model.Rols.rols import Rols


class IRolsRepository(ABC):

    @abstractmethod
    def createRol(self, rol: Rols):
        pass

    @abstractmethod
    def updateRol(self, rol: Rols):
        pass

    @abstractmethod
    def deleteRol(self, id: str):
        pass

    @abstractmethod
    def getRolbyId(self, id: str):
        pass

    @abstractmethod
    def getRolbyUserId(self, id: str):
        pass

    @abstractmethod
    def updateUserRol(self, userId: str, newRolId):
        pass

    @abstractmethod
    def createUserRol(self, userId: str, newRolId):
        pass

    @abstractmethod
    def getRolbyName(self, name: str):
        pass

    @abstractmethod
    def getRol(self):
        pass
