class TicketUserSumary:
    def __init__(self):
        self.username: str
        self.picture: str
        self.rol: str
        self.activeTickets: int
        self.completedTickets: int
        self.canceledTickets: int
        self.reAssignedTickets: int

    def __json__(self):
        return {
            "username": self.username,
            "picture": self.picture,
            "rol": self.rol,
            "activeTickets": self.activeTickets,
            "completedTickets": self.completedTickets,
            "canceledTickets": self.canceledTickets,
            "reAssignedTickets": self.reAssignedTickets,
        }
