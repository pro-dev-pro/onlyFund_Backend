from abc import ABC, abstractmethod
from model.Affiliates.affiliates import Affiliates



class IAffiliateRepository(ABC):

    @abstractmethod
    def createAffiliate(self, affiliate: Affiliates):
        pass

    @abstractmethod
    def updateAffiliate(self, affiliate: Affiliates):
        pass

    @abstractmethod
    def disableAffiliate(self, id: str):
        pass

    @abstractmethod
    def deleteAffiliates(self, id: str):
        pass

    @abstractmethod
    def getAffiliatebyId(self, id: str):
        pass

    @abstractmethod
    def getAffiliatebyUsername(self, username: str):
        pass

    @abstractmethod
    def getAffiliates(self):
        pass

    @abstractmethod
    def getAffiliatesStat(self):
        pass


    @abstractmethod
    def getUserAffiliateStat(self, username: str):
        pass


    @abstractmethod
    def getMyAffiliateStat(self, username: str):
        pass
