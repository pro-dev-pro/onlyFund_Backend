from abc import ABC, abstractmethod
from entities.Users.signupModel import SignupModel

from entities.Users.signupResponseModel import SignupResponseModel
from entities.Users.userModel import UserModel
from model.Users.users import Users


class IUsersRepository(ABC):

    @abstractmethod
    def signupUser(self, user: SignupResponseModel, user_req: SignupModel):
        pass

    @abstractmethod
    def createUser(self, user: UserModel):
        pass

    @abstractmethod
    def updateUser(self, user: UserModel):
        pass

    @abstractmethod
    def updateUserPassword(self, user: Users):
        pass

    @abstractmethod
    def deleteUsers(self, id: str):
        pass

    @abstractmethod
    def getUserbyId(self, id: str):
        pass

    @abstractmethod
    def getUserbyIdVal(self, id: str):
        pass

    @abstractmethod
    def getUserbyUserName(self, username: str):
        pass

    @abstractmethod
    def getUserbyMail(self, mail: str):
        pass

    @abstractmethod
    def getAdminStat(self):
        pass

    @abstractmethod
    def CheckUserbyUserName(self, username: str):
        pass

    @abstractmethod
    def CheckReferalbyUserName(self, username: str):
        pass

    @abstractmethod
    def CheckUserbyEmail(self, email: str):
        pass

    @abstractmethod
    def getUsers(self):
        pass

    @abstractmethod
    def getUsersWithRol(self):
        pass

    @abstractmethod
    def UpdateCouponPermision(self, username: str, flag: bool):
        pass

    @abstractmethod
    def UpdateReferralPermision(self, username: str, flag: bool):
        pass

    @abstractmethod
    def UpdateUserEnable(self, username: str, flag: bool):
        pass

    @abstractmethod
    def getSupportUsers(self):
        pass

    @abstractmethod
    def approveKycUsers(self, id: str):
        pass

    @abstractmethod
    def rejectKycUsers(self, id: str):
        pass

    @abstractmethod
    def resetEarned(self, id: str):
        pass

    @abstractmethod
    def resetComission(self, id: str):
        pass

    @abstractmethod
    def getValidateComission(self, id: str):
        pass

    @abstractmethod
    def getValidateUserType(self, id: str):
        pass

    @abstractmethod
    def getPayDays(self, id: str):
        pass
