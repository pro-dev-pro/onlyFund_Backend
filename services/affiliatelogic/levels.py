import decimal
from decimal import Decimal
from repositories.Affiliates.AffiliatesRepository import AffiliateRepository
from repositories.Affiliates.MultiLevelRepository import MultiLevelRepository
from repositories.Affiliates.TierGroupRepository import TierGroupRepository
from repositories.Affiliates.TierRepository import TierRepository
from repositories.Users.UsersRepository import UsersRepository


class Levels:
    def __init__(self):
        pass

    def buildCommissionSystem(self, affiliate: str, total: decimal):
        userRepository = UsersRepository()
        multiLevelRepository = MultiLevelRepository()
        tierGroupRepository = TierGroupRepository()

        current_percentage = 0
        global_percentage = 0
        residual_percentage = 0
        lvl = False
        current_level = 1
        nextUser = ""
        user = userRepository.getUserbyUserName(affiliate)
        tierType = userRepository.getValidateComission(user.id)
        multiConfig = multiLevelRepository.getUserMultiConfig(user.id)
        if multiConfig == False:
            tierGroup = tierGroupRepository.getTierGroupbyUserAttach(user.id)
            group_ownerId = tierGroup.userAttach
            global_percentage = tierGroup.percentage
        else:
            group_ownerId = str(multiConfig["group_owner"])
            global_percentage = float(multiConfig["global_percentage"])

        while current_percentage <= global_percentage:
            current_comission = 0

            if lvl == True:
                user = userRepository.getUserbyUserName(nextUser)
                tierType = userRepository.getValidateComission(user.id)
                multiConfig = multiLevelRepository.getUserMultiConfig(user.id)
            else:
                tierType = userRepository.getValidateComission(user.id)

            if user.id == group_ownerId:
                if current_percentage < global_percentage:
                    residual_percentage = global_percentage - current_percentage
                    residual_comission = (Decimal(residual_percentage) / 100) * Decimal(
                        total
                    )
                    user.monthlyAmount += Decimal(residual_comission)
                    user.totalAmount += Decimal(residual_comission)
                    userRepository.updateUser(user)
                    break

            if (int(tierType["uni_result"])) != 0:
                for per in multiConfig["levels"]:
                    if int(per["level"]) == current_level:
                        current_comission = (int(per["percentage"]) / 100) * float(
                            total
                        )
                        current_percentage += int(per["percentage"])
                        user.monthlyAmount += Decimal(current_comission)
                        user.totalAmount += Decimal(current_comission)
                        user.totalOrders += 1
                        user.monthlyOrders += 1
                        userRepository.updateUser(user)
                        break

            if (int(tierType["multi_result"])) != 0:
                for per in multiConfig["levels"]:
                    if int(per["level"]) == current_level:
                        current_comission = (float(per["percentage"]) / 100) * float(
                            total
                        )
                        current_percentage += float(per["percentage"])
                        user.monthlyAmount += Decimal(current_comission)
                        user.totalAmount += Decimal(current_comission)
                        user.monthlyOrders += 1
                        user.totalOrders += 1
                        userRepository.updateUser(user)
                        break

            if (int(tierType["tier_result"])) != 0:
                user.monthlyOrders += 1
                user.monthlyAmount += Decimal(total)
                userRepository.updateUser(user)

            lvl = True
            current_level += 1
            nextUser = user.username_referral_link

    def buildCommissionSystemView(
        self,
        affiliate: str,
        total: decimal,
        customerId: str,
        items: str,
        trx: str,
        purchase_date: str,
    ):
        userRepository = UsersRepository()
        multiLevelRepository = MultiLevelRepository()
        tierGroupRepository = TierGroupRepository()

        paidtoaffiliates = []

        customer = userRepository.getUserbyId(customerId)
        customer_username = customer.username
        customer_mail = customer.mail

        current_percentage = 0
        global_percentage = 0
        residual_percentage = 0
        lvl = False
        current_level = 1
        nextUser = ""
        user = userRepository.getUserbyUserName(affiliate)
        tierType = userRepository.getValidateComission(user.id)
        multiConfig = multiLevelRepository.getUserMultiConfig(user.id)
        if multiConfig == False:
            tierGroup = tierGroupRepository.getTierGroupbyUserAttach(user.id)
            if tierGroup is None:
                return []
            group_ownerId = tierGroup.userAttach
            global_percentage = tierGroup.percentage
        else:
            group_ownerId = str(multiConfig["group_owner"])
            global_percentage = float(multiConfig["global_percentage"])

        while current_percentage <= global_percentage:
            current_comission = 0

            if lvl == True:
                user = userRepository.getUserbyUserName(nextUser)
                tierType = userRepository.getValidateComission(user.id)
                multiConfig = multiLevelRepository.getUserMultiConfig(user.id)
            else:
                tierType = userRepository.getValidateComission(user.id)

            if user.id == group_ownerId:
                if current_percentage < global_percentage:
                    residual_percentage = global_percentage - current_percentage
                    residual_comission = (Decimal(residual_percentage) / 100) * Decimal(
                        total
                    )
                    obj = {
                        "sponsor_username": user.username,
                        "sponsor_mail": user.mail,
                        "customer_username": customer_username,
                        "customer_mail": customer_mail,
                        "item": items,
                        "total": str(total),
                        "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                        "commission": str(residual_comission),
                        "transactionId": trx,
                        "tier_type": "UniLevel",
                    }
                    paidtoaffiliates.append(obj)
                    break

            if (int(tierType["uni_result"])) != 0:
                for per in multiConfig["levels"]:
                    if int(per["level"]) == current_level:
                        current_comission = (int(per["percentage"]) / 100) * float(
                            total
                        )
                        current_percentage += int(per["percentage"])
                        obj = {
                            "sponsor_username": user.username,
                            "sponsor_mail": user.mail,
                            "customer_username": customer_username,
                            "customer_mail": customer_mail,
                            "item": items,
                            "total": str(total),
                            "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                            "commission": str(current_comission),
                            "transactionId": trx,
                            "tier_type": "UniLevel",
                        }
                        paidtoaffiliates.append(obj)
                        break

            if (int(tierType["multi_result"])) != 0:
                for per in multiConfig["levels"]:
                    if int(per["level"]) == current_level:
                        current_comission = (float(per["percentage"]) / 100) * float(
                            total
                        )
                        current_percentage += float(per["percentage"])
                        obj = {
                            "sponsor_username": user.username,
                            "sponsor_mail": user.mail,
                            "customer_username": customer_username,
                            "customer_mail": customer_mail,
                            "item": items,
                            "total": str(total),
                            "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                            "commission": str(current_comission),
                            "transactionId": trx,
                            "tier_type": "MultiLevel",
                        }
                        paidtoaffiliates.append(obj)
                        break

            if (int(tierType["tier_result"])) != 0:

                obj = {
                    "sponsor_username": user.username,
                    "sponsor_mail": user.mail,
                    "customer_username": customer_username,
                    "customer_mail": customer_mail,
                    "item": items,
                    "total": str(total),
                    "purchase_date": purchase_date.strftime("%Y-%m-%d"),
                    "commission": str(total),
                    "transactionId": trx,
                    "tier_type": "Tier",
                }
                paidtoaffiliates.append(obj)

            lvl = True
            current_level += 1
            nextUser = user.username_referral_link
        return paidtoaffiliates
