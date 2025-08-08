# rolController.py
import json
from flask import request, jsonify
from flask_restful import Resource
from sqlalchemy import func
from model.Rols.rols import Rols
from repositories.Rols.RolsRepository import RolsRepository


class RolController(Resource):

    def get(self):
        rolRepository = RolsRepository()
        id = request.args.get('id')
        userId = request.args.get('userId')
        # if requires_scope("read:admin"):
        if userId is not None:
            result = rolRepository.getRolbyUserId(userId)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is not None:
            result = rolRepository.getRolbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(rolRepository.getRol())

    def post(self):
        rolRepository = RolsRepository()
        data = request.get_json()
        rol = Rols()
        rol.rol_name = data['rol_name']
        rol.updatedBy = data['createdBy']
        rol.createdBy = data['createdBy']
        rol.createdAt = func.now()
        rol.updatedAt = func.now()
        rol.isActive = data['isActive']
        result = rolRepository.createRol(rol)
        return jsonify({"message": f'{result}'})

    def put(self):
        rolRepository = RolsRepository()
        data = request.get_json()
        rol = Rols()
        rol.rol_name = data['rol_name']
        rol.updatedBy = 'system'
        rol.id = data['id']
        rol.isActive = data['isActive']
        result = rolRepository.updateRol(rol)
        print(result)
        return jsonify({"message": "User updated with name {}".format(data["rol_name"])})

    def delete(self):
        rolRepository = RolsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = rolRepository.deleteRol(id)
            return jsonify({"message": "User deleted with id {}".format(id)})
