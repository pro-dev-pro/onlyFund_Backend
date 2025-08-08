class AddonOptions:

    def __init__(self):
        self.noStopLoss: bool
        self.increaseOverall: bool
        self.payoutSplit: bool
        self.douleLevarage: bool
        self.bundle: bool
        self.brokerId: str
        self.rateId: str

    def __json__(self):
        return {
            "noStopLoss": self.noStopLoss,
            "increaseOverall": self.increaseOverall,
            "payoutSplit": self.payoutSplit,
            "douleLevarage": self.douleLevarage,
            "bundle": self.bundle,
            "brokerId": self.brokerId,
            "rateId": self.rateId,
        }
