from flask import json, jsonify, make_response, request, send_from_directory
from flask_restful import Resource
import pandas as pd
from sqlalchemy import func
from repositories.Orders.OrdersRepository import OrdersRepository
from model.Orders.orders import Orders
from repositories.Users.UsersRepository import UsersRepository


class OrdersController(Resource):
    def get(self):
        ordersRepository = OrdersRepository()
        fromdate = request.args.get("fromdate")
        todate = request.args.get("todate")
        filter = request.args.get("filter")
        id = request.args.get("id")
        trasactionIdId = request.args.get("trasactionIdId")
        stat = request.args.get("stat")
        top = request.args.get("top")
        rated = request.args.get("rated")
        download = request.args.get("download")
        username = request.args.get("username")
        all = request.args.get("all")
        seq = request.args.get("seq")
        affiliateorders = request.args.get("affiliateorders")
        

        if fromdate is not None and todate is not None and filter is not None:
            list = ordersRepository.getFilteredOrders(fromdate, todate)
            df = pd.DataFrame(list)
            date_format = "%Y-%m-%d"  # Adjust as needed for your preferred format

            # Convert datetime columns to desired format before exporting
            for col in df.select_dtypes(include="datetime64[ns]"):
                df[col] = df[col].dt.strftime(date_format)

            df.to_csv("data.csv", index=False, date_format=date_format)

            with open("data.csv", "r") as csvfile:
                csv_data = csvfile.read()
            response = make_response(csv_data)
            response.headers["Content-Type"] = "text/csv"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.csv" % "filtered.csv"
            )
            return response
        if download is not None and seq is not None:
            order = ordersRepository.getOrderBytrasactionId(seq)

            invoiceName = "INV" + order.trasactionId + ".pdf"
            response = make_response(order.invoiceFile)
            response.headers["Content-Type"] = "application/pdf"
            response.headers["Content-Disposition"] = (
                "inline; filename=%s.pdf" % invoiceName
            )
            return response
        if username is not None and all is not None:
            return jsonify(ordersRepository.getOrdersByUserName(username))
        if rated is not None:
            return jsonify(ordersRepository.getTopRatedProduct())
        if top is not None:
            return jsonify(ordersRepository.getLastOpenOrders())
        if stat is not None:
            result = ordersRepository.getAdminStat()
            return jsonify(result)
        if id is not None:
            result = ordersRepository.getOrderById(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if trasactionIdId is not None:
            result = ordersRepository.getOrderBytrasactionId(trasactionIdId)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        if affiliateorders is not None:
            return jsonify(ordersRepository.getAffiliateOrders())
        elif id is None:
            return jsonify(ordersRepository.getOrders())
        

    def post(self):

        ordersRepository = OrdersRepository()
        data = request.get_json()
        orders = Orders()
        orders.total = data["total"]
        orders.details = data["details"]
        orders.createdBy = data["createdBy"]
        orders.updatedBy = data["updatedBy"]
        orders.asDiscount = data["asDiscount"]
        orders.isActive = data["isActive"]
        orders.id = data["id"]
        orders.createdAt = func.now()
        orders.updatedAt = func.now()
        orders.userId = data["userId"]
        orders.coouponId = data["coouponId"]
        orders.orderStatusId = data["orderStatusId"]
        orders.orderTypeId = data["orderTypeId"]

        result = ordersRepository.createOrder(orders)
        return jsonify({"message": f"{result}"})

    def put(self):
        ordersRepository = OrdersRepository()
        completed = request.args.get("completed")
        cancel = request.args.get("cancel")
        id = request.args.get("id")
        if id is not None and completed is not None:
            return ordersRepository.completedOrder(id)
        if id is not None and cancel is not None:
            return ordersRepository.canceledOrder(id)
        else:

            data = request.get_json()
            orders = Orders()
            orders.id = data["id"]
            orders.paymentStatus = data["paymentStatus"]
            orders.orderStatus = data["orderStatus"]
            orders.details = data["details"]
            orders.total = data["total"]
            orders.updatedBy = data["updatedBy"]
            orders.updatedAt = func.now()

            result = ordersRepository.updateOrder(orders)
            print(result)
            return jsonify({"message": "Orders updated with id {}".format(data["id"])})

    def delete(self):
        ordersRepository = OrdersRepository()
        id = request.args.get("id")
        # if requires_scope("read:admin"):
        if id is not None:
            result = ordersRepository.deleteOrders(id)
            return jsonify({"message": "Orders deleted with id {}".format(id)})
