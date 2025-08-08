# rolService
import json
import requests
from dotenv import load_dotenv
import os
import sys

from entities.Users.providerUsers import ProviderUsers
from entities.Users.providerUserUpdate import ProviderUserUpdate

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class UserService:

    def __init__(self, token):
        self.auth_url = os.getenv('AUTH0_URL')
        self.token = token

    def get_users_http(self):
        url = f'{self.auth_url}/api/v2/users'

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.get(url, headers=headers)
        return response

    def create_users_http(self, providerUsers: ProviderUsers):

        url = f'{self.auth_url}/api/v2/users'
        data = json.dumps(providerUsers.__json__())
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.post(url, json=data, headers=headers)
        return response

    def update_users_http(self, providerUserUpdate: ProviderUserUpdate, id:str):

        url = f'{self.auth_url}/api/v2/users/{id}'
        data = json.dumps(providerUserUpdate.__json__())
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.put(url, json=data, headers=headers)
        return response

    def delete_users_http(self, id: str):

        url = f'{self.auth_url}/api/v2/users/{id}'

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.delete(url, headers=headers)
        return response