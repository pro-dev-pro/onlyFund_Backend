from abc import ABC, abstractmethod
from model.Coupon.giveaway import Giveaway


class IGiveawayRepository(ABC):

    @abstractmethod
    def createGiveaway(self, giveaway: Giveaway):
        pass

    @abstractmethod
    def updateGiveaway(self, giveaway: Giveaway):
        pass

    @abstractmethod
    def deleteGiveaways(self, id: str):
        pass

    @abstractmethod
    def getGiveawaybyId(self, id: str):
        pass

    @abstractmethod
    def getGiveawaybyCode(self, code: str):
        pass
    
    @abstractmethod
    def getGiveaways(self):
        pass

    @abstractmethod
    def getMyGiveaway(self, username: str):
        pass

    @abstractmethod
    def registerCoupon(self, code: str, userId: str, orderId: str):
        pass

    @abstractmethod
    def existGiveaway(self, code: str):
        pass

    @abstractmethod
    def isUsedGiveaway(self, code: str):
        pass