# loginController.py
from flask import app, make_response, request, jsonify
from flask_restful import Resource
from entities.Login.loginModel import LoginModel
from services import LoginService
from services.auth.localAuth import LocalAuth


class LoginController(Resource):

  
    def post(self):
        data = request.get_json()
        user = LoginModel(data["username"], data["password"],data['trustedDevice'])
        localAuth = LocalAuth()
        return localAuth.jwtLogin(user)
