from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Notifications.NotificationsRepository import NotificationsRepository
from model.Notifications.notifications import Notifications


class NotificationsController(Resource):
    def get(self):
        notificationsRepository = NotificationsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = notificationsRepository.getNotificationbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(notificationsRepository.getNotifications())

    def post(self):

        notificationsRepository = NotificationsRepository()
        data = request.get_json()
        notifications = Notifications()

        notifications.title = data['title']
        notifications.details = data['details']
        notifications.createdBy = data['createdBy']
        notifications.updatedBy = data['updatedBy']
        notifications.isActive = data['isActive']
        notifications.createdAt = func.now()
        notifications.updatedAt = func.now()
        notifications.userId = data['userId']
        notifications.notificationStatusId = data['notificationStatusId']
        notifications.notificationTypeId = data['notificationTypeId']

        result = notificationsRepository.createNotification(notifications)
        return jsonify({"message": f'{result}'})

    def put(self):
        notificationsRepository = NotificationsRepository()
        data = request.get_json()
        notifications = Notifications()

        notifications.title = data['title']
        notifications.details = data['details']
        notifications.updatedBy = data['updatedBy']
        notifications.id = data['id']
        notifications.isActive = data['isActive']
        notifications.updatedAt = func.now()
        notifications.userId = data['userId']
        notifications.notificationStatusId = data['notificationStatusId']
        notifications.notificationTypeId = data['notificationTypeId']
        result = notificationsRepository.updateNotification(notifications)
        print(result)
        return jsonify({"message": "Notifications updated with id {}".format(data["id"])})

    def delete(self):
        notificationsRepository = NotificationsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = notificationsRepository.deleteNotifications(id)
            return jsonify({"message": "Notifications deleted with id {}".format(id)})