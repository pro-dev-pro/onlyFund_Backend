from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Brokers.BrokerRepository import BrokerRepository
from services.metatrader.metatraderapiService import MetatraderApiService
from model.Brokers.mtBroker import MtBroker


class BrokerController(Resource):
    def get(self):
        brokerRepository = BrokerRepository()
        id = request.args.get("id")
        
        # if requires_scope("read:admin"):
        if id is not None:
            result = brokerRepository.getBrokerbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(brokerRepository.getBrokers())
        

    def post(self):

        brokerRepository = BrokerRepository()
        data = request.get_json()
        mtBroker = MtBroker(**data)

        mtBroker.isDefault = False
        mtBroker.isActive = True
        mtBroker.createdBy='system'
        mtBroker.updatedBy='system'
        mtBroker.createdAt = func.now()
        mtBroker.updatedAt = func.now()

        result = brokerRepository.createBroker(mtBroker)
        return jsonify({"message": f"{result}"})

    def put(self):
        brokerRepository = BrokerRepository()
        data = request.get_json()
        mtBroker = MtBroker(**data)

        mtBroker.updatedBy = data["updatedBy"]
        mtBroker.updatedAt = func.now()

        result = brokerRepository.updateBroker(mtBroker)
        return jsonify({"message": f"{result}"})

    def delete(self):
        brokerRepository = BrokerRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = brokerRepository.deleteBrokers(id)
            return jsonify({"message": "MtBroker deleted with id {}".format(id)})