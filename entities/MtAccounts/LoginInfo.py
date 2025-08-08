class LoginInfo:
    def __init__(
        self,
        Phase_Id=None,
        Challenge_id=None,
        Initial_date=None,
        Account_size=None,
        Balance_top=None,
        Balance_buttom=None,
        Equity=None,
        Max_Equity=None,
        Min_Equity=None,
        Profit_target=None,
        Daily_draw_down=None,
        Overall_draw_down=None,
        Profit_target_perc=None,
        Daily_draw_down_perc=None,
        Overall_draw_down_perc=None,
        GrossProfit=None,
    ):
        self.Phase_Id: str = Phase_Id
        self.Challenge_id: str = Challenge_id
        self.Initial_date: str = Initial_date
        self.Account_size: float = Account_size
        self.Balance_top: float = Balance_top
        self.Balance_buttom: float = Balance_buttom
        self.Equity: float = Equity
        self.Max_Equity: float= Max_Equity
        self.Min_Equity: float= Min_Equity
        self.Profit_target: float = Profit_target
        self.Daily_draw_down: float = Daily_draw_down
        self.Overall_draw_down: float = Overall_draw_down
        self.Profit_target_perc: float = Profit_target_perc
        self.Daily_draw_down_perc: float = Daily_draw_down_perc
        self.Overall_draw_down_perc: float = Overall_draw_down_perc
        self.GrossProfit: float = GrossProfit

    def __json__(self):
        return {
            "Phase_Id": self.Phase_Id,
            "Challenge_id": self.Challenge_id,
            "Initial_date": self.Initial_date,
            "Account_size": self.Account_size,
            "Balance_top": self.Balance_top,
            "Balance_buttom": self.Balance_buttom,
            "Equity": self.Equity,
            "Max_Equity": self.Max_Equity,
            "Min_Equity": self.Min_Equity,
            "Profit_target": self.Profit_target,
            "Daily_draw_down": self.Daily_draw_down,
            "Overall_draw_down": self.Overall_draw_down,
            "Profit_target_perc": self.Profit_target_perc,
            "Daily_draw_down_perc": self.Daily_draw_down_perc,
            "Overall_draw_down_perc": self.Overall_draw_down_perc,
            "GrossProfit": self.GrossProfit,
        }
