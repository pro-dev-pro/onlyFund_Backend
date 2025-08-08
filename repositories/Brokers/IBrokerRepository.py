from abc import ABC, abstractmethod
from model.Brokers.mtBroker import MtBroker


class IBrokerRepository(ABC):

    @abstractmethod
    def createBroker(self, mtBroker: MtBroker):
        pass

    @abstractmethod
    def updateBroker(self, mtBroker: MtBroker):
        pass

    @abstractmethod
    def deleteBrokers(self, id: str):
        pass

    @abstractmethod
    def getBrokerbyId(self, id: str):
        pass

    @abstractmethod
    def getBrokerbyIdDefault(self, id: str):
        pass

    @abstractmethod
    def getBrokerDefault(self):
        pass

    @abstractmethod
    def getBrokers(self):
        pass
