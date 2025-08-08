# rolService
import requests
from dotenv import load_dotenv
import os
import sys

from entities.Rols.ProviderRol import ProviderRol

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class RolService:

    def __init__(self, token, user_id, rols, isSignup):
        self.auth_url = os.getenv('AUTH0_URL')
        self.token = token
        self.user_id = user_id
        self.rols = rols
        self.isSignup = isSignup

    def assign_roles_http(self):

        if self.isSignup == True:
            self.rols = os.getenv('AUTH0_SIGNUP_ROL')

        url = f'{self.auth_url}/api/v2/users/{self.user_id}/roles'
        data = {
            "roles": [
                f"{self.rols}"
            ]
        }
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.post(url, json=data, headers=headers)
        if response.status_code == 204:
            return True
        else:
            return response

    def get_roles_http(self):
        url = f'{self.auth_url}/api/v2/roles'

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.get(url, headers=headers)
        return response

    def create_roles_http(self, providerRol: ProviderRol):

        url = f'{self.auth_url}/api/v2/roles'
        data = {
            "name": providerRol.name,
            "description": providerRol.description
        }
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.post(url, json=data, headers=headers)
        return response

    def update_roles_http(self, providerRol: ProviderRol):

        url = f'{self.auth_url}/api/v2/roles/{providerRol.id}'
        data = {
            "name": providerRol.name,
            "description": providerRol.description
        }
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.put(url, json=data, headers=headers)
        return response

    def delete_roles_http(self, id: str):

        url = f'{self.auth_url}/api/v2/roles/{id}'

        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.token}'
        }
        response = requests.delete(url, headers=headers)
        return response
