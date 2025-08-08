# mtAccountContmtAccountler.py
import json
from flask import request, jsonify
from flask_restful import Resource
from sqlalchemy import func
from entities.MtAccounts.MtUserModel import MtUserModel
from entities.Users.userModel import UserModel
from model.MtAccounts.mtAccounts import MtAccounts
from repositories.MtAccounts.MtAccountRepository import MtAccountRepository
from services.metatrader.metatraderapiService import MetatraderApiService

class MtAccountController(Resource):

    def get(self):
        mtAccountRepository = MtAccountRepository()
        id = request.args.get("id")
        username = request.args.get("username")
        credentials = request.args.get("credentials")
        # if requires_scope("read:admin"):
        if id is not None:
            result = mtAccountRepository.getMtAccountbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if username is not None and credentials is not None:

            result = mtAccountRepository.getMtAccountbyUsername(username)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))

        elif id is None:
            return jsonify(mtAccountRepository.getMtAccounts())

    def post(self):

        condition = request.args.get("condition")
        brokerId = request.args.get("brokerId")
        data = request.get_json()
        if condition == "MT":
            metatraderApiService = MetatraderApiService()
            userAdd = MtUserModel(**data)
            return metatraderApiService.userAdd(userAdd, brokerId)
        else:
            mtAccountRepository = MtAccountRepository()
            data = request.get_json()
            mtAccount = MtAccounts()

            mtAccount.group = data["group"]
            mtAccount.login = data["login"]
            mtAccount.levarage = data["levarage"]
            mtAccount.initial_balance = data["initial_balance"]

            mtAccount.userId = data["userId"]
            mtAccount.mtAccountStatusId = data["mtAccountStatusId"]
            mtAccount.mtAccountTypeId = data["mtAccountTypeId"]

            mtAccount.updatedBy = data["createdBy"]
            mtAccount.createdBy = data["createdBy"]
            mtAccount.createdAt = func.now()
            mtAccount.updatedAt = func.now()
            mtAccount.isActive = data["isActive"]

            result = mtAccountRepository.createRol(mtAccount)
            return jsonify({"message": f"{result}"})

    def put(self):
        condition = request.args.get("condition")
        brokerId = request.args.get("brokerId")
        data = request.get_json()
        if condition == "MT":
            metatraderApiService = MetatraderApiService()
            userAdd = MtUserModel(**data)
            return metatraderApiService.userUpdate(userAdd, brokerId)
        else:
            mtAccountRepository = MtAccountRepository()
            data = request.get_json()
            mtAccount = MtAccounts()

            mtAccount.group = data["group"]
            mtAccount.levarage = data["levarage"]

            mtAccount.userId = data["userId"]
            mtAccount.mtAccountStatusId = data["mtAccountStatusId"]
            mtAccount.mtAccountTypeId = data["mtAccountTypeId"]

            mtAccount.updatedBy = data["updatedBy"]
            mtAccount.id = data["id"]
            mtAccount.isActive = data["isActive"]

            result = mtAccountRepository.updateMtAccount(mtAccount)
            print(result)
            return jsonify(
                {"message": "User updated with name {}".format(data["mtAccount_name"])}
            )

    def patch(self):
        condition = request.args.get("condition")
        login = request.args.get("login")
        brokerId = request.args.get("brokerId")
        single: bool = request.args.get("single")
        all: bool = request.args.get("all")
        expert: bool = request.args.get("expert")
        trailing: bool = request.args.get("trailing")
        balance = request.args.get("balance")
        metatraderApiService = MetatraderApiService()
        if condition == "disable":
            return metatraderApiService.disbleAccount(login, brokerId)
        if condition == "enable":
            return metatraderApiService.enableAccount(
                int(login), all, single, expert, trailing, brokerId
            )
        if condition == "addBalance":
            return metatraderApiService.addBalance(login, balance, brokerId)

    def delete(self):
        mtAccountRepository = MtAccountRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = mtAccountRepository.deleteMtAccounts(id)
            return jsonify({"message": "User deleted with id {}".format(id)})
