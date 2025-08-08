from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from model.Logs.logHandler import LogHandler
from repositories.Logs.LogsRepository import LogsRepository


class LogHandlerController(Resource):
    def get(self):
        logHandlerRepository = LogsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = logHandlerRepository.getLogHandlerbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(logHandlerRepository.getLogHandler())

    def post(self):

        logHandlerRepository = LogsRepository()
        data = request.get_json()
        logHandler = LogHandler()

        logHandler.code = data['code']
        logHandler.message = data['message']
        logHandler.exception = data['exception']
        logHandler.createdBy = data['createdBy']
        logHandler.updatedBy = data['createdBy']
        logHandler.createdAt = func.now()
        logHandler.updatedAt = func.now()
        logHandler.isActive = data['isActive']

        result = logHandlerRepository.createLogHandler(logHandler)
        return jsonify({"message": f'{result}'})

    def put(self):
        logHandlerRepository = LogsRepository()
        data = request.get_json()
        logHandler = LogHandler()

        logHandler.code = data['code']
        logHandler.message = data['message']
        logHandler.exception = data['exception']
        logHandler.updatedBy = data['updatedBy']
        logHandler.id = data['id']
        logHandler.isActive = data['isActive']
        logHandler.updatedAt = func.now()

        result = logHandlerRepository.updateLogHandler(logHandler)
        print(result)
        return jsonify({"message": "LogHandler updated with code {}".format(data["code"])})

    def delete(self):
        logHandlerRepository = LogsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = logHandlerRepository.deleteLogHandler(id)
            return jsonify({"message": "LogHandler deleted with id {}".format(id)})
