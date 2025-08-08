# mtGroupController.py
import json
from flask import jsonify, request
from flask_restful import Resource
from services.metatrader.metatraderapiService import MetatraderApiService


class MtGroupController(Resource):

    def get(self):
        metatraderApiService = MetatraderApiService()
        response = metatraderApiService.getGroups(str(request.args.get("brokerId")),str(request.args.get("platform")))
        json_obj_string = json.dumps(response)
        result = json.loads(json_obj_string)
        return jsonify(result)
