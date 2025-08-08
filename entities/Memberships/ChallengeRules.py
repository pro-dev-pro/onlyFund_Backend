class ChallengeRules:

    def __init__(
        self,
        Challenge_name: str = None,
        Challenge_Id: str = None,
        BrokerGroup: str = None,
        Phase_Id: str = None,
        Scalability: float = None,
        Daily_max_loss: float = None,
        Overal_max_loss: float = None,
        Max_positions: float = None,
        Max_lots: float = None,
        Min_trading_days: float = None,
        Max_trading_days: float = None,
        Available_Leverage: float = None,
        Performance_split_client: float = None,
        Performance_split_firm: float = None,
        Calculate_daily_loss: float = None,
        Inactivity_days: float = None,
        Profit_target: float = None,
    ):

        self.Challenge_name: str = Challenge_name
        self.Challenge_Id: str = Challenge_Id
        self.BrokerGroup: str = BrokerGroup
        self.Phase_Id: str = Phase_Id
        self.Scalability: float = Scalability
        self.Daily_max_loss: float = Daily_max_loss
        self.Overal_max_loss: float = Overal_max_loss
        self.Max_positions: float = Max_positions
        self.Max_lots: float = Max_lots
        self.Min_trading_days: float = Min_trading_days
        self.Max_trading_days: float = Max_trading_days
        self.Available_Leverage: float = Available_Leverage
        self.Performance_split_client: float = Performance_split_client
        self.Performance_split_firm: float = Performance_split_firm
        self.Calculate_daily_loss: float = Calculate_daily_loss
        self.Inactivity_days: float = Inactivity_days
        self.Profit_target: float = Profit_target

    def __json__(self):
        return {
            "Challenge_name": self.Challenge_name,
            "Challenge_Id": self.Challenge_Id,
            "BrokerGroup": self.BrokerGroup,
            "Phase_Id": self.Phase_Id,
            "Scalability": self.Scalability,
            "Daily_max_loss": self.Daily_max_loss,
            "Overal_max_loss": self.Overal_max_loss,
            "Max_positions": self.Max_positions,
            "Max_lots": self.Max_lots,
            "Min_trading_days": self.Min_trading_days,
            "Max_trading_days": self.Max_trading_days,
            "Available_Leverage": self.Available_Leverage,
            "Performance_split_client": self.Performance_split_client,
            "Performance_split_firm": self.Performance_split_firm,
            "Calculate_daily_loss": self.Calculate_daily_loss,
            "Inactivity_days": self.Inactivity_days,
            "Profit_target": self.Profit_target,
        }
