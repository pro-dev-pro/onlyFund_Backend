import random
from dotenv import load_dotenv
import os
import sys
import requests

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class PasswordService:

    def __init__(self, length):
        self.length = length

    def password_gen_http(self):

        character = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.!@_"
        index = random.sample(range(len(character)), self.length)
        gen_password = "".join([character[i] for i in index])

        return gen_password
