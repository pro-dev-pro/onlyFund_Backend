from dotenv import load_dotenv
from flask import jsonify
from redis import Redis
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class PubSubService:

    def __init__(self):
        self.host: str = (os.getenv("REDIS_SERVER"),)
        self.port: int = (os.getenv("REDIS_PORT"),)
        self.username: str = (os.getenv("REDIS_USER"),)
        self.password: str = (os.getenv("REDIS_PASSWORD"),)
        self.decode_responses = True

    def publishChannel(self, channel: str, message: str):
        channel = channel
        message = message
        if not channel or not message:
            return jsonify({"error": "Channel and message are required"}), 400

        redis_client = Redis(
            host=self.host[0],
            port=self.port[0],
            username=self.username[0],
            password=self.password[0],
            decode_responses=self.decode_responses,
        )
        try:
            redis_client.publish(channel, message)
        finally:
            redis_client.close()
        return jsonify({"status": "Message published"})
