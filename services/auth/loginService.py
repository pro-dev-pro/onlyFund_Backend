# loginService

import requests
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class LoginService:

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.auth_url = os.getenv('AUTH0_URL')
        self.auth_client_secret = os.getenv('AUTH0_CLI_CLIENT_SECRET')
        self.auth_client_id = os.getenv('AUTH0_CLI_CLIENT_ID')
        self.auth_client_scope = os.getenv('AUTH0_CLI_SCOPE')
        self.auth_audience = os.getenv('AUTH0_CLI_AUDIENCE')

    def login_http(self):
        url = f'{self.auth_url}/oauth/token'
        data = {
            'username': self.username,
            'password': self.password,
            'grant_type': "password",
            'audience': f'{self.auth_audience}',
            'scope': f'{self.auth_client_scope}',
            'client_id': f'{self.auth_client_id}',
            'client_secret': f'{self.auth_client_secret}',
        }
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
        response = requests.post(url, data=data, headers=headers)
        return response