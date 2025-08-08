from datetime import datetime
from decimal import Decimal


class NotificationPubSub:

    def __init__(self, type: str = None, subject: str = None, obj: any = None):
        self.type: str = type
        self.subject: str = subject
        self.obj: any = obj

    type: str = ""
    subject: str = ""
    obj: any = {}

    def __json__(self):
        return {"type": self.type, "subject": self.subject, "obj": self.obj}
