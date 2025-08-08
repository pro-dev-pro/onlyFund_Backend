from ..base import Base, BaseMixin
from sqlalchemy import BOOLEAN, CheckConstraint, Column, String
from sqlalchemy.dialects.mysql import LONGBLOB


class Branding(Base, BaseMixin):
    __tablename__ = "branding"

    brandingName = Column(String(50))

    appLogo = Column(LONGBLOB, nullable=True)
    signInBck = Column(LONGBLOB, nullable=True)
    signUpBck = Column(LONGBLOB, nullable=True)
    resetBck = Column(LONGBLOB, nullable=True)
    buyBannerBck = Column(LONGBLOB, nullable=True)
    advertisementBannerBck = Column(LONGBLOB, nullable=True)

    createdBy = Column(String(50))
    updatedBy = Column(String(50))
    isActive = Column(BOOLEAN, unique=False, default=True)

    __table_args__ = (
        CheckConstraint(
            "LENGTH(appLogo) <= 10485760", name="check_binary_data_size_appLogo"
        ),
        CheckConstraint(
            "LENGTH(signInBck) <= 10485760", name="check_binary_data_size_signInBck"
        ),
        CheckConstraint(
            "LENGTH(signUpBck) <= 10485760", name="check_binary_data_size_signUpBck"
        ),
        CheckConstraint(
            "LENGTH(resetBck) <= 10485760", name="check_binary_data_size_resetBck"
        ),
        CheckConstraint(
            "LENGTH(buyBannerBck) <= 10485760",
            name="check_binary_data_size_buyBannerBck",
        ),
        CheckConstraint(
            "LENGTH(advertisementBannerBck) <= 10485760",
            name="check_binary_data_size_advertisementBannerBck",
        ),
    )

    def __json__(self):
        return {
            "id": self.id,
            "brandingName": self.brandingName,
            "appLogo": self.appLogo,
            "signInBck": self.signInBck,
            "signUpBck": self.signUpBck,
            "resetBck": self.resetBck,
            "buyBannerBck": self.buyBannerBck,
            "advertisementBannerBck": self.advertisementBannerBck,
            "createdBy": self.createdBy,
            "updatedBy": self.updatedBy,
            "createdAt": self.createdAt.strftime("%Y-%m-%d"),
            "updatedAt": self.updatedAt.strftime("%Y-%m-%d"),
            "isActive": self.isActive,
        }
