from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Setting.SettingRepository import SettingRepository
from model.Setting.setting import Settings


class SettingController(Resource):
    def get(self):
        settingRepository = SettingRepository()
        id = request.args.get("id")
        prop = request.args.get("prop")
        # if requires_scope("read:admin"):
        if prop is not None:
            result = settingRepository.getSettingsbyProperty(prop)
            return jsonify(result)
        if id is not None:
            result = settingRepository.getSettingbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))

        elif id is None:
            return jsonify(settingRepository.getSettings())

    def post(self):

        settingRepository = SettingRepository()
        data = request.get_json()
        settings = Settings(**data)
        settings.isActive = True
        settings.createdAt = func.now()
        settings.updatedAt = func.now()
        result = settingRepository.createSetting(settings)
        return result

    def put(self):
        settingRepository = SettingRepository()
        data = request.get_json()
        settings = Settings()

        settings = Settings(**data)
        settings.updatedAt = func.now()
        result = settingRepository.updateSetting(settings)
        return jsonify({"message": "Settings updated with id {}".format(data["id"])})

    def delete(self):
        settingRepository = SettingRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = settingRepository.deleteSetting(id)
            return result
