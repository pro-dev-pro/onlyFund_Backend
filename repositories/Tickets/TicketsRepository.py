from operator import or_
from model.Tickets.ticketDetail import TicketDetail
from entities.Tickets.TicketUserSumary import TicketUserSumary
from entities.Users.userRolModel import UserRolModel
from model.Rols.userRols import UserRols
from model.Rols.rols import Rols
from model.Tickets.reAssignTickets import ReAssignTickets
from model.Users.users import Users
from model.Tickets.tickets import Tickets

import json

from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Tickets.ITicketsRepository import ITicketsRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()

# engine = create_engine(os.getenv("DB_URL"))
# engine.pool_recycle = 7200
# engine.pool_size = 35  
# engine.pool_preheat = True
# engine.pool_timeout = 300 

# Session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# session = Session(expire_on_commit=False)

def to_list_json(obj):
    return {
        "id": obj.id,
        "ticketSeq": obj.ticketSeq,
        "subject": obj.subject,
        "details": obj.details,
        "priority": obj.priority,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "ticketType": obj.ticketType,
        "ticketStatus": obj.ticketStatus,
        "isActive": obj.isActive,
        "userId": obj.userId,
    }


def to_list_open_json(obj):
    return {
        "id": obj.id,
        "userName": obj.userName,
        "createdBy": obj.createdBy,
        "subject": obj.subject,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "ticketType": obj.ticketType,
        "ticketStatus": obj.ticketStatus,
    }


