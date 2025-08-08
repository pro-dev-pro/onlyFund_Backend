from flask import json, jsonify, make_response, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.PriceRates.PriceRatesRepository import PriceRatesRepository
from model.PriceRates.priceRates import PriceRates


class PriceRatesController(Resource):
    def get(self):
        priceRatesRepository = PriceRatesRepository()
        id = request.args.get("id")
        type = request.args.get("type")
        withMemName = request.args.get("withMemName")
        fromdate= request.args.get("fromdate")
        todate= request.args.get("todate")
        filter= request.args.get("filter")
        if type is not None:
            return jsonify(priceRatesRepository.getallPriceRatebyType(type))
        if id is not None:
            result = priceRatesRepository.getPriceRatebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif withMemName is not None and fromdate is not None and todate is not None and filter is not None:
            return jsonify(priceRatesRepository.getPriceRatesWithMemNameFilter(fromdate, todate))
        elif withMemName is not None:
            return jsonify(priceRatesRepository.getPriceRatesWithMemName())
        elif id is None:
            return jsonify(priceRatesRepository.getPriceRates())

    def post(self):

        priceRatesRepository = PriceRatesRepository()
        data = request.get_json()
        priceRates = PriceRates()
        priceRates.account_size = data["account_size"]
        priceRates.price = data["price"]
        priceRates.membershipTypeId = data["membershipTypeId"]
        priceRates.createdBy = data["createdBy"]
        priceRates.updatedBy = data["createdBy"]
        priceRates.createdAt = func.now()
        priceRates.updatedAt = func.now()
        priceRates.isActive = True

        result = priceRatesRepository.createPriceRate(priceRates)
        if result == False:
            result = make_response(
                "price rate is not create in database, please contact, your administrator",
                205,
            )
            return result
        result = make_response("Price Rate Ceated", 201)
        return result

    def put(self):
        priceRatesRepository = PriceRatesRepository()
        data = request.get_json()
        priceRates = PriceRates()

        priceRates.account_size = data["account_size"]
        priceRates.price = data["price"]
        priceRates.membershipTypeId = data["membershipTypeId"]

        priceRates.updatedBy = data["updatedBy"]
        priceRates.id = data["id"]
        priceRates.isActive = data["isActive"]
        priceRates.updatedAt = func.now()

        result = priceRatesRepository.updatePriceRate(priceRates)
        if result == False:
            result = make_response(
                "price rate is not updated in database, please contact, your administrator",
                205,
            )
            return result
        result = make_response("Price Rate Updated", 201)
        return result

    def delete(self):
        priceRatesRepository = PriceRatesRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = priceRatesRepository.deletePriceRates(id)
            return jsonify({"message": "Permissions deleted with id {}".format(id)})
