from abc import ABC, abstractmethod
from model.Memberships.phases import Phases


class IPhasesRepository(ABC):

    @abstractmethod
    def createPhase(self, phases: Phases):
        pass

    @abstractmethod
    def updatePhase(self, phases: Phases):
        pass

    @abstractmethod
    def deletePhases(self, id: str):
        pass

    @abstractmethod
    def deletePhasesbyMembershipId(self, id: str):
        pass

    @abstractmethod
    def getPhasebyId(self, id: str):
        pass

    @abstractmethod
    def getPhasebyMembership(self, id: str):
        pass

    @abstractmethod
    def getPhasebyMembershipId(self, id: str):
        pass

    @abstractmethod
    def getFirstPhasebyMembershipId(self, id: str):
        pass

    @abstractmethod
    def getPhases(self):
        pass
    
    @abstractmethod
    def getLastCreatedPhase(self):
        pass
