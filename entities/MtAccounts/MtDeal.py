# MtDeals.py


class MTDeal:

    def __init__(
        self,
        action=None,
        actionLabel=None,
        comment=None,
        commission=None,
        contractSize=None,
        deal=None,
        dealer=None,
        digits=None,
        digitsCurrency=None,
        entry=None,
        expertID=None,
        externalID=None,
        fee=None,
        flags=None,
        gateway=None,
        login=None,
        marketAsk=None,
        marketBid=None,
        marketLast=None,
        modificationFlags=None,
        obsoleteValue=None,
        order=None,
        positionID=None,
        price=None,
        priceGateway=None,
        pricePosition=None,
        priceSL=None,
        priceTP=None,
        profit=None,
        profitRaw=None,
        rateMargin=None,
        rateProfit=None,
        reason=None,
        storage=None,
        symbol=None,
        tickSize=None,
        tickValue=None,
        time=None,
        timeMsc=None,
        value=None,
        volume=None,
        volumeClosed=None,
        volumeClosedExt=None,
        volumeExt=None,
    ):

        action: int = action
        actionLabel: str = actionLabel
        comment: str = comment
        commission: float = commission
        contractSize: float = contractSize
        deal: int = deal
        dealer: int = dealer
        digits: int = digits
        digitsCurrency: float = digitsCurrency
        entry: str = entry
        expertID: int = expertID
        externalID: str = externalID
        fee: float = fee
        flags: int = flags
        gateway: str = gateway
        login: int = login
        marketAsk: float = marketAsk
        marketBid: float = marketBid
        marketLast: float = marketLast
        modificationFlags: int = modificationFlags
        obsoleteValue: float = obsoleteValue
        order: int = order
        positionID: int = positionID
        price: float = price
        priceGateway: float = priceGateway
        pricePosition: float = pricePosition
        priceSL: float = priceSL
        priceTP: float = priceTP
        profit: float = profit
        profitRaw: float = profitRaw
        rateMargin: float = rateMargin
        rateProfit: float = rateProfit
        reason: int = reason
        storage: float = storage
        symbol: str = symbol
        tickSize: float = tickSize
        tickValue: float = tickValue
        time: int = time
        timeMsc: float = timeMsc
        value: float = value
        volume: int = volume
        volumeClosed: int = volumeClosed
        volumeClosedExt: int = volumeClosedExt
        volumeExt: int = volumeExt

    def __json__(self):
        return {
            "action": self.action,
            "actionLabel": self.actionLabel,
            "comment": self.comment,
            "commission": self.commission,
            "contractSize": self.contractSize,
            "deal": self.deal,
            "dealer": self.dealer,
            "digits": self.digits,
            "digitsCurrency": self.digitsCurrency,
            "entry": self.entry,
            "expertID": self.expertID,
            "externalID": self.externalID,
            "fee": self.fee,
            "flags": self.flags,
            "gateway": self.gateway,
            "login": self.login,
            "marketAsk": self.marketAsk,
            "marketBid": self.marketBid,
            "marketLast": self.marketLast,
            "modificationFlags": self.modificationFlags,
            "obsoleteValue": self.obsoleteValue,
            "order": self.order,
            "positionID": self.positionID,
            "price": self.price,
            "priceGateway": self.priceGateway,
            "pricePosition": self.pricePosition,
            "priceSL": self.priceSL,
            "priceTP": self.priceTP,
            "profit": self.profit,
            "profitRaw": self.profitRaw,
            "rateMargin": self.rateMargin,
            "rateProfit": self.rateProfit,
            "reason": self.reason,
            "storage": self.storage,
            "symbol": self.symbol,
            "tickSize": self.tickSize,
            "tickValue": self.tickValue,
            "time": self.time,
            "timeMsc": self.timeMsc,
            "value": self.value,
            "volume": self.volume,
            "volumeClosed": self.volumeClosed,
            "volumeClosedExt": self.volumeClosedExt,
            "volumeExt": self.volumeExt,
        }
