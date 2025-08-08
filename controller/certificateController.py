from flask import json, jsonify, make_response, request
from flask_restful import Resource
from sqlalchemy import func
from model.CerticatesTemplates.challengeCerficate import ChallengeCerficate
from repositories.Certificates.CerficateRepository import CerficateRepository
from model.Certicates.Cerficate import Cerficate
from repositories.Users.UsersRepository import UsersRepository


class CertificateController(Resource):
    def get(self):
        cerficateRepository = CerficateRepository()
        usersRepository = UsersRepository()
        id = request.args.get("id")
        download = request.args.get("download")
        userId = request.args.get("userId")
        username = request.args.get("username")
        certname = request.args.get("certname")
        seq = request.args.get("seq")
        if download is not None and userId is not None and certname is None:
            user = usersRepository.getUserbyId(userId)
            result = cerficateRepository.getCerficatebyName(
                user.username + "-" + seq + ".pdf"
            )
            response = make_response(result.certificateFile)
            response.headers["Content-Type"] = "application/pdf"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.pdf" % result.certName
            )
            return response
        if download is not None and certname is not None:
            user = usersRepository.getUserbyId(userId)
            result = cerficateRepository.getCerficatebyName(certname)
            response = make_response(result.certificateFile)
            response.headers["Content-Type"] = "application/pdf"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.pdf" % result.certName
            )
            return response
        if username is not None:
            result = cerficateRepository.getCerficatebyUserName(username)
            return jsonify(result)
        
        if id is not None:
            result = cerficateRepository.getCerficatebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))

    def post(self):

        cerficateRepository = CerficateRepository()
        data = request.get_json()
        challengeCerficate = ChallengeCerficate()

        challengeCerficate.certName = data["certName"]
        challengeCerficate.template = data["template"]
        challengeCerficate.isDefault = False
        challengeCerficate.isActive = True

        challengeCerficate.createdAt = func.now()
        challengeCerficate.updatedAt = func.now()

        result = cerficateRepository.createChallengeCerficate(challengeCerficate)
        return jsonify({"message": f"{result}"})

    def put(self):
        cerficateRepository = CerficateRepository()
        data = request.get_json()
        challengeCerficate = ChallengeCerficate()

        challengeCerficate.id = data["id"]
        challengeCerficate.certName = data["certName"]
        challengeCerficate.template = data["template"]
        challengeCerficate.isDefault = data["isDefault"]
        challengeCerficate.isActive = data["isActive"]

        challengeCerficate.updatedBy = data["updatedBy"]
        challengeCerficate.updatedAt = func.now()

        result = cerficateRepository.updateChallengeCerficate(challengeCerficate)
        print(result)
        return jsonify(
            {"message": "ChallengeCerficate updated with id {}".format(data["id"])}
        )

    def delete(self):
        cerficateRepository = CerficateRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = cerficateRepository.deleteChallengeCerficates(id)
            return jsonify(
                {"message": "ChallengeCerficate deleted with id {}".format(id)}
            )
