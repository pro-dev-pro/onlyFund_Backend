import datetime


class MtUser:
    def __init__(
        self,
        password=None,
        passwordInvestor=None,
        login=None,
        group=None,
        certSerialNumber=None,
        rights=None,
        registration=None,
        lastAccess=None,
        name=None,
        company=None,
        account=None,
        country=None,
        language=None,
        city=None,
        state=None,
        zipCode=None,
        address=None,
        phone=None,
        eMail=None,
        id=None,
        status=None,
        comment=None,
        color=None,
        phonePassword=None,
        leverage=None,
        agent=None,
        balance=None,
        credit=None,
        interestRate=None,
        commissionDaily=None,
        commissionMonthly=None,
        commissionAgentDaily=None,
        commissionAgentMonthly=None,
        balancePrevDay=None,
        balancePrevMonth=None,
        equityPrevDay=None,
        equityPrevMonth=None,
        lastPassChange=None,
        mqid=None,
        leadCampaign=None,
        leadSource=None,
        clientID=None,
        firstName=None,
        lastName=None,
        middleName=None,
        otpSecret=None,
    ):

        self.password: str = password
        self.passwordInvestor: str = passwordInvestor
        self.login: int = login
        self.group: str = group
        self.certSerialNumber: int = certSerialNumber
        self.rights: str = rights
        self.registration: datetime = registration
        self.lastAccess: datetime = lastAccess
        self.name: str = name
        self.company: str = company
        self.account: str = account
        self.country: str = country
        self.language: int = language
        self.city: str = city
        self.state: str = state
        self.zipCode: str = zipCode
        self.address: str = address
        self.phone: str = phone
        self.eMail: str = eMail
        self.id: str = id
        self.status: str = status
        self.comment: str = comment
        self.color: int = color
        self.phonePassword: str = phonePassword
        self.leverage: int = leverage
        self.agent: int = agent
        self.balance: float = balance
        self.credit: int = credit
        self.interestRate: int = interestRate
        self.commissionDaily: int = commissionDaily
        self.commissionMonthly: int = commissionMonthly
        self.commissionAgentDaily: int = commissionAgentDaily
        self.commissionAgentMonthly: int = commissionAgentMonthly
        self.balancePrevDay: int = balancePrevDay
        self.balancePrevMonth: int = balancePrevMonth
        self.equityPrevDay: int = equityPrevDay
        self.equityPrevMonth: int = equityPrevMonth
        self.lastPassChange: datetime = lastPassChange
        self.mqid: str = mqid
        self.leadCampaign: str = leadCampaign
        self.leadSource: str = leadSource
        self.clientID: int = clientID
        self.firstName: str = firstName
        self.lastName: str = lastName
        self.middleName: str = middleName
        self.otpSecret: str = otpSecret

    def __json__(self):
        return {
            "passwordInvestor": self.PasswordInvestor,
            "login": self.Login,
            "password": self.Password,
            "group": self.Group,
            "certSerialNumber": self.CertSerialNumber,
            "rights": self.Rights,
            "registration": self.Registration,
            "lastAccess": self.LastAccess,
            "name": self.Name,
            "company": self.Company,
            "account": self.Account,
            "country": self.Country,
            "language": self.Language,
            "city": self.City,
            "state": self.State,
            "zipCode": self.ZipCode,
            "address": self.Address,
            "phone": self.Phone,
            "eMail": self.EMail,
            "id": self.Id,
            "status": self.Status,
            "comment": self.Comment,
            "color": self.Color,
            "phonePassword": self.PhonePassword,
            "leverage": self.Leverage,
            "agent": self.Agent,
            "balance": self.Balance,
            "credit": self.Credit,
            "interestRate": self.InterestRate,
            "commissionDaily": self.CommissionDaily,
            "commissionMonthly": self.CommissionMonthly,
            "commissionAgentDaily": self.CommissionAgentDaily,
            "commissionAgentMonthly": self.CommissionAgentMonthly,
            "balancePrevDay": self.BalancePrevDay,
            "balancePrevMonth": self.BalancePrevMonth,
            "equityPrevDay": self.EquityPrevDay,
            "equityPrevMonth": self.EquityPrevMonth,
            "lastPassChange": self.LastPassChange,
            "mqid": self.Mqid,
            "leadCampaign": self.LeadCampaign,
            "leadSource": self.LeadSource,
            "clientID": self.ClientID,
            "firstName": self.FirstName,
            "lastName": self.LastName,
            "middleName": self.MiddleName,
            "otpSecret=": self.OtpSecret,
        }
