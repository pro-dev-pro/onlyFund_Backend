from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Permissions.PermissionsRepository import PermissionsRepository
from model.Permissions.permissions import Permissions


class PermissionsController(Resource):
    def get(self):
        permissionsRepository = PermissionsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = permissionsRepository.getPermissionsbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(permissionsRepository.getPermissionss())

    def post(self):

        permissionsRepository = PermissionsRepository()
        data = request.get_json()
        permissions = Permissions()

        permissions.permision_name = data['permision_name']
        permissions.createdBy = data['createdBy']
        permissions.updatedBy = data['updatedBy']
        permissions.id = data['id']
        permissions.isActive = data['isActive']
        permissions.createdAt = func.now()
        permissions.updatedAt = func.now()
        permissions.rolId = data['rolId']

        result = permissionsRepository.createPermission(permissions)
        return jsonify({"message": f'{result}'})

    def put(self):
        permissionsRepository = PermissionsRepository()
        data = request.get_json()
        permissions = Permissions()

        permissions.permision_name = data['permision_name']
        permissions.updatedBy = data['updatedBy']
        permissions.id = data['id']
        permissions.isActive = data['isActive']
        permissions.updatedAt = func.now()
        permissions.rolId = data['rolId']

        result = permissionsRepository.updatePermission(permissions)
        print(result)
        return jsonify({"message": "Permissions updated with id {}".format(data["id"])})

    def delete(self):
        permissionsRepository = PermissionsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = permissionsRepository.deletePermissions(id)
            return jsonify({"message": "Permissions deleted with id {}".format(id)})
