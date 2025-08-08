from abc import ABC, abstractmethod

from model.Tickets.tickets import Tickets

class ITicketsRepository(ABC):

    @abstractmethod
    def createTicket(self, ticket: Tickets):
        pass

    @abstractmethod
    def updateTicket(self, ticket: Tickets):
        pass

    @abstractmethod
    def assignTicket(self, ticketId: str, userId: str):
        pass

    @abstractmethod
    def reassignTicket(self, ticketId: str, newUserId: str):
        pass

    @abstractmethod
    def deleteTickets(self, id: str):
        pass

    @abstractmethod
    def getTicketbyId(self, id: str):
        pass

    @abstractmethod
    def getTickets(self):
        pass

    @abstractmethod
    def getTicketStat(self, username: str):
        pass

    @abstractmethod
    def getOpenTickets(self):
        pass

    @abstractmethod
    def getTicketDetails(self,id:str):
        pass