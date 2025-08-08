import base64
import hashlib
import hmac
import json
import time
import requests

from entities.CrypyoChill.Invoice import Invoice
from entities.CrypyoChill.InvoiceResponse import InvoiceResponse
from entities.CrypyoChill.Payload import Payload
from entities.CrypyoChill.ProfileResponse import ProfileResponse


def to_list_json(obj):
    return {
        "kind": obj["kind"],
        "custom_fee": obj["custom_fee"],
        "min_confirmations": obj["min_confirmations"],
    }


class Crypto:

    def __init__(self, api_url: str, api_key: str, api_secret: str):
        self
        self.api_key = api_key
        self.api_url = api_url
        self.api_secret = api_secret

    def encode_hmac(self, key, msg="Create payment", digestmod=hashlib.sha256):
        return hmac.new(key.encode(), msg=msg, digestmod=digestmod).hexdigest()

    def cryptochill_api_request(self, endpoint, payload=None, method="GET", qr=False):
        payload_nonce = str(int(time.time() * 1000))
        if qr == True:
            request_path = "/sdk/v1/%s" % endpoint
            self.api_url = "https://cryptochill.com"
        else:
            request_path = "/v1/%s/" % endpoint
        payload = payload or {}
        payload.update({"request": request_path, "nonce": payload_nonce})

        # Encode payload to base64 format and create signature using your API_SECRET
        encoded_payload = json.dumps(payload).encode()
        b64 = base64.b64encode(encoded_payload)

        # json_string = json.dumps(payload).encode()
        # base64_encoded_payload = base64.b64encode(json_string.encode('utf-8')).decode('utf-8')
        signature = self.encode_hmac(self.api_secret, b64)

        # Add your API key, encoded payload and signature to following headers
        request_headers = {
            "X-CC-KEY": self.api_key,
            "X-CC-PAYLOAD": b64,
            "X-CC-SIGNATURE": signature,
        }

        # Make request
        response = requests.request(
            method, self.api_url + request_path, headers=request_headers
        )
        return response.content

    def create_invoice(self, invoice: Invoice):
        result = self.cryptochill_api_request("invoices", invoice, "POST")
        data = result.decode("utf-8")
        data = json.loads(data)

        invoiceResponse = InvoiceResponse(**data["result"])
        json_obj_string = json.dumps(invoiceResponse.__json__())
        return json_obj_string

    def getInvoiceInfo(self, id: str):
        result = self.cryptochill_api_request(endpoint=f"invoices/{id}")
        data = result.decode("utf-8")
        data = json.loads(data)

        invoiceResponse = InvoiceResponse(**data["result"])
        json_obj_string = json.dumps(invoiceResponse.__json__())
        return json_obj_string

    def getQrInvoice(self, id: str):
        return self.cryptochill_api_request(endpoint=f"invoices/qr/{id}", qr=True)

    def getCoinList(self, id: str):
        result = self.cryptochill_api_request(endpoint=f"profiles/{id}")
        data = result.decode("utf-8")
        data = json.loads(data)
        profileResponse = ProfileResponse(**data["result"])
        json_array_string = json.dumps([to_list_json(obj) for obj in profileResponse.currencies])
        return json.loads(json_array_string)

    def create_payout(self, payload: any):
        return self.cryptochill_api_request("payouts", payload, "POST")

    def approve_payout(self, payoutId: str):
        return self.cryptochill_api_request(
            f"payouts/{payoutId}", {"approve": True}, "PUT"
        )

    def reject_payout(self, payoutId: str):
        return self.cryptochill_api_request(
            f"payouts/{payoutId}", {"approve": False}, "PUT"
        )
