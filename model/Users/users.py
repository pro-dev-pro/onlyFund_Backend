# users.py
from hmac import compare_digest
from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, Column, DateTime, Numeric, String, Integer, func


class Users(Base, BaseMixin):
    __tablename__ = "users"
    username = Column(String(16))
    password = Column(String(500))
    given_name = Column(String(50))
    family_name = Column(String(50))
    picture = Column(String(5000))
    mail = Column(String(255))
    phone = Column(String(15), nullable=True)
    bio = Column(String(5000))
    wallet = Column(String(1000))
    minWithdrawal = Column(Numeric(precision=10, scale=2), default=0)
    customPercentage = Column(Numeric(precision=10, scale=2), default=0)
    couponPercentage = Column(Numeric(precision=10, scale=2), default=0)
    maxCouponAllowed = Column(Numeric(precision=10, scale=2), default=0)
    totalComissionEarned = Column(Numeric(precision=10, scale=2), default=0)
    totalEarned = Column(Numeric(precision=10, scale=2), default=0)
    totalOrders = Column(Integer())
    monthlyOrders = Column(Integer())
    monthlyAmount = Column(Numeric(precision=10, scale=2), default=0)
    totalAmount = Column(Numeric(precision=10, scale=2), default=0)
    paidLastMonth = Column(Numeric(precision=10, scale=2), default=0)
    pendingpayment = Column(Numeric(precision=10, scale=2), default=0)
    email_code = Column(String(50))
    email_verified = Column(BOOLEAN, unique=False, default=False)
    kyc_verified = Column(BOOLEAN, unique=False, default=False)
    coupon_permision = Column(BOOLEAN, unique=False, default=False)
    referral_permision = Column(BOOLEAN, unique=False, default=False)
    asMfa = Column(BOOLEAN, unique=False, default=False)
    asAgrements = Column(BOOLEAN, unique=False, default=False)
    asNewsletter = Column(BOOLEAN, unique=False, default=False)
    description1 = Column(String(250))
    description2 = Column(String(250))
    username_referral_link = Column(String(50))
    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    last_withdrawal = Column(DateTime(timezone=True), default=func.now())
    last_login = Column(DateTime(timezone=True), default=func.now())
    last_ip = Column(String(50))
    logins_count = Column(Integer())
    isActive = Column(BOOLEAN, unique=False, default=True)

    def check_password(self, password: any, tampered: any):
        return compare_digest(password, tampered)

    def __json__(self):
        return {
            "id": self.id,
            "username": self.username,
            "given_name": self.given_name,
            "family_name": self.family_name,
            "picture": self.picture,
            "mail": self.mail,
            "phone": self.phone,
            "bio": self.bio,
            "wallet": self.wallet,
            "customPercentage": self.customPercentage,
            "couponPercentage": self.couponPercentage,
            "maxCouponAllowed": self.maxCouponAllowed,
            "minWithdrawal": self.minWithdrawal,
            "totalComissionEarned": self.totalComissionEarned,
            "totalEarned": self.totalEarned,
            "totalOrders":str(self.totalOrders),
            "totalAmount":str(self.totalAmount),
            "totalEarned":str(self.totalEarned),
            "pendingpayment":str(self.pendingpayment),
            "paidLastMonth":str(self.paidLastMonth),
            "totalComissionEarned":str(self.totalComissionEarned),
            "monthlyAmount":str(self.monthlyAmount),
            "monthlyOrders":str(self.monthlyOrders),
            "email_code": self.email_code,
            "email_verified": self.email_verified,
            "kyc_verified": self.kyc_verified,
            "coupon_permision": self.coupon_permision,
            "referral_permision": self.referral_permision,
            "asMfa": self.asMfa,
            "asAgrements": self.asAgrements,
            "asNewsletter": self.asNewsletter,
            "description1": self.description1,
            "description2": self.description2,
            "username_referral_link": self.username_referral_link,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "last_withdrawal": self.updatedAt.strftime("%Y-%m-%d"),
            "last_login": self.last_login,
            "last_ip": self.last_ip,
            "logins_count": self.logins_count,
            "isActive": self.isActive,
        }
