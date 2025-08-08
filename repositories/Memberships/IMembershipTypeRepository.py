from abc import ABC, abstractmethod
from model.Memberships.membershipType import MembershipType


class IMembershipTypeRepository(ABC):

    @abstractmethod
    def createMembershipType(self, membershipType: MembershipType):
        pass

    @abstractmethod
    def updateMembershipType(self, membershipType: MembershipType):
        pass

    @abstractmethod
    def deleteMembershipTypes(self, id: str):
        pass

    @abstractmethod
    def getMembershipTypebyId(self, id: str):
        pass

    @abstractmethod
    def getMembershipTypebyType(self, type: str):
        pass

    @abstractmethod
    def getMembershipTypewithRates(self):
        pass

    @abstractmethod
    def getMembershipTypes(self):
        pass
