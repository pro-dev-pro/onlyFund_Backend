from abc import ABC, abstractmethod

from model.Permissions.permissions import Permissions


class IPermissionsRepository(ABC):

    @abstractmethod
    def createPermission(self, permission: Permissions):
        pass

    @abstractmethod
    def updatePermission(self, permission: Permissions):
        pass

    @abstractmethod
    def deletePermissions(self, id: str):
        pass


    @abstractmethod
    def getPermissionsbyId(self, id: str):
        pass

    @abstractmethod
    def getPermissionss(self):
        pass