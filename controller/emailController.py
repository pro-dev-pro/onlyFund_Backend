from flask import json, jsonify, request
from flask_restful import Resource
from handlers.Encrypt import EncryptUtil
from repositories.Smtps.SmtpRepository import SmtpRepository
from model.Smtps.smtpConfig import SmtpConfig
from services.smtp.smtpService import SmtpService


class EmailController(Resource):

    def post(self):

        data = request.get_json()
        encrypt = EncryptUtil()
        smtpRepository = SmtpRepository()
        data = request.get_json()
        smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()

        params = []

        smtpService = SmtpService(
            data["subject"],
            data["recipients"],
            data["cc"],
            smtpConfig.server,
            smtpConfig.login,
            encrypt.decode_base64(smtpConfig.password),
            smtpConfig.port,
        )

        template = request.args.get("template")
        if template == "welcome":
            params.append(data["server"])
            params.append(data["login"])
            params.append(data["password"])
        if template == "invoice":
            params.append(data["cia"])
            params.append(data["orderid"])
            params.append(data["date"])
            params.append(data["clientname"])
            params.append(data["clienemail"])
            params.append(data["item"])
            params.append(data["qty"])
            params.append(data["ammount"])
            params.append(data["sub"])
            params.append(data["tax"])
            params.append(data["total"])
        if template == "disable":
            params.append(data["username"])
            params.append(data["razon"])
        if template == "challege":
            params.append(data["username"])
            params.append(data["challengeName"])
        if template == "request":
            params.append(data["ticket"])
            params.append(data["username"])
            params.append(data["subject"])
        if template == "announcement":
            params.append(data["username"])
            params.append(data["data"])

        body = smtpService.buildBody(template, params)
        result = smtpService.send_mail(body)

        return jsonify({"message": f"{result}"})
