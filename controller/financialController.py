from datetime import datetime
from flask import json, jsonify, request
from flask_restful import Resource
from repositories.Financial.StatRepository import StatRepository


class FinancialController(Resource):
    def get(self):

        statRepository = StatRepository()
        startDate = request.args.get("startDate")
        endDate = request.args.get("endDate")
        date_format = "%m/%d/%Y"
        if startDate == "null":
            startDate = None
        if endDate == "null":
            endDate = None

        if startDate == None and endDate == None:
            result = statRepository.getFinancialStats(None, None)
            return jsonify(result)
        if startDate == None:
            result = statRepository.getFinancialStats(
                None, datetime.strptime(endDate, date_format)
            )
            return jsonify(result)
        if endDate == None:
            result = statRepository.getFinancialStats(
                datetime.strptime(startDate, date_format), None
            )
            return jsonify(result)
        else:
            result = statRepository.getFinancialStats(
                datetime.strptime(startDate, date_format),
                datetime.strptime(endDate, date_format),
            )
            return jsonify(result)
