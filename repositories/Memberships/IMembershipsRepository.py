from abc import ABC, abstractmethod
import datetime
from model.Memberships.memberships import Memberships


class IMembershipsRepository(ABC):

    @abstractmethod
    def createMembership(self, membership: Memberships):
        pass

    @abstractmethod
    def updateMembership(self, membership: Memberships):
        pass

    @abstractmethod
    def deleteMemberships(self, id: str):
        pass

    @abstractmethod
    def getMembershipbyId(self, id: str):
        pass

    @abstractmethod
    def getMembershipbyName(self, name: str):
        pass

    @abstractmethod
    def getMemberships(self):
        pass

    @abstractmethod
    def getMembershipsFiltered(self, fromdate: datetime, todate: datetime):
        pass
    
    @abstractmethod
    def getMembershipbyType(self, id: str):
        pass