import codecs
from io import BytesIO, StringIO
from flask import json, jsonify, make_response, request, send_file
from flask_restful import Resource
from sqlalchemy import func
from model.Smtps.smtpConfig import SmtpConfig
from repositories.EmailTemplate.EmailTemplateRepository import EmailTemplateRepository
from repositories.Smtps.SmtpRepository import SmtpRepository
from services.metatrader.metatraderapiService import MetatraderApiService
from model.EmailTemplates.emailTemplate import EmailTemplate
from services.smtp.smtpService import SmtpService
from handlers.Encrypt import EncryptUtil


class EmailTemplateController(Resource):
    def get(self):
        emailTemplateRepository = EmailTemplateRepository()
        id = request.args.get("id")
        
        template = request.args.get("template")
        # if requires_scope("read:admin"):
        if id is not  None and template is not None:
            result = emailTemplateRepository.getEmailTemplatebyId(id)
            
            file = open('template.html','w')
            file.write(result.template)
            file.close()

            with open('template.html', 'r') as f:
                contents = f.read()

            response = make_response(contents)
            response.headers["Content-Type"] = "text/html"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.html" % "template"
            )
            
            return response

        if id is not None:
            result = emailTemplateRepository.getEmailTemplatebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(emailTemplateRepository.getEmailTemplates())

    def post(self):

        emailTemplateRepository = EmailTemplateRepository()
        data = request.get_json()
        test = request.args.get("test")
        id = request.args.get("id")
        email = request.args.get("email")
        emailTemplate = EmailTemplate(**data)
        if test is not None and email is not None:
            smtpRepository = SmtpRepository()
            encryptUtil = EncryptUtil()
            smtpConfig: SmtpConfig = smtpRepository.getSmtpbyDefault()
            body= emailTemplateRepository.getEmailTemplatebyId(id)
            smtpService = SmtpService(
                "Test template",
                email,
                None,
                smtpConfig.server,
                smtpConfig.login,
                encryptUtil.decode_base64(smtpConfig.password),
                smtpConfig.port,
            )
            smtpService.send_mail(body.template)
        emailTemplate.isActive = True
        emailTemplate.createdBy = "system"
        emailTemplate.updatedBy = "system"
        emailTemplate.createdAt = func.now()
        emailTemplate.updatedAt = func.now()

        result = emailTemplateRepository.createEmailTemplate(emailTemplate)
        json_obj_string = json.dumps(result.__json__())
        return jsonify(json.loads(json_obj_string))

    def put(self):
        emailTemplateRepository = EmailTemplateRepository()
        template = request.args.get("template")
        if template is not None:
            data = request.form
            templateFile = request.files["template"]
            id = data["id"]
            
            result = emailTemplateRepository.getEmailTemplatebyId(id)
            result.template = templateFile.read()
            result =emailTemplateRepository.updateEmailTemplate(result)
            return True
            
        else:
            
            data = request.get_json()
            emailTemplate = EmailTemplate(**data)
            emailTemplate.isActive = data["isActive"]
            emailTemplate.updatedBy = data["updatedBy"]
            emailTemplate.updatedAt = func.now()

            result = emailTemplateRepository.updateEmailTemplate(emailTemplate)
            return result

    def delete(self):
        emailTemplateRepository = EmailTemplateRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = emailTemplateRepository.deleteEmailTemplates(id)
            return result
