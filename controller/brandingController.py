import os
from flask import json, jsonify, make_response, request
from flask_restful import Resource
from sqlalchemy import func
from PIL import Image
from model.Branding.branding import Branding
from repositories.Branding.BrandingRepository import BrandingRepository


class BrandingController(Resource):
    def get(self):
        brandingRepository = BrandingRepository()
        id = request.args.get("id")
        brandingname = request.args.get("brandingname")
        logo = request.args.get("logo")
        signin = request.args.get("signin")
        signup = request.args.get("signup")
        reset = request.args.get("reset")
        buybanner = request.args.get("buybanner")
        advertisementbanner = request.args.get("advertisementbanner")

        # if requires_scope("read:admin"):
        if brandingname is not None:
            result = brandingRepository.getBrandingDefault()
            return result.brandingName
        if logo is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.appLogo)
            response.headers["Content-Type"] = "application/svg+xml"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.svg" % "appLogo"
            )
            return response
        if signin is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.signInBck)
            response.headers["Content-Type"] = "image/png"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.png" % "signin"
            )
            return response
        if signup is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.signUpBck)
            response.headers["Content-Type"] = "image/png"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.png" % "signup"
            )
            return response
        if reset is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.resetBck)
            response.headers["Content-Type"] = "image/png"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.png" % "reset"
            )
            return response
        if buybanner is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.buyBannerBck)
            response.headers["Content-Type"] = "image/png"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.png" % "buybanner"
            )
            return response
        if advertisementbanner is not None:
            result = brandingRepository.getBrandingDefault()
            response = make_response(result.advertisementBannerBck)
            response.headers["Content-Type"] = "image/png"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.png" % "advertisement"
            )
            return response
        if id is not None:
            result = brandingRepository.getBrandingbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            result = brandingRepository.getBrandings()
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))

    def post(self):

        brandingRepository = BrandingRepository()
        branding = Branding()
        data = request.form

        branding.createdBy = data["createdBy"]
        branding.brandingName = data["brandingName"]

        branding.isActive = True
        branding.updatedBy = data["createdBy"]
        branding.createdAt = func.now()
        branding.updatedAt = func.now()

        result = brandingRepository.createBranding(branding)
        return result

    def put(self):
        brandingRepository = BrandingRepository()
        branding = Branding()
        logo = request.args.get("logo")
        signin = request.args.get("signin")
        signup = request.args.get("signup")
        reset = request.args.get("reset")
        buybanner = request.args.get("buybanner")
        advertisementbanner = request.args.get("advertisementbanner")
        data = request.form

        fileKeys = request.files.keys()
        for key in fileKeys:
            if key == "logo":
                file = request.files[key]
                branding.appLogo = file.stream.read()
            if key == "signin":
                file = request.files[key]
                branding.signInBck = file.stream.read()
            if key == "signup":
                file = request.files[key]
                branding.signUpBck = file.stream.read()
            if key == "reset":
                file = request.files[key]
                branding.resetBck = file.stream.read()
            if key == "buybanner":
                file = request.files[key]
                branding.buyBannerBck = file.stream.read()
            if key == "advertisementbanner":
                file = request.files[key]
                branding.advertisementBannerBck = file.stream.read()

        branding.id = data["id"]
        branding.updatedBy = data["updatedBy"]
        branding.updatedAt = func.now()

        result = brandingRepository.updateBranding(branding, key)
        return result

    def delete(self):
        brandingRepository = BrandingRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = brandingRepository.deleteBrokers(id)
            return result

    def fileStoragePng(self, filetmp: any, key: str):

        image = Image.open(filetmp)
        logo_bytes = image.tobytes()
        return logo_bytes

    def fileStorageSvg(self, filetmp: any, key: str):

        image = Image.open(filetmp)
        logo_bytes = image.tobytes()
        return logo_bytes
