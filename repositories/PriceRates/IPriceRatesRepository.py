from abc import ABC, abstractmethod
import datetime

from model.PriceRates.priceRates import PriceRates


class IPriceRatesRepository(ABC):

    @abstractmethod
    def createPriceRate(self, priceRate: PriceRates):
        pass

    @abstractmethod
    def updatePriceRate(self, priceRate: PriceRates):
        pass

    @abstractmethod
    def deletePriceRates(self, id: str):
        pass

    @abstractmethod
    def getPriceRatebyId(self, id: str):
        pass

    @abstractmethod
    def getPriceRatebyType(self, id: str):
        pass

    @abstractmethod
    def getPriceRates(self):
        pass

    @abstractmethod
    def getPriceRatesWithMemName(self):
        pass

    @abstractmethod
    def getPriceRatesWithMemNameFilter(self,fromdate: datetime, todate: datetime):
        pass

    @abstractmethod
    def getallPriceRatebyType(self, id: str):
        pass
