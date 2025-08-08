# adminService
import requests
from dotenv import load_dotenv
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class AdminService:

    def __init__(self):
        self
        self.auth_url = os.getenv('AUTH0_URL')
        self.auth_client_secret = os.getenv('AUTH0_ADM_CLIENT_SECRET')
        self.auth_client_id = os.getenv('AUTH0_ADM_CLIENT_ID')

    def admin_login_http(self):
        url = f'{self.auth_url}/oauth/token'
        data = {
            "client_id": f'{self.auth_client_id}',
            "client_secret": f'{self.auth_client_secret}',
            "audience": f'{self.auth_url}/api/v2/',
            "grant_type": "client_credentials",
        }
        headers = {
            'Content-Type': 'application/x-www-form-urlencoded',
        }
        response = requests.post(url, data=data, headers=headers)
        if response.status_code == 200:
            body = response.json()
            return body["access_token"]
        else:
            print(
                f'error with mesage reason: {response.reason}.')
