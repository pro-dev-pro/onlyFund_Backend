from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Coupon.GiveAwayRepository import GiveawayRepository
from model.Coupon.giveaway import Giveaway
from repositories.Users.UsersRepository import UsersRepository


class GiveAwayAdmController(Resource):

    def get(self):

        giveawayRepository = GiveawayRepository()
        id = request.args.get("id")
        code = request.args.get("code")
        val = request.args.get("val")
        exist = request.args.get("exist")
        username = request.args.get("username")
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")

        if fromdate == "undefined" or todate == "undefined":
            return jsonify("[]")

        if fromdate is not None and todate is not None:

            result = giveawayRepository.getGiveawaysFiltered(fromdate, todate)
            return jsonify(result)
     
        if username is not None:
            return jsonify(giveawayRepository.getMyGiveaway(username))
        if id is not None:
            result = giveawayRepository.getGiveawaybyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif code is not None and val is not None:
            return giveawayRepository.getGiveawaybyCode(code)
        elif code is not None and exist is not None:
            return giveawayRepository.existGiveaway(code)
        elif id is None and code is not None:
            return giveawayRepository.getGiveawaybyCode(code)
        elif id is None:
            return jsonify(giveawayRepository.getGiveaways())

    def post(self):

        giveawayRepository = GiveawayRepository()
        data = request.get_json()
        giveaway = Giveaway(**data)

        giveaway.isActive = True
        giveaway.createdAt = func.now()
        giveaway.updatedAt = func.now()

        usersRepository = UsersRepository()
        users = usersRepository.getUserbyUserName(giveaway.createdBy)
        giveaway.userId = users.id

        result = giveawayRepository.createGiveaway(giveaway)
        return jsonify({"message": f"{result}"})

    def put(self):
        giveawayRepository = GiveawayRepository()
        data = request.get_json()
        giveaway = Giveaway(**data)

        giveaway.updatedBy = data["updatedBy"]
        giveaway.isActive = data["isActive"]
        giveaway.updatedAt = func.now()

        result = giveawayRepository.updateGiveaway(giveaway)
        return jsonify({"message": f"{result}"})

    def delete(self):
        giveawayRepository = GiveawayRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = giveawayRepository.deleteGiveaways(id)
            return jsonify({"message": f"{result}"})
