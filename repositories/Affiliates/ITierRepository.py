from abc import ABC, abstractmethod
from model.Affiliates.Tier import Tier



class ITierRepository(ABC):

    @abstractmethod
    def createTier(self, tier: Tier):
        pass

    @abstractmethod
    def updateTier(self, tier: Tier):
        pass

    @abstractmethod
    def deleteTiers(self, id: str):
        pass

    @abstractmethod
    def getTierbyId(self, id: str):
        pass

    @abstractmethod
    def getTierbyUsername(self, username: str):
        pass

    @abstractmethod
    def getTiers(self):
        pass

    @abstractmethod
    def updateUserConfirminS(self, rank:str, userId:str):
        pass
    
    @abstractmethod
    def getUserTierConfig(self, userId: str):
        pass
    
    @abstractmethod
    def deleteTiersAll(self, group: str, name: str):
        pass
