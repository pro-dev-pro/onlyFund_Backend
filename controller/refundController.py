import base64
import pdfkit
from datetime import datetime
import io
from flask import json, jsonify, render_template, request
from flask_restful import Resource
from model.Certicates.Cerficate import Cerficate
import qrcode
from sqlalchemy import func
from handlers.Encrypt import EncryptUtil
from model.Smtps.smtpConfig import SmtpConfig
from repositories.Certificates.CerficateRepository import CerficateRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from repositories.Users.UsersRepository import UsersRepository
from model.Withdrawal.refund import Refund
from repositories.Withdrawals.RefundsRepository import RefundsRepository
from services.smtp.smtpService import SmtpService


class RefundController(Resource):
    def get(self):
        refundsRepository = RefundsRepository()
        id = request.args.get("id")
        stat = request.args.get("stat")
        stats = request.args.get("stats")
        wtname = request.args.get("wtname")
        username = request.args.get("username")
        if id is not None and wtname is not None:
            result = refundsRepository.getRefundsNameById(id)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))
        if wtname is not None and username is not None:
            return jsonify(refundsRepository.getRefundsNameUser(username))
        if wtname is not None:
            return jsonify(refundsRepository.getRefundsName())
        if stats is not None and username is not None:
            return jsonify(refundsRepository.getRefundsStatsUser(username))
        if stats is not None:
            return jsonify(refundsRepository.getRefundsStats())
        if stat is not None:
            result = refundsRepository.getRefundsStat()
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))
        if id is not None:
            result = refundsRepository.getOrderById(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(refundsRepository.getRefunds())

    def post(self):

        refundsRepository = RefundsRepository()
        data = request.get_json()
        refunds = Refund(**data)
        refunds.withdrawalStatus = 0
        refunds.isAproved = False
        refunds.isRejected = False
        refunds.isActive = True
        refunds.requestedAt = func.now()
        refunds.updatedBy = refunds.createdBy
        refunds.createdAt = func.now()
        refunds.updatedAt = func.now()
        result = refundsRepository.createRefunds(refunds)
        return result

    def put(self):
        refundsRepository = RefundsRepository()
        smtpRepository = SmtpRepository()
        usersRepository = UsersRepository()
        cerficateRepository = CerficateRepository()
        encryptUtil = EncryptUtil()

        data = request.get_json()
        refunds = Refund()

        if data["cryptoHash"] is not None:
            key_to_remove = "username"
            withdrawal: Refund = json.loads(data["withdrawal"])
            if key_to_remove in withdrawal:
                del withdrawal[key_to_remove]

            refunds = Refund(**withdrawal)

            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_H,
                box_size=10,
                border=4,
            )
            qr.add_data(str(data["cryptoHash"]))
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            buffer = io.BytesIO()
            img.save(buffer)
            qr_code = "data:image/png;base64," + base64.b64encode(
                buffer.getvalue()
            ).decode("utf-8")

            user = usersRepository.getUserbyId(refunds.userId)
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()

            if str(refunds.razon) == "com":
                usersRepository.resetComission(user.id)
            if str(refunds.razon) == "trades":
                usersRepository.resetEarned(user.id)

            smtpService = SmtpService(
                "Withdrawal Certificate",
                user.mail,
                None,
                smtpConfig.server,
                smtpConfig.login,
                encryptUtil.decode_base64(smtpConfig.password),
                smtpConfig.port,
            )
            replaceable = [
                qr_code,
                user.given_name + " " + user.family_name,
                refunds.total,
                datetime.now().strftime("%Y-%m-%d"),
            ]
            body = smtpService.buildAttach("refunds", replaceable)
            options = {
                "orientation": "landscape",
                "page-size": "A4",
                "margin-top": "0mm",
                "margin-right": "0mm",
                "margin-bottom": "0mm",
                "margin-left": "0mm",
            }
            #wkhtml_path = pdfkit.configuration(wkhtmltopdf = "C:/Program Files/wkhtmltopdf/bin/wkhtmltopdf.exe")
            #configuration = wkhtml_path,
            pdf = pdfkit.from_string(
                
                input=body,
                options=options,
            )
            certificate = Cerficate()
            certificate.certificateFile = pdf
            certificate.certificateType = 0
            certificate.certName = user.username + "-withdrawal.pdf"
            certificate.userId = user.id
            certificate.createdBy = "system"
            certificate.updatedBy = "system"
            certificate.createdAt = func.now()
            certificate.updatedAt = func.now()
            certificate.isActive = True
            cerficateRepository.createCerficate(certificate)

            smtpService.send_mail_withAttch(body, pdf)

        else:
            refunds = Refund(**data)

        refunds.updatedAt = func.now()

        refundsRepository.updateRefunds(refunds)
        return True

    def delete(self):
        refundsRepository = RefundsRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = refundsRepository.deleteRefunds(id)
            return jsonify({"message": "Refund deleted with id {}".format(id)})
