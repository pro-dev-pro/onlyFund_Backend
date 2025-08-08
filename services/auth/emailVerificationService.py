# emailVerificationService

import requests
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class EmailVerificationService:

    def __init__(self, user_id, token):
        self.token = token
        self.user_id = user_id
        self.auth_client_id = os.getenv('AUTH0_CLI_CLIENT_ID')
        self.auth_url = os.getenv('AUTH0_URL')

    def email_verification_http(self):
        url = f'{self.auth_url}/api/v2/jobs/verification-email'
        data = {
            'user_id': self.user_id,
            "client_id": f'{self.auth_client_id}',
        }
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 201:
            body = response.json()
            return body["id"]
        else:
            return response
