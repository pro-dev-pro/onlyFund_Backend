from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Smtps.SmtpRepository import SmtpRepository
from model.Smtps.smtpConfig import SmtpConfig


class SmtpConfigController(Resource):
    def get(self):
        smtpRepository = SmtpRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = smtpRepository.getSmtpbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))

        elif id is None:
            return jsonify(smtpRepository.getSmtps())

    def post(self):

        smtpRepository = SmtpRepository()
        data = request.get_json()
        smtpConfig = SmtpConfig(**data)

        smtpConfig.isActive = True

        smtpConfig.createdAt = func.now()
        smtpConfig.updatedAt = func.now()

        result = smtpRepository.createSmtp(smtpConfig)
        return result

    def put(self):
        smtpRepository = SmtpRepository()
        data = request.get_json()
        smtpConfig = SmtpConfig(**data)
        
        smtpConfig.updatedBy = data["updatedBy"]
        smtpConfig.updatedAt = func.now()

        result = smtpRepository.updateSmtp(smtpConfig)
        return result

    def delete(self):
        smtpRepository = SmtpRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = smtpRepository.deleteSmtps(id)
            return result
