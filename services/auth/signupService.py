# sigupService
import requests
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class SigupService:

    def __init__(self,  email, given_name, family_name, nickname,  password,  username, referred, token):
        self.email = email
        self.given_name = given_name
        self.family_name = family_name
        self.nickname = nickname
        self.password = password
        self.username = username
        self.referred = referred
        self.token = token
        self.auth_url = os.getenv('AUTH0_URL')

    def signup_http(self):
        url = f'{self.auth_url}/api/v2/users'
        data = {
            "email": f"{self.email}",
            "given_name": f"{self.given_name}",
            "family_name": f"{self.family_name}",
            "name": f"{self.given_name} {self.family_name}",
            "nickname": f"{self.username}",
            "connection": "Username-Password-Authentication",
            "password": f"{self.password}",
            "username": f"{self.username}"
        }
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.post(url, json=data, headers=headers)
        return response
