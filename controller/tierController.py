from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from model.Affiliates.TierGroups import TierGroups
from repositories.Affiliates.TierGroupRepository import TierGroupRepository
from repositories.Affiliates.TierRepository import TierRepository
from model.Affiliates.Tier import Tier


class TierController(Resource):
    def get(self):
        tierRepository = TierRepository()
        id = request.args.get("id")
        ref = request.args.get("ref")
        group = request.args.get("group")
        name = request.args.get("name")
        tierId = request.args.get("tierId")
        group = request.args.get("group")
        name = request.args.get("name")
        view = request.args.get("view")


        if name is not None and view is not None:
            return jsonify(tierRepository.getComTierbyName(name))
        if group is not None and name is not None:
            return jsonify(tierRepository.getTierbyGroupName(name, group))
        if id is not None:
            result = tierRepository.getTierbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is None and ref is not None:
            return jsonify(tierRepository.getTierbyUsername(ref))
        elif id is None:
            return jsonify(tierRepository.getTiers())

    def post(self):

        tierRepository = TierRepository()
        selectcom = request.args.get("selectcom")
        group = request.args.get("group")
        name = request.args.get("name")
        userId = request.args.get("userId")

        if (
            name is not None
            and group is not None
            and userId is not None
            and selectcom is not None
        ):
            return jsonify(tierRepository.updateUserConfirminS(name, group, userId))
        data = request.get_json()

        count = 0
        for t in data:
            tier = Tier(**t)
            tier.isActive = True
            tier.createdAt = func.now()
            tier.updatedAt = func.now()

            result = tierRepository.createTier(tier)
            if result == True:
                count += 1
        if count > 0:
            return jsonify({"result": result})
        return False

    def put(self):

        tierRepository = TierRepository()

        data = request.get_json()
        count = 0
        for t in data:
            tier = Tier(**t)
            tier.isActive = True
            tier.createdAt = func.now()
            tier.updatedAt = func.now()
           
            result = tierRepository.updateTier(tier)
            if result == True:
                count += 1
        if count > 0:
            return jsonify({"result": result})
        return False

    def delete(self):
        tierRepository = TierRepository()
        uni = request.args.get("uni")
        id = request.args.get("id")
        group = request.args.get("group")
        name = request.args.get("name")
        if group is not None and name is not None:
            result = tierRepository.deleteTiersAll(group, name)
            return jsonify({"result": result})
        if uni is not None:
            id = request.args.get("id")
            result = tierRepository.deleteTiers(id)
            return jsonify({"result": result})

        # if requires_scope("read:admin"):
        if id is not None:
            result = tierRepository.deleteTiers(id)
            return jsonify({"result": result})


class TierGroupsController(Resource):
    def get(self):
        tierGroupRepository = TierGroupRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = tierGroupRepository.getTierGroupbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(tierGroupRepository.getTierGroups())

    def post(self):

        tierGroupRepository = TierGroupRepository()
        data = request.get_json()
        tierGroups = TierGroups(**data)

        tierGroups.isActive = True
        tierGroups.createdAt = func.now()
        tierGroups.updatedAt = func.now()

        result = tierGroupRepository.createTierGroup(tierGroups)
        return jsonify({"result": result})

    def put(self):
        tierGroupRepository = TierGroupRepository()
        data = request.get_json()
        tierGroups = TierGroups(**data)
        tierGroups.updatedAt = func.now()

        result = tierGroupRepository.updateTierGroup(tierGroups)
        return jsonify({"result": result})

    def delete(self):
        tierGroupRepository = TierGroupRepository()
        id = request.args.get("id")
        if id is not None:
            result = tierGroupRepository.deleteTierGroup(id)
            return jsonify({"result": result})
