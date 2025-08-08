from abc import ABC, abstractmethod
from model.CerticatesTemplates.challengeCerficate import ChallengeCerficate


class IChallengeCerficateRepository(ABC):

    @abstractmethod
    def createChallengeCerficate(self, challengeCerficate: ChallengeCerficate):
        pass

    @abstractmethod
    def updateChallengeCerficate(self, challengeCerficate: ChallengeCerficate):
        pass

    @abstractmethod
    def deleteChallengeCerficates(self, id: str):
        pass

    @abstractmethod
    def getChallengeCerficatebyId(self, id: str):
        pass

    @abstractmethod
    def getChallengeCerficatebyName(self, name: str):
        pass

    @abstractmethod
    def getChallengeCerficates(self):
        pass
