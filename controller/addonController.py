from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from model.Users.users import Users
from model.Orders.addons import Addons
from repositories.Orders.AddonsRepository import AddonsRepository


class AddonController(Resource):
    def get(self):
        addonsRepository = AddonsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = addonsRepository.getAddonById(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(addonsRepository.getAddons())

    def post(self):

        addonsRepository = AddonsRepository()
        data = request.get_json()
        addons = Addons()
        addons.name = data['name']
        addons.description = data['description']
        addons.priceRateId = data['priceRateId']
        addons.amount = data['amount']
        addons.priceType = data['priceType']
        addons.createdBy = data['createdBy']
        addons.updatedBy = data['createdBy']
        addons.isActive = True
        addons.createdAt = func.now()
        addons.updatedAt = func.now()
        result = addonsRepository.createAddon(addons)
        return jsonify({"message": f'{result}'})

    def put(self):
        addonsRepository = AddonsRepository()
        data = request.get_json()
        addons = Addons()

        addons.id = data['id']
        addons.name = data['name']
        addons.description = data['description']
        addons.priceRateId = data['priceRateId']
        addons.amount = data['amount']
        addons.priceType = data['priceType']
        addons.updatedBy = data['updatedBy']
        addons.isActive = data['isActive']
        addons.updatedAt = func.now()
        result = addonsRepository.updateAddon(addons)
        print(result)
        return jsonify({"message": "Addons updated with id {}".format(data["id"])})

    def delete(self):
        addonsRepository = AddonsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = addonsRepository.deleteAddons(id)
            return jsonify({"message": "Addons deleted with id {}".format(id)})
