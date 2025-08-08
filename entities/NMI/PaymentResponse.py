class PaymentResponse:
    def __init__(
        self,
        avsresponse: str = None,
        cvvresponse: str = None,
        orderid: str = None,
        response: str = None,
        response_code: str = None,
        responsetext: str = None,
        transactionid: str = None,
        authcode: str = None,
    ):
        self.avsresponse = avsresponse
        self.cvvresponse = cvvresponse
        self.orderid = orderid
        self.response = response
        self.response_code = response_code
        self.responsetext = responsetext
        self.transactionid = transactionid
        self.authcode = authcode

    def __json__(self):
        return {
            "avsresponse": self.avsresponse,
            "cvvresponse": self.cvvresponse,
            "orderid": self.orderid,
            "response": self.response,
            "response_code": self.response_code,
            "responsetext": self.responsetext,
            "transactionid": self.transactionid,
            "authcode": self.authcode,
        }
