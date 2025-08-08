from flask import json, jsonify, request
from flask_restful import Resource
from sqlalchemy import func
from repositories.Transactions.TransactionsRepository import TransactionsRepository
from model.Transactions.transactions import Transactions



class TransactionsController(Resource):
    def get(self):
        transactionsRepository = TransactionsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = transactionsRepository.getTransactionbyId(id)
            json_obj_string = json.dumps(result.__json__())
            return jsonify(json.loads(json_obj_string))
        elif id is None:
            return jsonify(transactionsRepository.getTransactions())

    def post(self):

        transactionsRepository = TransactionsRepository()
        data = request.get_json()
        transactions = Transactions()

        transactions.avaibleBalance = data['avaibleBalance']
        transactions.request_amount = data['request_amount']
        transactions.description = data['description']
        transactions.createdBy = data['createdBy']
        transactions.updatedBy = data['updatedBy']
        transactions.id = data['id']
        transactions.isActive = data['isActive']
        transactions.createdAt = func.now()
        transactions.updatedAt = func.now()
        transactions.mtAccountId = data['mtAccountId']
        transactions.transactionStatusId = data['transactionStatusId']
        transactions.transactionTypeId = data['transactionTypeId']

        result = transactionsRepository.createTransaction(transactions)
        return jsonify({"message": f'{result}'})

    def put(self):
        transactionsRepository = TransactionsRepository()
        data = request.get_json()
        transactions = Transactions()

        transactions.avaibleBalance = data['avaibleBalance']
        transactions.request_amount = data['request_amount']
        transactions.description = data['description']
        transactions.updatedBy = data['updatedBy']
        transactions.id = data['id']
        transactions.isActive = data['isActive']
        transactions.updatedAt = func.now()
        transactions.mtAccountId = data['mtAccountId']
        transactions.transactionStatusId = data['transactionStatusId']
        transactions.transactionTypeId = data['transactionTypeId']

        result = transactionsRepository.updateTransaction(transactions)
        print(result)
        return jsonify({"message": "Transactions updated with id {}".format(data["id"])})

    def delete(self):
        transactionsRepository = TransactionsRepository()
        id = request.args.get('id')
        # if requires_scope("read:admin"):
        if id is not None:
            result = transactionsRepository.deleteTransactions(id)
            return jsonify({"message": "Transactions deleted with id {}".format(id)})
