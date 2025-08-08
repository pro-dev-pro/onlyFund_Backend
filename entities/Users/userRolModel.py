class UserRolModel:
    def __init__(
        self,
        id=None,
        username=None,
        given_name=None,
        family_name=None,
        picture=None,
        mail=None,
        phone=None,
        bio=None,
        rol=None,
        wallet=None,
        minWithdrawal=None,
        customPercentage=None,
        couponPercentage=None,
        maxCouponAllowed=None,
        totalComissionEarned=None,
        totalEarned=None,
        totalOrders=None,
        email_verified=None,
        kyc_verified=None,
        coupon_permision=None,
        referral_permision=None,
        asMfa=None,
        asAgrements=None,
        asNewsletter=None,
        description1=None,
        description2=None,
        username_referral_link=None,
        createdBy=None,
        updatedBy=None,
        createdAt=None,
        updatedAt=None,
        last_login=None,
        last_ip=None,
        logins_count=None,
        isActive=None,
    ):
        self.id: str = id
        self.username: str = username
        self.given_name: str = given_name
        self.family_name: str = family_name
        self.picture: str = picture
        self.rol: str = rol
        self.mail: str = mail
        self.phone: str = phone
        self.bio: str = bio
        self.wallet: str = wallet
        self.minWithdrawal: float= minWithdrawal
        self.customPercentage: float = customPercentage
        self.couponPercentage: float = couponPercentage
        self.maxCouponAllowed: float = maxCouponAllowed
        self.totalComissionEarned: float = totalComissionEarned
        self.totalEarned: float = totalEarned
        self.totalOrders: int = totalOrders
        self.email_verified: bool = email_verified
        self.kyc_verified: bool = kyc_verified
        self.coupon_permision: bool = coupon_permision
        self.referral_permision: str = referral_permision
        self.asMfa: bool = asMfa
        self.asAgrements: bool = asAgrements
        self.asNewsletter: bool = asNewsletter
        self.description1: str = description1
        self.description2: str = description2
        self.username_referral_link: str = username_referral_link
        self.createdBy: str = createdBy
        self.updatedBy: str = updatedBy
        self.createdAt: str = createdAt
        self.updatedAt: str = updatedAt
        self.last_login: str = last_login
        self.last_ip: str = last_ip
        self.logins_count: int = logins_count
        self.isActiv: bool = isActive

    def __json___(self):
        return {
            "id": self.id,
            "username": self.username,
            "given_name": self.given_name,
            "family_name": self.family_name,
            "picture": self.picture,
            "mail": self.mail,
            "phone": self.phone,
            "bio": self.bio,
            "rol": self.rol,
            "wallet": self.wallet,
            "minWithdrawal": self.minWithdrawal, 
            "customPercentage": self.customPercentage,
            "couponPercentage": self.couponPercentage,
            "maxCouponAllowed": self.maxCouponAllowed,
            "totalComissionEarned": self.totalComissionEarned,
            "totalEarned": self.totalEarned,
            "totalOrders": self.totalOrders,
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
            "last_login": self.last_login.strftime("%Y-%m-%d"),
            "last_ip": self.last_ip,
            "logins_count": self.logins_count,
            "isActive": self.isActive,
        }
