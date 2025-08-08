from abc import ABC, abstractmethod
from model.Rols.userRols import UserRols

class IUserRolRepository(ABC):

    @abstractmethod
    def createUserRol(self, userRol: UserRols):
        pass

    @abstractmethod
    def updateUserRol(self, userRol: UserRols):
        pass

    @abstractmethod
    def deleteUserRol(self, id: str):
        pass

    @abstractmethod
    def getUserRolbyId(self, id: str):
        pass

    @abstractmethod
    def getUserRol(self):
        pass