class TicketsRepository(ITicketsRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createTicket(self, ticket: Tickets):
        session = self.cn.getSession()
        try:
            max_sequence = (
                session.query(func.max(Tickets.ticketSeq))
                .filter_by(userId=Tickets.userId)
                .scalar()
            )
            if max_sequence == None:
                max_sequence = 0
                
            ticket.ticketSeq = max_sequence + 1
            session.add(ticket)
            session.commit()
            result = session.query(Tickets).filter_by(userId=ticket.userId).filter_by(ticketSeq=ticket.ticketSeq).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updateTicket(self, ticket: Tickets):
        session = self.cn.getSession()
        try:
            old_ticket = session.query(Tickets).filter_by(id=ticket.id).first()
            old_ticket.details = ticket.details
            old_ticket.subject = ticket.subject
            old_ticket.ticketStatusId = ticket.ticketStatusId
            old_ticket.ticketTypeId = ticket.ticketTypeId
            old_ticket.userId = ticket.userId
            old_ticket.updatedBy = ticket.updatedBy
            old_ticket.updatedAt = func.now()
            old_ticket.isActive = ticket.isActive
            session.commit()
            return old_ticket
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def assignTicket(self, ticketId: str, userId: str):
        session = self.cn.getSession()
        try:
            old_ticket = session.query(Tickets).filter_by(id=ticketId).first()
            old_ticket.userId = userId
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error assigning ticket: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def reassignTicket(self, ticketId: str, newUserId: str):
        session = self.cn.getSession()
        try:
            reAssignTickets = ReAssignTickets()
            old_ticket = session.query(Tickets).filter_by(id=ticketId).first()
            old_ticket.userId = newUserId
            reAssignTickets.currentUserId = old_ticket.userId
            reAssignTickets.newUserId = newUserId
            reAssignTickets.ticketId = old_ticket.id

            session.commit()
            session.add(reAssignTickets)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error reassigning ticket: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deleteTickets(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Tickets).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting ticket: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTicketbyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Tickets).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTickets(self):
        session = self.cn.getSession()
        try:
            list = session.query(Tickets).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getOpenTickets(self):
        session = self.cn.getSession()
        try:
            query = (
                session.query(
                    Users.username.label("userName"),
                    Tickets.id,
                    Tickets.subject,
                    Tickets.createdBy,
                    Tickets.createdAt,
                    Tickets.ticketType,
                    Tickets.ticketStatus,
                )
                .join(Tickets, Users.id == Tickets.userId)
                .filter(Tickets.isActive == True)
                .order_by(Tickets.createdAt.desc())
            )

            # Fetch all results
            result = query.all()

            json_array_string = json.dumps([to_list_open_json(obj) for obj in result])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTicketStat(self, username: str):
        session = self.cn.getSession()
        try:
            stats = {
                "draft": session.query(Tickets).filter_by(ticketStatus=0).count(),
                "inprogress": session.query(Tickets).filter_by(ticketStatus=1).count(),
                "evaluation": session.query(Tickets).filter_by(ticketStatus=2).count(),
                "canceled": session.query(Tickets).filter_by(ticketStatus=3).count(),
                "completed": session.query(Tickets).filter_by(ticketStatus=4).count(),
            }

            asigned = session.query(Tickets).filter(Tickets.userId.isnot(None)).count()
            reassigned = session.query(ReAssignTickets).count()

            colaboratorList = []  # type: ignore
            rols = session.query(Rols).filter(Rols.rol_name.in_(["admin", "support"])).all()
            for rol in rols:
                userRols = session.query(UserRols).filter_by(rolId=rol.id).all()
                for user in userRols:
                    bookuser = session.query(Users).filter_by(id=user.userId).first()
                    rol = session.query(Rols).filter_by(id=user.rolId).first()
                    colab = UserRolModel()
                    colab.username = bookuser.username
                    colab.picture = bookuser.picture
                    colab.id = bookuser.id
                    colab.rol = rol.rol_name
                    colaboratorList.append(colab)

            ticketUserSumaryList = []  # type: ignore
            for colaborator in colaboratorList:
                ticketUserSumary = TicketUserSumary()
                ticketUserSumary.username = colaborator.username
                ticketUserSumary.picture = colaborator.picture
                ticketUserSumary.rol = colaborator.rol
                ticketUserSumary.activeTickets = (
                    session.query(Tickets)
                    .filter(Tickets.ticketStatus.in_([0, 1, 2]))
                    .filter_by(userId=colaborator.id)
                    .count()
                )
                ticketUserSumary.canceledTickets = (
                    session.query(Tickets)
                    .filter_by(userId=colaborator.id, ticketStatus=3)
                    .count()
                )

                ticketUserSumary.completedTickets = (
                    session.query(Tickets)
                    .filter_by(userId=colaborator.id, ticketStatus=4)
                    .count()
                )
                ticketUserSumary.reAssignedTickets = (
                    session.query(ReAssignTickets)
                    .filter_by(currentUserId=colaborator.id)
                    .count()
                )
                ticketUserSumaryList.append(ticketUserSumary.__json__())

            currentUser = session.query(Users).filter_by(username=username).first()

            unassignedList = []
            for unassign in session.query(Tickets).filter_by(userId=None).all():
                unassignedList.append(unassign.__json__())

            for distinct in (
                session.query(Tickets).filter(Tickets.userId.not_in([currentUser.id])).all()
            ):
                unassignedList.append(distinct.__json__())

            myCurrentTicktes = []
            for myticket in session.query(Tickets).filter_by(userId=currentUser.id).all():
                myCurrentTicktes.append(myticket.__json__())

            topColaborators = (
                session.query(
                    Tickets.userId.label("user"), func.count(Tickets.id).label("quantity")
                )
                .filter(Tickets.ticketStatus == 4)
                .group_by(Tickets.userId)
                .order_by(func.count(Tickets.id).desc())
                .limit(3)
            ).all()

            topColaboratorList = []
            for colab in topColaborators:
                usr = session.query(Users).filter_by(id=colab[0]).first()
                topColaboratorList.append({"username": usr.username, "quantity": colab[1]})
            return {
                "stats": stats,
                "asigned": asigned,
                "reassigned": reassigned,
                "ticketUserSumaryList": ticketUserSumaryList,
                "myCurrentTickets": myCurrentTicktes,
                "unassignedList": unassignedList,
                "topColaborator": topColaboratorList,
            }
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getTicketDetails(self, id: str):
        session = self.cn.getSession()
        try:
            ticketDetailList = []
            details = session.query(TicketDetail).filter_by(ticketId=id).all()
            for detail in details:
                ticketDetailList.append(detail.__json__())
            return ticketDetailList
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def createEvidenceTicket(self, detail: TicketDetail):
        session = self.cn.getSession()
        try:
            session.add(detail)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating evidence ticket: {e}")
            return False
        finally:
            self.cn.closeSession(session)
