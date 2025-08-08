from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.PaymentMethod.PaymentMethodRepository import PaymentMethodRepository
from model.PaymentMethods.paymentMethod import PaymentMethod


class PaymentMethodController(Resource):
    def get(self):
        paymentMethodRepository = PaymentMethodRepository()
        id = request.args.get("id")
        default = request.args.get("default")
        # if requires_scope("read:admin"):
        if id is not None:
            result = paymentMethodRepository.getPaymentMethodbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if default == "crypto":
            result = paymentMethodRepository.getPaymentMethodDefaultCrypto()
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if default == "fiat":
            result = paymentMethodRepository.getPaymentMethodDefaultFiat()
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(paymentMethodRepository.getPaymentMethods())

    def post(self):

        paymentMethodRepository = PaymentMethodRepository()
        data = request.get_json()
        paymentMethod = PaymentMethod()

        paymentMethod.paymentName = data["paymentName"]
        paymentMethod.login = data["login"]
        paymentMethod.password = data["password"]
        paymentMethod.server = data["server"]
        paymentMethod.token = data["token"]
        paymentMethod.key = data["key"]
        paymentMethod.secret = data["secret"]

        paymentMethod.isDefault = False

        paymentMethod.isActive = True
        paymentMethod.createdAt = func.now()
        paymentMethod.updatedAt = func.now()

        result = paymentMethodRepository.createPaymentMethod(paymentMethod)
        return jsonify({"message": f"{result}"})

    def put(self):
        paymentMethodRepository = PaymentMethodRepository()
        data = request.get_json()
        
        paymentMethod = PaymentMethod(**data)
        paymentMethod.updatedAt = func.now()

        result = paymentMethodRepository.updatePaymentMethod(paymentMethod)
        print(result)
        return jsonify(
            {"message": "PaymentMethod updated with id {}".format(data["id"])}
        )

    def delete(self):
        paymentMethodRepository = PaymentMethodRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = paymentMethodRepository.deletePaymentMethods(id)
            return jsonify({"message": "PaymentMethod deleted with id {}".format(id)})
