
# MtDeals.py

class MtStats:

    def __init__(self, lastBalance, totalDayProfit, totalDayLoss, winingTrades, loosingTrades, totalTrades, balance, totalLots, averageProfit, averageLoss, winRatePorcentage, lossRatePorcentage):
        self.lastBalance = lastBalance
        self.totalDayProfit = totalDayProfit
        self.totalDayLoss = totalDayLoss
        self.winingTrades = winingTrades
        self.loosingTrades = loosingTrades
        self.totalTrades = totalTrades
        self.balance = balance
        self.totalLots = totalLots
        self.averageProfit = averageProfit
        self.averageLoss = averageLoss
        self.winRatePorcentage = winRatePorcentage
        self.lossRatePorcentage = lossRatePorcentage

    def __json__(self):
        return {
            "lastBalance": self.lastBalance,
            "totalDayProfit": self.totalDayProfit,
            "totalDayLoss": self.totalDayLoss,
            "winingTrades": self.winingTrades,
            "loosingTrades": self.loosingTrades,
            "totalTrades": self.totalTrades,
            "balance": self.balance,
            "totalLots": self.totalLots,
            "averageProfit": self.averageProfit,
            "averageLoss": self.averageLoss,
            "winRatePorcentage": self.winRatePorcentage,
            "lossRatePorcentage": self.lossRatePorcentage
        }
