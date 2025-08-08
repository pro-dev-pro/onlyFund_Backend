from flask import json, jsonify, make_response, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.CertificateTemplate.ChallengeCerficateRepository import (
    ChallengeCerficateRepository,
)
from model.CerticatesTemplates.challengeCerficate import ChallengeCerficate


class ChallengeCerficateController(Resource):
    def get(self):
        challengeCerficateRepository = ChallengeCerficateRepository()
        id = request.args.get("id")
        name = request.args.get("name")
        template = request.args.get("template")
        # if requires_scope("read:admin"):
        if id is not None and template is not None:
            result = challengeCerficateRepository.getChallengeCerficatebyId(id)

            file = open("template.html", "w")
            file.write(result.template)
            file.close()

            with open("template.html", "r") as f:
                contents = f.read()

            response = make_response(contents)
            response.headers["Content-Type"] = "text/html"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.html" % "template"
            )

            return response
        if id is not None:
            result = challengeCerficateRepository.getChallengeCerficatebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if name is not None:
            result = challengeCerficateRepository.getChallengeCerficatebyName(name)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        
        elif id is None:
            return jsonify(challengeCerficateRepository.getChallengeCerficates())

    def post(self):

        challengeCerficateRepository = ChallengeCerficateRepository()
        data = request.get_json()
        challengeCerficate = ChallengeCerficate(**data)
        challengeCerficate.isDefault = False
        challengeCerficate.isActive = True
        

        challengeCerficate.createdAt = func.now()
        challengeCerficate.updatedAt = func.now()

        result = challengeCerficateRepository.createChallengeCerficate(
            challengeCerficate
        )
        json_obj_string = json.dumps(result.__json__())
        return jsonify(json.loads(json_obj_string))

    def put(self):
        challengeCerficateRepository = ChallengeCerficateRepository()

        template = request.args.get("template")
        if template is not None:
            data = request.form
            templateFile = request.files["template"]
            id = data["id"]

            result = challengeCerficateRepository.getChallengeCerficatebyId(id)
            result.template = templateFile.read()
            result = challengeCerficateRepository.updateChallengeCerficate(result)
            return True

        else:

            data = request.get_json()
            challengeCerficate = ChallengeCerficate(**data)
            challengeCerficate.isActive = data["isActive"]
            challengeCerficate.updatedBy = data["updatedBy"]
            challengeCerficate.updatedAt = func.now()

            result = challengeCerficateRepository.updateChallengeCerficate(challengeCerficate)
            return result

    def delete(self):
        challengeCerficateRepository = ChallengeCerficateRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = challengeCerficateRepository.deleteChallengeCerficates(id)
            return result
