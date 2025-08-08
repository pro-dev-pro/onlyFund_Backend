from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from model.Users.users import Users
from repositories.Coupon.CouponRepository import CouponRepository
from model.Coupon.coupon import Coupon
from repositories.Users.UsersRepository import UsersRepository


class CouponController(Resource):
    def get(self):
        couponRepository = CouponRepository()
        id = request.args.get("id")
        code = request.args.get("code")
        exist = request.args.get("exist")
        username = request.args.get("username")
        stat = request.args.get("stat")
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")

        if fromdate == "undefined" or todate == "undefined":
            return jsonify("[]")

        if fromdate is not None and todate is not None:

            result = couponRepository.getCouponsFiltered(fromdate, todate)
            return jsonify(result)

        if stat is not None and username is not None:
            result = couponRepository.getCouponStat(username)
            json_obj_string = json.dumps(result)
            return jsonify(json.loads(json_obj_string))
        if username is not None:
            return jsonify(couponRepository.getMyCoupons(username))
        if id is not None:
            result = couponRepository.getCouponbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif code is not None and exist is not None:
            return couponRepository.getCouponbyCode(code)
        elif id is None and code is not None:
            return couponRepository.getCouponbyCode(code)
        elif id is None:
            return jsonify(couponRepository.getCoupons())

    def post(self):

        couponRepository = CouponRepository()
        data = request.get_json()
        coupon = Coupon(**data)

        coupon.isActive = True
        coupon.createdAt = func.now()
        coupon.updatedAt = func.now()

        usersRepository = UsersRepository()
        users = usersRepository.getUserbyUserName(coupon.createdBy)
        coupon.userId = users.id

        result = couponRepository.createCoupon(coupon)
        return jsonify({"message": f"{result}"})

    def put(self):
        couponRepository = CouponRepository()
        data = request.get_json()
        coupon = Coupon(**data)

        coupon.updatedBy = data["updatedBy"]
        coupon.isActive = data["isActive"]
        coupon.updatedAt = func.now()

        result = couponRepository.updateCoupon(coupon)
        return jsonify({"message": f"{result}"})

    def delete(self):
        couponRepository = CouponRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = couponRepository.deleteCoupons(id)
            return jsonify({"message": f"{result}"})
