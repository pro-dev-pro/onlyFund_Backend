# membershipController.py
import json
from typing import List
from flask import make_response, request, jsonify
from flask_restful import Resource
from sqlalchemy import func
from entities.Memberships.ChallengeRules import ChallengeRules
from entities.Memberships.MembershipModel import MembershipModel
from model.Memberships.phases import Phases
from entities.Memberships.MembershipTypeModel import MembershipTypeModel
from model.Memberships.memberships import Memberships
from model.Memberships.membershipType import MembershipType
from repositories.Memberships.MembershipTypeRepository import MembershipTypeRepository
from repositories.Memberships.MembershipsRepository import MembershipsRepository
from repositories.Memberships.PhasesRepository import PhasesRepository
from dotenv import load_dotenv
import os
import sys
from redis import Redis

sys.path.append(os.path.split(os.getcwd())[0])
load_dotenv()


class MembershipController(Resource):

    def get(self):
        membershipsRepository = MembershipsRepository()
        phasesRepository = PhasesRepository()
        id = request.args.get("id")
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")
        # if requires_scope("read:admin"):

        if fromdate is not None and todate is not None:

            result = membershipsRepository.getMembershipsFiltered(fromdate, todate)
            return jsonify(result)
        if id is not None:
            member = membershipsRepository.getMembershipbyId(id)

            membershipModel = MembershipModel()
            membershipModel.name = member.name
            membershipModel.description = member.description
            feat = json.loads(member.features)
            membershipModel.features = json.dumps(feat)
            membershipModel.membershipTypeId = member.membershipTypeId
            membershipModel.id = member.id
            membershipModel.updatedBy = member.updatedBy
            membershipModel.createdBy = member.createdBy
            membershipModel.createdAt = member.createdAt
            membershipModel.updatedAt = member.updatedAt
            membershipModel.isActive = member.isActive
            membershipModel.isPublic = member.isPublic
            membershipModel.asAddons = member.asAddons
            membershipModel.asVerification = member.asVerification
            membershipModel.phases = []

            phaseList = phasesRepository.getPhasebyMembership(id)
            for phase in phaseList:
                p = Phases()
                p.id = phase["id"]
                p.title = phase["title"]
                p.scalability = phase["scalability"]
                p.daily_max_loss = phase["daily_max_loss"]
                p.overal_max_loss = phase["overal_max_loss"]
                p.max_positions = phase["max_positions"]
                p.max_lots = phase["max_lots"]
                p.min_trading_days = phase["min_trading_days"]
                p.max_trading_days = phase["max_trading_days"]
                p.available_Leverage = phase["available_Leverage"]
                p.performance_split_client = phase["performance_split_client"]
                p.performance_split_firm = phase["performance_split_firm"]
                p.calculated_days_as = phase["calculated_days_as"]
                p.calculate_daily_loss = phase["calculate_daily_loss"]
                p.inactivity_days = phase["inactivity_days"]
                p.group = phase["group"]
                p.profit_target = phase["profit_target"]
                p.is_stoploss_required = phase["is_stoploss_required"]
                p.expert_prohibited = phase["expert_prohibited"]
                p.asScability = phase["asScability"]
                p.asWithdrawable = phase["asWithdrawable"]
                p.asRefund = phase["asRefund"]
                p.asVerification = phase["asVerification"]
                p.membershipId = phase["membershipId"]
                p.challengefailTemplateId = phase["challengefailTemplateId"]
                p.challengeapproveTemplateId = phase["challengeapproveTemplateId"]
                p.challengeCerficateId = phase["challengeCerficateId"]
                p.updatedAt = phase["updatedAt"]
                p.createdAt = phase["createdAt"]
                p.createdBy = phase["createdBy"]
                p.updatedBy = phase["updatedBy"]
                p.isActive = phase["isActive"]
                membershipModel.phases.insert(len(membershipModel.phases), p.__json__())
            json_obj_string = json.dumps(membershipModel.__json__())
            return jsonify(json.loads(json_obj_string))

        elif id is None:
            return jsonify(membershipsRepository.getMemberships())

    def post(self):

        membershipsRepository = MembershipsRepository()
        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )
        data = request.get_json()
        memberships = Memberships()
        memType = MembershipTypeRepository()
        name = memType.getMembershipTypebyId(data["membershipTypeId"]).type
        memberships.name = name
        memberships.description = data["description"]
        memberships.features = data["features"]
        memberships.isPublic = data["isPublic"]
        memberships.asVerification = data["asVerification"]
        memberships.asAddons = data["asAddons"]
        memberships.membershipTypeId = data["membershipTypeId"]
        memberships.updatedBy = data["createdBy"]
        memberships.createdBy = data["createdBy"]
        memberships.createdAt = func.now()
        memberships.updatedAt = func.now()
        memberships.isActive = True

        membership = membershipsRepository.createMembership(memberships)
        if membership:

            membershipId = membershipsRepository.getMembershipbyName(memberships.name).id
            phasesRepository = PhasesRepository()

            for d in data["phases"]:
                phases = Phases()
                phases.title = d["title"]
                phases.scalability = d["scalability"]
                phases.daily_max_loss = d["daily_max_loss"]
                phases.overal_max_loss = d["overal_max_loss"]
                phases.max_positions = d["max_positions"]
                phases.max_lots = d["max_lots"]
                phases.min_trading_days = d["min_trading_days"]
                phases.max_trading_days = d["max_trading_days"]
                phases.available_Leverage = d["available_Leverage"]
                phases.performance_split_client = d["performance_split_client"]
                phases.performance_split_firm = d["performance_split_firm"]
                phases.calculated_days_as = d["calculated_days_as"]
                phases.calculate_daily_loss = d["calculate_daily_loss"]
                phases.inactivity_days = d["inactivity_days"]
                phases.group = d["group"]
                phases.profit_target = d["profit_target"]
                phases.is_stoploss_required = d["is_stoploss_required"]
                phases.expert_prohibited = d["expert_prohibited"]
                phases.asScability = d["asScability"]
                phases.asWithdrawable = d["asWithdrawable"]
                phases.asRefund = d["asRefund"]
                phases.asVerification = d["asVerification"]
                phases.membershipId = membershipId
                phases.updatedBy = data["createdBy"]
                phases.createdBy = data["createdBy"]
                phases.createdAt = func.now()
                phases.updatedAt = func.now()
                phases.isActive = True
                phase = phasesRepository.createPhase(phases)

                lastphase = phasesRepository.getLastCreatedPhase()

                if phase == False:
                    result = make_response(
                        "some phase is not created in database, please contact, your administrator",
                        205,
                    )
                    return result
            challengeRules = ChallengeRules()
            challengeRules.Challenge_name = member.name
            challengeRules.Challenge_Id = member.id
            challengeRules.BrokerGroup = phases.group
            challengeRules.Phase_Id = phases.id
            challengeRules.Scalability = phases.scalability
            challengeRules.Daily_max_loss = phases.daily_max_loss
            challengeRules.Overal_max_loss = phases.overal_max_loss
            challengeRules.Max_positions = phases.max_positions
            challengeRules.Max_lots = phases.max_lots
            challengeRules.Min_trading_days = phases.min_trading_days
            challengeRules.Max_trading_days = phases.max_trading_days
            challengeRules.Available_Leverage = phases.available_Leverage
            challengeRules.Performance_split_client = phases.performance_split_client
            challengeRules.Performance_split_firm = phases.performance_split_firm
            challengeRules.Calculate_daily_loss = phases.calculate_daily_loss
            challengeRules.Inactivity_days = phases.inactivity_days
            challengeRules.Profit_target = phases.profit_target

            for key, value in challengeRules.__dict__.items():
                redis_client.hsetnx("challenges:" + lastphase.id, key, str(value))
            result = make_response("Package Created", 201)
            return result
        else:
            result = make_response(
                "The Package is not created in database, please contact, your administrator",
                205,
            )
            return result

    def put(self):
        membershipsRepository = MembershipsRepository()
        redis_client = Redis(
            host=os.getenv("REDIS_SERVER"),
            port=os.getenv("REDIS_PORT"),
            username=os.getenv("REDIS_USER"),
            password=os.getenv("REDIS_PASSWORD"),
            decode_responses=True,
        )
        data = request.get_json()
        memberships = Memberships()

        memberships.name = data["name"]
        memberships.description = data["description"]
        memberships.features = data["features"]
        memberships.isPublic = data["isPublic"]
        memberships.asAddons = data["asAddons"]
        memberships.asVerification = data["asVerification"]
        memberships.membershipTypeId = data["membershipTypeId"]

        memberships.updatedBy = data["updatedBy"]
        memberships.id = data["id"]
        memberships.isActive = data["isActive"]
        membership = membershipsRepository.updateMembership(memberships)
        if membership:
            phasesRepository = PhasesRepository()
            for d in data["phases"]:
                phases = Phases(**d)
                phases.membershipId = memberships.id
                phases.updatedAt = func.now()
                phases.isActive = data["isActive"]
                phases.updatedBy = data["updatedBy"]
                phase = phasesRepository.updatePhase(phases)
                if phase == False:
                    result = make_response(
                        "some phase is not updated in database, please contact, your administrator",
                        205,
                    )
                    return result
                challengeRules = ChallengeRules()
                challengeRules.Challenge_name = memberships.name
                challengeRules.Challenge_Id = memberships.id
                challengeRules.BrokerGroup = phases.group
                challengeRules.Phase_Id = phases.id
                challengeRules.Scalability = phases.scalability
                challengeRules.Daily_max_loss = phases.daily_max_loss
                challengeRules.Overal_max_loss = phases.overal_max_loss
                challengeRules.Max_positions = phases.max_positions
                challengeRules.Max_lots = phases.max_lots
                challengeRules.Min_trading_days = phases.min_trading_days
                challengeRules.Max_trading_days = phases.max_trading_days
                challengeRules.Available_Leverage = phases.available_Leverage
                challengeRules.Performance_split_client = (
                    phases.performance_split_client
                )
                challengeRules.Performance_split_firm = phases.performance_split_firm
                challengeRules.Calculate_daily_loss = phases.calculate_daily_loss
                challengeRules.Inactivity_days = phases.inactivity_days
                challengeRules.Profit_target = phases.profit_target
                for key, value in challengeRules.__dict__.items():
                    redis_client.hsetnx("challenges:" + phases.id, key, str(value))
            result = make_response("Package Updated", 201)
            return result
        else:
            result = make_response(
                "The Package is not created in database, please contact, your administrator",
                205,
            )
            return result

    def delete(self):
        membershipsRepository = MembershipsRepository()
        phasesRepository = PhasesRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            delete = membershipsRepository.deleteMemberships(id)
            if delete:
                delete_phase = phasesRepository.deletePhasesbyMembershipId(id)
                if delete == False:
                    result = make_response(
                        "Phase not delete from database, please contact, your administrator",
                        205,
                    )
                    return result
                result = make_response("Package delete", 200)
                return result
            else:
                result = make_response("Package Conflict in delete", 205)
                return result


