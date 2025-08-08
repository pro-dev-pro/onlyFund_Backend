import json
from entities.Notifications.NotificationPubSub import NotificationPubSub
from repositories.Memberships.MembershipsRepository import MembershipsRepository
from repositories.MtAccounts.MtAccountRepository import MtAccountRepository
from repositories.Users.UsersRepository import UsersRepository
from services.metatrader.metatraderapiService import MetatraderApiService
from services.redis.pubSubService import PubSubService


class Workflows:

    def __init__(self, login=None, brokerId=None, rason=None, test=False):
        self.login = login
        self.brokerId = brokerId
        self.rason = None
        self.test = test

    def challengeBreach(self):
        metatraderApiService = MetatraderApiService()
        mtAccountRepository = MtAccountRepository()
        userRepository = UsersRepository()

        metatraderApiService.disbleAccount(self.login, self.brokerId)
        mtacc = mtAccountRepository.getMtAccountbyLogin(self.login)
        user = userRepository.getUserbyId(mtacc.userId)

        replaceable = [user.username, self.rason]
        notificationPubSub = NotificationPubSub()
        notificationPubSub.obj = {"mail": user.mail, "obj": replaceable}
        notificationPubSub.subject = "challege"
        notificationPubSub.type = "smtp"

        notification = json.dumps(notificationPubSub.__json__())
        pubSubService = PubSubService()
        pubSubService.publishChannel("app:notifications", notification)

    def challengeAproved(self):
        metatraderApiService = MetatraderApiService()
        mtAccountRepository = MtAccountRepository()
        userRepository = UsersRepository()
        membershipsRepository = MembershipsRepository()

        metatraderApiService.disbleAccount(self.login, self.brokerId)
        mtacc = mtAccountRepository.getMtAccountbyLogin(self.login)
        user = userRepository.getUserbyId(mtacc.userId)
        mem = membershipsRepository.getMembershipbyId(mtacc.membershipId)

        replaceable = [user.username, mem.name]
        notificationPubSub = NotificationPubSub()
        notificationPubSub.obj = {"mail": user.mail, "obj": replaceable}
        notificationPubSub.subject = "challege"
        notificationPubSub.type = "smtp"

        notification = json.dumps(notificationPubSub.__json__())
        pubSubService = PubSubService()
        pubSubService.publishChannel("app:notifications", notification)
