from decimal import Decimal
from typing import List


class MembershipModel:

    def __init__(self):
        self.name: str
        self.description: str
        self.features: str
        self.membershipTypeId: str
        self.id: str
        self.updatedBy: str
        self.createdBy: str
        self.createdAt: str
        self.updatedAt: str
        self.isActive: bool = False
        self.isPublic: bool = False
        self.asAddons: bool = False
        self.asVerification: bool = False
        self.phases: List[PhaseModel]

    def __json__(self):
        return {
            "name": self.name,
            "description": self.description,
            "features": self.features,
            "membershipTypeId": self.membershipTypeId,
            "id": self.id,
            "updatedBy": self.updatedBy,
            "createdBy": self.createdBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
            "isPublic": self.isPublic,
            "asAddons": self.asAddons,
            "asVerification": self.asVerification,
            "phases": self.phases
        }


class PhaseModel:

    def __init__(self):
        self.id: str
        self.title: str
        self.scalability: Decimal = 0
        self.daily_max_loss: Decimal = 0
        self.overal_max_loss: Decimal = 0
        self.max_positions: Decimal = 0
        self.max_lots: Decimal = 0
        self.min_trading_days: Decimal = 0
        self.max_trading_days: Decimal = 0
        self.available_Leverage: Decimal = 0
        self.performance_split_client: Decimal = 0
        self.performance_split_firm: Decimal = 0
        self.calculated_days_as: str
        self.calculate_daily_loss: str
        self.inactivity_days: Decimal = 0
        self.group: str
        self.profit_target: Decimal = 0
        self.is_stoploss_required: bool = False
        self.expert_prohibited: bool = False
        self.asScability: bool = False
        self.asWithdrawable: bool = False
        self.asRefund: bool = False
        self.asVerification: bool = False
        self.isActive: bool = False

    def __json__(self):
        return {
            "id": self.id,
            "title": self.title,
            "scalability": self.scalability,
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
            "profit_target": self.profit_target,
            "is_stoploss_required": self.is_stoploss_required,
            "expert_prohibited": self.expert_prohibited,
            "asScability": self.asScability,
            "asWithdrawable": self.asWithdrawable,
            "asRefund": self.asRefund,
            "asVerification": self.asVerification,
            "isActive": self.isActive
        }

    def to_list_json(obj):
        return {"id": obj.id, "title": obj.title, "scalability": obj.scalability, "daily_max_loss": obj.daily_max_loss, "overal_max_loss": obj.overal_max_loss, "max_positions": obj.max_positions, "max_lots": obj.max_lots, "min_trading_days": obj.min_trading_days, "max_trading_days": obj.max_trading_days, "available_Leverage": obj.available_Leverage, "performance_split_client": obj.performance_split_client, "performance_split_firm": obj.performance_split_firm, "calculated_days_as": obj.calculated_days_as, "calculate_daily_loss": obj.calculate_daily_loss, "inactivity_days": obj.inactivity_days, "group": obj.group, "profit_target": obj.profit_target, "is_stoploss_required": obj.is_stoploss_required, "expert_prohibited": obj.expert_prohibited, "asScability": obj.asScability, "asWithdrawable": obj.asWithdrawable, "asRefund": obj.asRefund, "asVerification": obj.asVerification, "isActive": obj.isActive}
