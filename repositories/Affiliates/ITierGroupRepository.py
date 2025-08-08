from abc import ABC, abstractmethod
from model.Affiliates.TierGroups import TierGroups


class ITierGroupRepository(ABC):

    @abstractmethod
    def createTierGroup(self, tiergroups: TierGroups):
        pass

    @abstractmethod
    def updateTierGroup(self, tiergroups: TierGroups):
        pass

    @abstractmethod
    def disableTierGroup(self, id: str):
        pass

    @abstractmethod
    def deleteTierGroup(self, id: str):
        pass

    @abstractmethod
    def getTierGroupbyId(self, id: str):
        pass

    @abstractmethod
    def getTierGroupbyUserAttach(self, userId: str):
        pass

    @abstractmethod
    def getTierGroupbyUsername(self, name: str):
        pass

    @abstractmethod
    def getTierGroups(self):
        pass
