# resetPasswordController.py
from flask import request, jsonify
from flask_restful import Resource
from services.auth.resetPasswordService import ResetPasswordService


class ResetPasswordController(Resource):

    def get(self):

        return {"message": "Hello, Reset!"}

    def post(self):
        data = request.get_json()
        email = data["email"]
        result_reset = ResetPasswordService(email)
        result_reset.reset_password_http()
        return jsonify({"result": f'{result_reset}'})
    
    
