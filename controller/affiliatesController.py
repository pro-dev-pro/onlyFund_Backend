from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Affiliates.AffiliatesRepository import AffiliateRepository
from model.Affiliates.affiliates import Affiliates


class AffiliatesController(Resource):
    def get(self):
        affiliatesRepository = AffiliateRepository()
        id = request.args.get("id")
        ref = request.args.get("ref")
        stat = request.args.get("stat")
        me = request.args.get("me")
        username = request.args.get("username")

        if me is not None:
            result = affiliatesRepository.getMyAffiliates(username)
            return jsonify(result)
        if stat is not None:
            result = affiliatesRepository.getAffiliatesStat()
            return jsonify(result)
        if id is not None:
            result = affiliatesRepository.getAffiliatebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is None and ref is not None:
            return jsonify(affiliatesRepository.getAffiliatebyUsername(ref))
        elif id is None:
            return jsonify(affiliatesRepository.getAffiliates())

    def post(self):

        affiliatesRepository = AffiliateRepository()
        data = request.get_json()
        affiliates = Affiliates()

        affiliates.createdBy = data["createdBy"]
        affiliates.updatedBy = data["updatedBy"]
        affiliates.isActive = data["isActive"]
        affiliates.createdAt = func.now()
        affiliates.updatedAt = func.now()
        affiliates.userId = data["userId"]
        affiliates.userReferedId = data["userReferedId"]
        affiliates.affiliatePercentageId = data["affiliatePercentageId"]

        result = affiliatesRepository.createAffiliate(affiliates)
        return jsonify({"message": f"{result}"})

    def put(self):
        disable = request.args.get("disable")
        id = request.args.get("id")
        affiliatesRepository = AffiliateRepository()

        if disable is not None:
            result = affiliatesRepository.disableAffiliate(id)
            return result
        else:

            data = request.get_json()
            affiliates = Affiliates()

            affiliates.createdBy = data["createdBy"]
            affiliates.updatedBy = data["updatedBy"]
            affiliates.isActive = data["isActive"]
            affiliates.updatedAt = func.now()
            affiliates.userId = data["userId"]
            affiliates.userReferedId = data["userReferedId"]
            affiliates.affiliatePercentageId = data["affiliatePercentageId"]
            affiliates.id = data["id"]

            result = affiliatesRepository.updateAffiliate(affiliates)
            print(result)
            return jsonify(
                {"message": "Affiliates updated with id {}".format(data["id"])}
            )

    def delete(self):
        affiliatesRepository = AffiliateRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = affiliatesRepository.deleteAffiliates(id)
            return jsonify({"message": "Affiliates deleted with id {}".format(id)})
