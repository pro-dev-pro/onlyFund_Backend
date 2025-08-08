
import binascii
from decimal import Decimal
import json
from model.Orders.orders import Orders
from sqlalchemy import func
from dotenv import load_dotenv
import os
import sys
import requests
import hashlib

from entities.Orders.AddonOptions import AddonOptions
from repositories.Orders.OrdersRepository import OrdersRepository

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class PaymentService:

    def __init__(self, orderId, amount, description):
        self.amount = amount
        self.orderId = orderId
        self.description = description
        self.paguelofacil_url = os.getenv('PAGUELO_FACIL_URL_1')
        self.cclw = os.getenv('PAGUELO_FACIL_CCLW')
        self.return_url = os.getenv('PAGUELO_FACIL_RETURN_URL')

    def payment_paguefacil_http(self, paymentMethod: str, addons: AddonOptions):

        url = f'{self.paguelofacil_url}/LinkDeamon.cfm'

        pf_cf = self.convertUtil(self.orderIdGen(), addons)

        data = {
            "CCLW": self.cclw,
            "CMTN": self.amount,
            "RETURN_URL": self.return_url,
            "CDSC": self.description + '|'+self.orderIdGen(),
            "PF_CF": pf_cf,
            "CARD_TYPE": paymentMethod,
            "EXPIRES_IN": 900
        }
        
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded'
        }

        response = requests.post(url, data=data, headers=headers)
        if response.status_code == 200:
            return response.json()
        else:
            print(
                f'error with mesage reason: {response.reason}.')

    def convertUtil(self, orderId: str, addons: AddonOptions):
        data = [
            {
                "id": "XTRN_OR_ID",
                "nameOrLabel": "xtrn_or_id",
                "type": "hidden",
                "value": f'{orderId}'
            },
            {
                "id": "XTRN_US_ID",
                "nameOrLabel": "xtrn_us_id",
                "type": "hidden",
                "value": f'{orderId}'
            },
            {
                "id": "NO_STOP_LOSS_ID",
                "nameOrLabel": "no_stop_loss_id",
                "type": "hidden",
                "value": f'{addons.noStopLoss}'
            },
            {
                "id": "INCREASE_OVERALL_ID",
                "nameOrLabel": "increase_overall_id",
                "type": "hidden",
                "value": f'{addons.increaseOverall}'
            },
            {
                "id": "PAYOUT_SPLIT_ID",
                "nameOrLabel": "PAYOUT_SPLIT_ID",
                "type": "hidden",
                "value": f'{addons.payoutSplit}'
            },
            {
                "id": "DOULE_LEVARAGE_ID",
                "nameOrLabel": "DOULE_LEVARAGE_ID",
                "type": "hidden",
                "value": f'{addons.douleLevarage}'
            },
            {
                "id": "BUNDLE_ID",
                "nameOrLabel": "BUNDLE_ID",
                "type": "hidden",
                "value": f'{addons.bundle}'
            }
        ]
        json_string = json.dumps(data)
        json_str = json_string.encode('utf-8')
        hex_bytes = binascii.b2a_hex(json_str, bytes_per_sep=4)
        hex_string = hex_bytes.decode()
        return hex_string

    def orderIdGen(self):
        ordersRepository = OrdersRepository()
        last_id = ordersRepository.getLastOrderId()
        new_id = str(int(last_id))
        formatted_id = new_id.zfill(6)
        return formatted_id

    def createDraftOrder(self, trans_cod: str, trans_url: str, data: [], addons: AddonOptions):
        order = Orders()

        order.details = data['description']
        order.items = data['items']
        order.total = Decimal(data['amount'])
        order.tax = Decimal(data['tax'])
        order.orderStatus = "pending"
        order.orderType = "purchase"
        order.trasactionId = self.orderIdGen()
        order.details = trans_cod + '|'+trans_url
        order.paymentId = trans_cod
        order.paymentMethod = data['paymentMethod']
        order.paymentStatus = "draft"
        order.asAffiliate = data['asAffiliate']
        order.asCoupon = data['asCoupon']
        order.asAddons = data['asAddons']
        order.addons = json.dumps(addons.__json__())
        order.couponCode = data['couponCode']
        order.affiliateCode = data['affiliateCode']
        order.termsAccept = data['termsAccept']
        order.createdAt = func.now()
        order.createdBy = "system"
        order.updatedBy = "system"
        order.updatedAt = func.now()
        order.isActive = True

        ordersRepository = OrdersRepository()
        ordersRepository.createOrder(order)
