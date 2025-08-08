# memberships.py

from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, Numeric, String, Integer
from sqlalchemy import ForeignKey


class Phases(Base, BaseMixin):
    __tablename__ = "phases"
    title = Column(String(250))
    scalability = Column(Numeric(precision=10, scale=2))
    daily_max_loss = Column(Integer())
    overal_max_loss = Column(Integer())
    max_positions = Column(Integer())
    max_lots = Column(Integer())
    min_trading_days = Column(Integer())
    max_trading_days = Column(Integer())
    available_Leverage = Column(String(50))
    performance_split_client = Column(Integer())
    performance_split_firm = Column(Integer())
    calculated_days_as = Column(Integer())
    calculate_daily_loss = Column(Integer())
    inactivity_days = Column(Integer())
    phaseSeq = Column(Integer(), default=0)
    group = Column(String(500))
    profit_target = Column(Numeric(precision=10, scale=2))
    is_stoploss_required = Column(BOOLEAN, unique=False, default=True)
    expert_prohibited = Column(BOOLEAN, unique=False, default=True)
    asScability = Column(BOOLEAN, unique=False, default=True)
    asWithdrawable = Column(BOOLEAN, unique=False, default=True)
    asRefund = Column(BOOLEAN, unique=False, default=True)
    asVerification = Column(BOOLEAN, unique=False, default=True)
    createdBy = Column(String(50))
    updatedBy = Column(String(50))

    isActive = Column(BOOLEAN, unique=False, default=True)
    membershipId = Column(String(36), ForeignKey("memberships.id"), primary_key=True)
    challengeCerficateId = Column(
        String(36), ForeignKey("challengeCerficate.id"), nullable=True
    )
    challengefailTemplateId = Column(
        String(36), ForeignKey("emailTemplate.id"), nullable=True
    )
    challengeapproveTemplateId = Column(
        String(36), ForeignKey("emailTemplate.id"), nullable=True
    )
    isActive = Column(BOOLEAN, unique=False, default=True)

    def __json__(self):
        return {
            "id": self.id,
            "title": self.title,
            "scalability": str(self.scalability),
            "daily_max_loss": self.daily_max_loss,
            "overal_max_loss": self.overal_max_loss,
            "max_positions": self.max_positions,
            "max_lots": self.max_lots,
            "min_trading_days": self.min_trading_days,
            "max_trading_days": self.max_trading_days,
            "available_Leverage": self.available_Leverage,
            "performance_split_client": self.performance_split_client,
            "performance_split_firm": self.performance_split_firm,
            "calculated_days_as": self.calculated_days_as,
            "calculate_daily_loss": self.calculate_daily_loss,
            "inactivity_days": self.inactivity_days,
            "group": self.group,
            "phaseSeq": self.phaseSeq,
            "profit_target": str(self.profit_target),
            "is_stoploss_required": self.is_stoploss_required,
            "expert_prohibited": self.expert_prohibited,
            "asScability": self.asScability,
            "asWithdrawable": self.asWithdrawable,
            "asRefund": self.asRefund,
            "asVerification": self.asVerification,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
            "membershipId": self.membershipId,
            "challengeCerficateId": self.challengeCerficateId,
            "challengefailTemplateId": self.challengefailTemplateId,
            "challengeapproveTemplateId": self.challengeapproveTemplateId,
            "isActive": self.isActive,
        }
