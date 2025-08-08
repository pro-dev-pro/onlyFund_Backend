from abc import ABC, abstractmethod
from model.Affiliates.MultiLevel import MultiLevel
from model.Affiliates.UniLevel import UniLevel


class IMultiLevelRepository(ABC):

    @abstractmethod
    def createMultiLevel(self, multiLevel: MultiLevel):
        pass

    @abstractmethod
    def updateMultiLevel(self, multiLevel: MultiLevel):
        pass

    @abstractmethod
    def deleteMultiLevels(self, id: str):
        pass

    @abstractmethod
    def deleteMultiLevelsAll(self, group: str, name: str):
        pass

    @abstractmethod
    def getMultiLevelbyId(self, id: str):
        pass

    @abstractmethod
    def getMultiLevelbyUsername(self, username: str):
        pass

    @abstractmethod
    def getMultiLevelbyGroupName(self, group: str, name: str):
        pass

    @abstractmethod
    def getMultiLevels(self):
        pass

    @abstractmethod
    def createUniLevel(self, unilevel: UniLevel):
        pass

    @abstractmethod
    def updateUniLevel(self, unilevel: UniLevel):
        pass

    @abstractmethod
    def deleteUniLevels(self, id: str):
        pass

    @abstractmethod
    def getUniLevelbyId(self, id: str):
        pass

    @abstractmethod
    def getUniLevelbyUsername(self, username: str):
        pass

    @abstractmethod
    def getUniLevels(self):
        pass

    @abstractmethod
    def updateUserConfirminS(self, rank: str, userId: str):
        pass

    @abstractmethod
    def updateUserUniConfirminS(self, name: str, group: str, userId: str):
        pass

    @abstractmethod
    def getUserMultiConfig(userId: str):
        pass

    @abstractmethod
    def getMultiLevelbyName(self, group: str, name: str):
        pass

    @abstractmethod
    def getUniLevelbyName(self, group: str, name: str):
        pass
    
    @abstractmethod
    def getUserMultiConfig(userId:str):
        pass
