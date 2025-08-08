from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Affiliates.MultiLevelRepository import MultiLevelRepository
from model.Affiliates.MultiLevel import MultiLevel
from model.Affiliates.UniLevel import UniLevel


class MultiLevelController(Resource):
    def get(self):
        multiLevelRepository = MultiLevelRepository()
        id = request.args.get("id")
        ref = request.args.get("ref")
        uni = request.args.get("uni")
        group = request.args.get("group")
        name = request.args.get("name")
        uniName = request.args.get("uniName")
        multiName = request.args.get("multiName")
        view = request.args.get("view")
        if uniName is not None and view is not None:
            return jsonify(multiLevelRepository.getUniLevelbyName(uniName))
        if multiName is not None and view is not None:
            return jsonify(multiLevelRepository.getMultiLevelbyName(multiName))
        if group is not None and name is not None:
            return jsonify(multiLevelRepository.getMultiLevelbyGroupName(group, name))
        if uni is not None and id is None:
            return jsonify(multiLevelRepository.getUniLevels())
        if uni is not None and id is not None:
            result = multiLevelRepository.getUniLevelbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is not None:
            result = multiLevelRepository.getMultiLevelbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is None and ref is not None:
            return jsonify(multiLevelRepository.getMultiLevelbyUsername(ref))
        elif id is None:
            return jsonify(multiLevelRepository.getMultiLevels())

    def post(self):
        multiLevelRepository = MultiLevelRepository()

        selectcom = request.args.get("selectcom")
        group = request.args.get("group")
        name = request.args.get("name")
        userId = request.args.get("userId")
        uni = request.args.get("uni")

        if (
            uni is not None
            and name is not None
            and group is not None
            and userId is not None
            and selectcom is not None
        ):
            return jsonify(
                multiLevelRepository.updateUserUniConfirminS(name, group, userId)
            )
        if (
            name is not None
            and group is not None
            and userId is not None
            and selectcom is not None
        ):
            return jsonify(
                multiLevelRepository.updateUserConfirminS(name, group, userId)
            )

        if uni is not None:
            data = request.get_json()
            unilevel = UniLevel(**data)
            unilevel.createdAt = func.now()
            unilevel.updatedAt = func.now()
            unilevel.isActive = True

            result = multiLevelRepository.createUniLevel(unilevel)
            return jsonify({"result": result})
        data = request.get_json()
        count = 0
        for mul in data:
            multiLevel = MultiLevel(**mul)
            multiLevel.createdAt = func.now()
            multiLevel.updatedAt = func.now()
            multiLevel.isActive = True
            del multiLevel.id
            result = multiLevelRepository.createMultiLevel(multiLevel)
            if result == True:
                count += 1
        if count > 0:
            return jsonify({"result": result})
        return False

    def put(self):

        multiLevelRepository = MultiLevelRepository()
        data = request.get_json()
        uni = request.args.get("uni")

        if uni is not None:
            del data["groupname"]
            unilevel = UniLevel(**data)
            unilevel.updatedAt = func.now()
            unilevel.isActive = True
            result = multiLevelRepository.updateUniLevel(unilevel)
            return jsonify({"result": result})

        count = 0
        for mul in data:
            multiLevel = MultiLevel(**mul)
            multiLevel.createdAt = func.now()
            multiLevel.updatedAt = func.now()
            multiLevel.isActive = True

            result = multiLevelRepository.updateMultiLevel(multiLevel)
            if result == True:
                count += 1
        if count > 0:
            return jsonify({"result": result})
        return False

    def delete(self):
        multiLevelRepository = MultiLevelRepository()

        uni = request.args.get("uni")
        id = request.args.get("id")
        group = request.args.get("group")
        name = request.args.get("name")
        if group is not None and name is not None:
            result = multiLevelRepository.deleteMultiLevelsAll(group, name)
            return jsonify({"result": result})
        if uni is not None:
            id = request.args.get("id")
            result = multiLevelRepository.deleteUniLevels(id)
            return jsonify({"result": result})

        # if requires_scope("read:admin"):
        if id is not None:
            result = multiLevelRepository.deleteMultiLevels(id)
            return jsonify({"result": result})
