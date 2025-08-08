from decimal import Decimal


class FinancialStat:

    def __init__(self):
        self,
        self.primaryIncome: Decimal = 0
        self.totalSalesToday: Decimal = 0
        self.totalSalesWeek: Decimal = 0
        self.totalSalesMonth: Decimal = 0
        self.totasSalesYear: Decimal = 0
        self.totalSales: Decimal = 0
        self.totalPaymentsFees: Decimal = 0
        self.totalFeesPaidNFG: Decimal = 0
        self.totalFeesPaidCryptoChill: Decimal = 0
        self.totalSalesFromAffiliates: Decimal = 0
        self.totalDirectSalesCompany: Decimal = 0
        self.totalPayoutsAffiliates: Decimal = 0
        self.totalPayoutTraders: Decimal = 0
        self.fundedAccountsLost: Decimal = 0
        self.refunds: int = 0
        self.challengesSold: int = 0
        self.challengeLosts: int = 0
        self.activeFundedAccounts: int = 0
        self.ongoingChallenges: int = 0
        self.totalDiscountCoupons: Decimal = 0

    def __json__(self):
        return {
            "primaryIncome": self.primaryIncome,
            "totalSalesToday": self.totalSalesToday,
            "totalSalesWeek": self.totalSalesWeek,
            "totalSalesMonth": self.totalSalesMonth,
            "totasSalesYear": self.totasSalesYear,
            "totalSales": self.totalSales,
            "totalPaymentsFees": self.totalPaymentsFees,
            "totalFeesPaidNFG": self.totalFeesPaidNFG,
            "totalFeesPaidCryptoChill": self.totalFeesPaidCryptoChill,
            "totalSalesFromAffiliates": self.totalSalesFromAffiliates,
            "totalDirectSalesCompany": self.totalDirectSalesCompany,
            "totalPayoutsAffiliates": self.totalPayoutsAffiliates,
            "totalPayoutTraders": self.totalPayoutTraders,
            "fundedAccountsLost": self.fundedAccountsLost,
            "refunds": self.refunds,
            "challengesSold": self.challengesSold,
            "challengeLosts": self.challengeLosts,
            "activeFundedAccounts": self.activeFundedAccounts,
            "ongoingChallenges": self.ongoingChallenges,
            "totalDiscountCoupons": self.totalDiscountCoupons,
        }

    primaryIncome = 0
    totalSalesToday: Decimal = 0
    totalSalesWeek: Decimal = 0
    totalSalesMonth: Decimal = 0
    totasSalesYear: Decimal = 0
    totalSales: Decimal = 0
    totalPaymentsFees: Decimal = 0
    totalFeesPaidNFG: Decimal = 0
    totalFeesPaidCryptoChill: Decimal = 0
    totalSalesFromAffiliates: Decimal = 0
    totalDirectSalesCompany: Decimal = 0
    totalPayoutsAffiliates: Decimal = 0
    totalPayoutTraders: Decimal = 0
    fundedAccountsLost = 0
    refunds = 0
    challengesSold = 0
    challengeLosts = 0
    fundedAccountsLost = 0
    passedChallenges = 0
    activeFundedAccounts = 0
    ongoingChallenges = 0
    totalDiscountCoupons = 0
    refunds = 0
    challengesSold = 0
    challengeLosts = 0
    activeFundedAccounts = 0
    ongoingChallenges = 0
    totalDiscountCoupons = 0
