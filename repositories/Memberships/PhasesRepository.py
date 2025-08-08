import decimal
from model.Memberships.phases import Phases
import json
from dotenv import load_dotenv
from sqlalchemy import func
from helpers.connectionDB import ConnectionDB
import os
import sys

from repositories.Memberships.IPhasesRepository import IPhasesRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


def to_list_json(obj):
    return {
        "id": obj.id,
        "title": obj.title,
        "scalability": str(obj.scalability),
        "daily_max_loss": obj.daily_max_loss,
        "overal_max_loss": obj.overal_max_loss,
        "max_positions": obj.max_positions,
        "max_lots": obj.max_lots,
        "min_trading_days": obj.min_trading_days,
        "max_trading_days": obj.max_trading_days,
        "available_Leverage": obj.available_Leverage,
        "performance_split_client": obj.performance_split_client,
        "performance_split_firm": obj.performance_split_firm,
        "calculated_days_as": obj.calculated_days_as,
        "calculate_daily_loss": obj.calculate_daily_loss,
        "inactivity_days": obj.inactivity_days,
        "group": obj.group,
        "profit_target": str(obj.profit_target),
        "is_stoploss_required": obj.is_stoploss_required,
        "expert_prohibited": obj.expert_prohibited,
        "asScability": obj.asScability,
        "asWithdrawable": obj.asWithdrawable,
        "asRefund": obj.asRefund,
        "asVerification": obj.asVerification,
        "createdBy": obj.createdBy,
        "updatedBy": obj.updatedBy,
        "createdAt": obj.createdAt.strftime("%Y-%m-%d"),
        "updatedAt": obj.updatedAt.strftime("%Y-%m-%d"),
        "membershipId": obj.membershipId,
        "challengeCerficateId": obj.challengeCerficateId,
        "challengefailTemplateId": obj.challengefailTemplateId,
        "challengeapproveTemplateId": obj.challengeapproveTemplateId,
        "isActive": obj.isActive,
    }


class PhasesRepository(IPhasesRepository):

    def __init__(self):
        self.cn = ConnectionDB()

    def createPhase(self, phases: Phases):
        session = self.cn.getSession()
        try:
            del phases.id
            max_phase_seq = session.query(func.max(Phases.phaseSeq)).filter(Phases.membershipId==phases.membershipId).scalar()
            if max_phase_seq == None:
                phases.phaseSeq = 1
            else:
                phases.phaseSeq = max_phase_seq + 1
            session.add(phases)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error creating phase: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def updatePhase(self, phases: Phases):
        session = self.cn.getSession()
        try:
            if phases.id == "":
                del phases.id
                max_phase_seq = session.query(func.max(Phases.phaseSeq)).filter(Phases.membershipId==phases.membershipId).scalar()
                if max_phase_seq == None:
                    phases.phaseSeq = 1
                else:
                    phases.phaseSeq = max_phase_seq + 1
                phases.createdBy = phases.updatedBy
                phases.createdAt = func.now()
                session.add(phases)
                session.commit()
                return phases
            old_phases = session.query(Phases).filter(Phases.id == phases.id).first()

            if old_phases != None:
                max_phase_seq = session.query(func.max(Phases.phaseSeq)).scalar()
                
                old_phases.title = phases.title
                old_phases.scalability = decimal.Decimal(phases.scalability)
                old_phases.daily_max_loss = phases.daily_max_loss
                old_phases.overal_max_loss = phases.overal_max_loss
                old_phases.max_positions = phases.max_positions
                old_phases.max_lots = phases.max_lots
                old_phases.min_trading_days = phases.min_trading_days
                old_phases.max_trading_days = phases.max_trading_days
                old_phases.available_Leverage = phases.available_Leverage
                old_phases.performance_split_client = phases.performance_split_client
                old_phases.performance_split_firm = phases.performance_split_firm
                old_phases.calculated_days_as = int(phases.calculated_days_as)
                old_phases.calculate_daily_loss = int(phases.calculate_daily_loss)
                old_phases.inactivity_days = phases.inactivity_days
                old_phases.group = phases.group

                old_phases.profit_target = decimal.Decimal(phases.profit_target)
                old_phases.is_stoploss_required = phases.is_stoploss_required
                old_phases.expert_prohibited = phases.expert_prohibited
                old_phases.asScability = phases.asScability
                old_phases.asWithdrawable = phases.asWithdrawable
                old_phases.asRefund = phases.asRefund
                old_phases.asVerification = phases.asVerification
                old_phases.challengeapproveTemplateId = (
                    phases.challengeapproveTemplateId
                )
                old_phases.challengefailTemplateId = phases.challengefailTemplateId
                old_phases.challengeCerficateId = phases.challengeCerficateId
                old_phases.updatedBy = phases.updatedBy
                old_phases.updatedAt = func.now()
                old_phases.isActive = phases.isActive

            else:
                phases.phaseSeq = 1
                phases.createdBy = phases.updatedBy
                phases.createdAt = func.now()
                session.add(phases)
            session.commit()
            return old_phases
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deletePhases(self, id: str):
        session = self.cn.getSession()
        try:
            item = session.query(Phases).filter_by(id=id).first()
            session.delete(item)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting phase: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def deletePhasesbyMembershipId(self, id: str):
        session = self.cn.getSession()
        try:
            itemList = session.query(Phases).filter_by(membershipId=id).all()
            for i in itemList:
                session.delete(i)
                session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Error deleting phase by member: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPhasebyId(self, id: str):
        session = self.cn.getSession()
        try:
            result = session.query(Phases).filter_by(id=id).first()
            return result
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPhasebyMembership(self, id: str):
        session = self.cn.getSession()
        try:
            list = session.query(Phases).filter_by(membershipId=id).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPhasebyMembershipId(self, id: str):
        session = self.cn.getSession()
        try:
            phase = session.query(Phases).filter_by(membershipId=id).first()
            return phase
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getFirstPhasebyMembershipId(self, id: str):
        session = self.cn.getSession()
        try:
            phase = (
                session.query(Phases)
                .filter_by(membershipId=id)
                .order_by(Phases.phaseSeq.asc())
                .first()
            )
            return phase
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getPhases(self):
        session = self.cn.getSession()
        try:
            list = session.query(Phases).all()
            json_array_string = json.dumps([to_list_json(obj) for obj in list])
            return json.loads(json_array_string)
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)

    def getLastCreatedPhase(self):
        session = self.cn.getSession()
        try:
            max_phase_seq = (
                session.query(Phases)
                .join(func.max(Phases.phaseSeq).label("max_phase_seq"))
                .filter(Phases.phaseSeq == func.max(Phases.phaseSeq))
            ).first()
            return max_phase_seq
        except Exception as e:
            session.rollback()
            print(f"Error creating price rate: {e}")
            return False
        finally:
            self.cn.closeSession(session)