class MembershipTypeController(Resource):
    def get(self):
        membershipTypeRepository = MembershipTypeRepository()
        id = request.args.get("id")
        asPriceRate = request.args.get("pr")
        sort = request.args.get("sort")
        if id is not None:
            result = membershipTypeRepository.getMembershipTypebyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if id is None and asPriceRate and sort is not None:
            typeswithratesList: List[MembershipTypeModel] = []
            typeswithratesList = membershipTypeRepository.getMembershipTypewithRates(
                sort=True
            )
            json_obj_string = json.dumps(typeswithratesList)
            result = json.loads(json_obj_string)
            return jsonify(result)

        if id is None and asPriceRate:
            typeswithratesList: List[MembershipTypeModel] = []
            typeswithratesList = membershipTypeRepository.getMembershipTypewithRates()
            json_obj_string = json.dumps(typeswithratesList)
            result = json.loads(json_obj_string)
            return jsonify(result)
        elif id is None:
            return jsonify(membershipTypeRepository.getMembershipTypes())

    def post(self):

        membershipTypeRepository = MembershipTypeRepository()
        data = request.get_json()
        membershipType = MembershipType()

        membershipType.type = data["type"]
        membershipType.updatedBy = data["createdBy"]
        membershipType.createdBy = data["createdBy"]
        membershipType.createdAt = func.now()
        membershipType.updatedAt = func.now()
        membershipType.isActive = data["isActive"]

        result = membershipTypeRepository.createMembershipType(membershipType)
        return jsonify({"message": f"{result}"})

    def put(self):
        membershipTypeRepository = MembershipTypeRepository()
        data = request.get_json()
        membershipType = MembershipType()

        membershipType.type = data["type"]
        membershipType.updatedBy = data["updatedBy"]
        membershipType.id = data["id"]
        membershipType.isActive = data["isActive"]
        membershipType.updatedAt = func.now()

        result = membershipTypeRepository.updateMembershipType(membershipType)
        print(result)
        return jsonify({"message": "User updated with name {}".format(data["type"])})

    def delete(self):
        membershipTypeRepository = MembershipTypeRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = membershipTypeRepository.deleteMembershipTypes(id)
            return jsonify({"message": "User deleted with id {}".format(id)})
