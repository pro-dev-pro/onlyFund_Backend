# clientDashboardModel.py
from decimal import Decimal
from typing import List


class ClientDashboardModel:

    def __init__(self):
        self.username: str
        self.rol: str
        self.permissions: List[Permissions]
        self.orders: List[Orders]
        self.notifications: List[Notifications]
        self.mtAccounts: List[MtAccounts]
        self.affiliateOrders: List[AffiliateOrders]
        self.affiliateStats: AffiliateStats()
        self.clientStats: ClientStats()

    def __json__(self):
        return {
            "username": self.username,
            "rol": self.rol,
            "permissions": self.permissions,
            "orders": self.orders,
            "notifications": self.notifications,
            "mtAccounts": self.mtAccounts,
            "affiliateOrders": self.affiliateOrders,
            "affiliateStats": self.affiliateStats,
            "clientStats": self.clientStats
        }


class Permissions:
    def __init__(self):
        self.name: str
        self.description: str
        self.api: str

    def __json__(self):
        return {
            "name": self.name,
            "description": self.description,
            "api": self.api
        }


class Orders:
    def __init__(self):
        self.status: Decimal
        self.total: Decimal
        self.details: Decimal

    def __json__(self):
        return {
            "status": self.status,
            "total": self.total,
            "details": self.details
        }


class Notifications:
    def __init__(self):
        self.status: bool
        self.type: str
        self.title: str
        self.details: str

    def __json__(self):
        return {
            "status": self.status,
            "type": self.type,
            "title": self.title,
            "details": self.details
        }


class MtAccounts:
    def __init__(self):
        self.account_type: str
        self.initial_balance: Decimal
        self.actual_balance: Decimal
        self.result: str

    def __json__(self):
        return {
            "account_type": self.account_type,
            "initial_balance": self.initial_balance,
            "actual_balance": self.actual_balance,
            "result": self.result
        }


class AffiliateOrders:
    def __init__(self):
        self.affiliate_name: Decimal
        self.challenge: Decimal
        self.total: Decimal

    def __json___(self):
        return {
            "affiliate_name": self.affiliate_name,
            "challenge": self.challenge,
            "total": self.total
        }


class AffiliateStats:
    def __init__(self):
        self.month_affiliate_total: Decimal
        self.count_affiliate: Decimal
        self.total_earned: Decimal
        self.total_balance: Decimal

    def __json__(self):
        return {
            "month_affiliate_total": self.month_affiliate_total,
            "count_affiliate": self.count_affiliate,
            "total_earned": self.total_earned,
            "total_balance": self.total_balance
        }


class ClientStats:
    def __init__(self):
        self.month_withdraws: Decimal
        self.activated_accounts: Decimal
        self.pending_withdraws: Decimal
        self.total_withdraws: Decimal

    def __json__(self):
        return {
            "month_withdraws": self.month_withdraws,
            "activated_accounts": self.activated_accounts,
            "pending_withdraws": self.pending_withdraws,
            "total_withdraws": self.total_withdraws
        }
