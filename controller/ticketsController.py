from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func

from handlers.Encrypt import EncryptUtil
from model.Smtps.smtpConfig import SmtpConfig
from model.Tickets.ticketDetail import TicketDetail
from repositories.Setting.SettingRepository import SettingRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from repositories.Tickets.TicketsRepository import TicketsRepository
from model.Tickets.tickets import Tickets
from services.smtp.smtpService import SmtpService


class TicketsController(Resource):
    def get(self):
        ticketsRepository = TicketsRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        stat = request.args.get("stat")
        dash = request.args.get("dash")
        username = request.args.get("username")
        details = request.args.get("details")
        # if requires_scope("read:admin"):
        if details is not None:
            return jsonify(ticketsRepository.getTicketDetails(id))
        if dash is not None:
            json_obj_string = json.dumps(ticketsRepository.getTicketStat(username))
            result = json.loads(json_obj_string)
            return jsonify(result)
        if stat is not None:
            return jsonify(ticketsRepository.getOpenTickets())
        if id is not None:
            result = ticketsRepository.getTicketbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(ticketsRepository.getTickets())

    def post(self):
        settingRepository = SettingRepository()
        ticketsRepository = TicketsRepository()
        smtpRepository = SmtpRepository()
        encrypt = EncryptUtil()
        data = request.get_json()
        tickets = Tickets(**data)
        tickets.isActive = True
        tickets.createdAt = func.now()
        tickets.updatedAt = func.now()
        result = ticketsRepository.createTicket(tickets)
        supportmail = (
            "ronylasso@gmail.com"  # settingRepository.getSettingbyModule('ticket')
        )
        """ smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
        smtpService = SmtpService(
            "Ticket #"+str(result.ticketSeq)+" - "+tickets.subject,
            supportmail.value,
            None,
            smtpConfig.server,
            smtpConfig.login,
            encrypt.decode_base64(smtpConfig.password),
            smtpConfig.port,
        )

        replaceable = [
                    result.createdBy,
                    tickets.details
                ]
        body = smtpService.buildBody("ticket", replaceable)
        smtpService.send_mail(body) """
        return result.id

    def put(self):
        ticketsRepository = TicketsRepository()
        assign = request.args.get("assign")
        userId = request.args.get("userId")
        ticketId = request.args.get("ticketId")
        evidence = request.args.get("evidence")
        if evidence is not None:
            data = request.form
            ticketsDetails = TicketDetail()
            fileKeys = request.files.keys()
            for key in fileKeys:
                if key == "evidence":
                    file = request.files[key]
                    ticketsDetails.evidence = file.stream.read()

            ticketsDetails.entry = data["entry"]
            ticketsDetails.ticketId = data["id"]
            ticketsDetails.updatedBy = data["updatedBy"]
            ticketsDetails.createdBy = data["updatedBy"]
            ticketsDetails.updatedAt = func.now()
            ticketsDetails.createdAt = func.now()

            result = ticketsRepository.createEvidenceTicket(ticketsDetails)
            return result
        if assign is not None:
            return ticketsRepository.assignTicket(ticketId, userId)
        else:
            data = request.get_json()
            tickets = Tickets()
            tickets.subject = data["subject"]
            tickets.details = data["details"]
            tickets.updatedBy = data["updatedBy"]
            tickets.id = data["id"]
            tickets.isActive = data["isActive"]
            tickets.updatedAt = func.now()
            tickets.userId = data["userId"]
            tickets.ticketStatusId = data["ticketStatusId"]
            tickets.ticketTypeId = data["ticketTypeId"]

            result = ticketsRepository.updateTicket(tickets)
            print(result)
            return jsonify({"message": "Tickets updated with id {}".format(data["id"])})

    def delete(self):
        ticketsRepository = TicketsRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = ticketsRepository.deleteTickets(id)
            return jsonify({"message": "Transactions deleted with id {}".format(id)})
