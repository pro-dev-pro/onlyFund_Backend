# resetPasswordService
import requests
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class ResetPasswordService:

    def __init__(self, email):
        self.email = email
        self.auth_client_id = os.getenv('AUTH0_CLI_CLIENT_ID')
        self.auth_url = os.getenv('AUTH0_URL')

    def reset_password_http(self):
        print(self.email)
        url = f'{self.auth_url}/dbconnections/change_password'
        data = {
            "client_id": f'{self.auth_client_id}',
            "email": f"{self.email}",
            "connection": "Username-Password-Authentication"
        }
        headers = {
            'Content-Type': 'application/json'
        }
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 200:
            body = response.content
            return body
        else:
            print(
                f'error with mesage reason: {response.reason}.')
