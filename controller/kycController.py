import base64
import datetime
from flask import json, jsonify, make_response, request
from flask_restful import Resource
from sqlalchemy import func
from handlers.Encrypt import EncryptUtil
from model.Smtps.smtpConfig import SmtpConfig
from repositories.Kyc.KycRepository import KycRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from repositories.Users.UsersRepository import UsersRepository
from model.Users.users import Users
from model.Kyc.kycs import Kyc
from services.smtp.smtpService import SmtpService


class KycController(Resource):

    def get(self):
        kycRepository = KycRepository()
        usersRepository = UsersRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        wtname = request.args.get("wtname")
        stats = request.args.get("stats")
        view = request.args.get("view")
        front = request.args.get("front")
        bill = request.args.get("bill")
        back = request.args.get("back")
        selfie = request.args.get("selfie")
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")

        if fromdate == "undefined" or todate == "undefined":
            return jsonify("[]")

        if fromdate is not None and todate is not None and wtname is not None:

            result = kycRepository.getKycsFiltered(fromdate, todate)
            return jsonify(result)
        
        if wtname is not None:
            return jsonify(kycRepository.getKycName())
        if stats is not None:
            return jsonify(kycRepository.getKycStats())
        if id is not None and view is not None:
            result = kycRepository.getKycbyId(id)
            user = usersRepository.getUserbyId(result.userId)

            if front is not None:
                response = make_response(result.doc_front)
                response.headers["Content-Type"] = "image/png"
                response.headers["Content-Disposition"] = (
                    "inline; filename=%s.png" % "doc_front.png"
                )
                return response

            if back is not None:
                response = make_response(result.doc_back)
                response.headers["Content-Type"] = "image/png"
                response.headers["Content-Disposition"] = (
                    "inline; filename=%s.png" % "doc_back.png"
                )
                return response

            if selfie is not None:
                response = make_response(result.doc_selfie)
                response.headers["Content-Type"] = "image/png"
                response.headers["Content-Disposition"] = (
                    "inline; filename=%s.png" % "doc_selfie.png"
                )
                return response

            if bill is not None:
                response = make_response(result.doc_bill)
                response.headers["Content-Type"] = "application/pdf"
                response.headers["Content-Disposition"] = (
                    "inline; filename=%s.pdf" % "doc_bill.pdf"
                )
                return response


            delkeys = result.__json__()
            if "doc_front" in delkeys:
                del delkeys["doc_front"]
            if "doc_back" in delkeys:
                del delkeys["doc_back"]
            if "doc_selfie" in delkeys:
                del delkeys["doc_selfie"]
            if "doc_bill" in delkeys:
                del delkeys["doc_bill"]

            delkeys["userName"] = user.given_name + " " + user.family_name
            json_obj_string = json.dumps(delkeys)
            return jsonify(json.loads(json_obj_string))

        elif id is None:
            return jsonify(kycRepository.getKycs())

    def post(self):
        kycRepository = KycRepository()
        kyc = Kyc()
        data = request.get_json()

        kyc.document = data["document"]
        kyc.createdBy = data["createdBy"]
        kyc.updatedBy = data["createdBy"]
        kyc.isRejected = False
        kyc.isAproved = False
        kyc.isActive = True
        kyc.createdAt = func.now()
        kyc.updatedAt = func.now()
        kyc.userId = data["userId"]
        result = kycRepository.createKyc(kyc)

        return result

    def put(self):
        kycRepository = KycRepository()
        usersRepository = UsersRepository()
        smtpRepository = SmtpRepository()
        encryptUtil = EncryptUtil()
        kyc = Kyc()
        id = request.args.get("id")
        aprove = request.args.get("aprove")
        userName= request.args.get("userName")
        reject = request.args.get("reject")
        reason = request.args.get("reason")
        front = request.args.get("front")
        back = request.args.get("back")
        bill = request.args.get("bill")
        selfie = request.args.get("selfie")

        data = request.form
        if front is not None:
            fileKeys = request.files.keys()
            for key in fileKeys:
                if key == "frontId":
                    file = request.files[key]
                    kyc.doc_front = file.stream.read()

            kyc.id = data["id"]
            kyc.updatedBy = data["updatedBy"]
            kyc.updatedAt = func.now()

            result = kycRepository.createdocFrontKyc(kyc)
            return result

        if back is not None:
            fileKeys = request.files.keys()
            for key in fileKeys:

                if key == "backId":
                    file = request.files[key]
                    kyc.doc_back = file.stream.read()
            kyc.id = data["id"]
            kyc.updatedBy = data["updatedBy"]
            kyc.updatedAt = func.now()

            result = kycRepository.createdocBackKyc(kyc)
            return result

        if selfie is not None:
            fileKeys = request.files.keys()
            for key in fileKeys:

                if key == "selfiId":
                    file = request.files[key]
                    kyc.doc_selfie = file.stream.read()

            kyc.id = data["id"]
            kyc.updatedBy = data["updatedBy"]
            kyc.updatedAt = func.now()

            result = kycRepository.createdocSelfieKyc(kyc)
            return result
        
        if bill is not None:
            fileKeys = request.files.keys()
            for key in fileKeys:

                if key == "billId":
                    file = request.files[key]
                    kyc.doc_bill = file.stream.read()

            kyc.id = data["id"]
            kyc.updatedBy = data["updatedBy"]
            kyc.updatedAt = func.now()

            result = kycRepository.createdocBill(kyc)
            return result

        if aprove is not None and id is not None:

            kyc = kycRepository.getKycbyId(id)
            usersRepository.approveKycUsers(kyc.userId, userName=userName)
            user = usersRepository.getUserbyId(kyc.userId)
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            smtpService = SmtpService(
                user.given_name + " " + user.family_name + "- Kyc Notification",
                user.mail,
                None,
                smtpConfig.server,
                smtpConfig.login,
                encryptUtil.decode_base64(smtpConfig.password),
                smtpConfig.port,
            )
            today = datetime.date.today()
            formatted_date = today.strftime("%Y-%m-%d")
            replaceable = [user.given_name + " " + user.family_name, formatted_date]
            body = smtpService.buildBody("kycapprove", replaceable)
            smtpService.send_mail(body)

            return kycRepository.aproveKyc(id)
        if reject is not None and id is not None:
            kyc = kycRepository.getKycbyId(id)
            usersRepository.rejectKycUsers(kyc.userId, userName=userName)
            user = usersRepository.getUserbyId(kyc.userId)
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            smtpService = SmtpService(
                user.given_name + " " + user.family_name + "- Kyc Notification",
                user.mail,
                None,
                smtpConfig.server,
                smtpConfig.login,
                encryptUtil.decode_base64(smtpConfig.password),
                smtpConfig.port,
            )
            today = datetime.date.today()
            formatted_date = today.strftime("%Y-%m-%d")
            replaceable = [
                user.given_name + " " + user.family_name,
                formatted_date,
                reason,
            ]
            body = smtpService.buildBody("kycreject", replaceable)
            smtpService.send_mail(body)
            return kycRepository.rejectKyc(id, reason)
        else:
            data = request.get_json()

            kyc.id = data["id"]
            kyc.document = data["document"]

            doc_front = request.files["doc_front"]
            kyc.doc_front = doc_front.read()

            doc_back = request.files["doc_back"]
            kyc.doc_back = doc_back.read()

            doc_selfie = request.files["doc_selfie"]
            kyc.doc_selfie = doc_selfie.read()

            doc_bill = request.files["doc_bill"]
            kyc.doc_bill = doc_bill.read()

            kyc.isAproved = data["isAproved"]
            kyc.isRejected = data["isRejected"]
            kyc.rejectReason = data["rejectReason"]
            kyc.updatedBy = data["updatedBy"]
            kyc.isActive = data["isActive"]
            kyc.updatedAt = func.now()

            result = kycRepository.updateKyc(kyc)

        return jsonify({"message": "Coupon updated with id {}".format(data["id"])})

    def delete(self):
        kycRepository = KycRepository()
        kyc = Kyc()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = kycRepository.deleteKycs(id)
            return jsonify({"message": "Coupon deleted with id {}".format(id)})


def render_picture(data):
    render_pic = base64.b64encode(data).decode("ascii")
    return render_pic
