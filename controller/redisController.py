from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from dotenv import load_dotenv
from redis import Redis
import os
import sys

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class RedisController(Resource):

    def post(self):
        
        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )
        pubsub = redis_client.pubsub()
        channel = request.json.get("channel")
        message = request.json.get("message")
        if not channel or not message:
            return jsonify({"error": "Channel and message are required"}), 400

        redis_client.publish(channel, message)
        return jsonify({"status": "Message published"})
