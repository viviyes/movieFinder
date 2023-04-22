from flask_restplus import Namespace, Resource, marshal
from flask import request, make_response, jsonify
import json
from ..services.user_auth import *
from ..utils.dto import User_dto
# from ..utils.decorator import token_without, token_required
# from ..utils.token import TOKEN
import datetime
from ..models.models import *
user_auth = User_dto.user_auth


@user_auth.route('/login')
class User_login(Resource):
    @staticmethod
    @user_auth.expect(User_dto.user_login)
    @user_auth.response(200, 'success', model=User_dto.user_model)
    @user_auth.response(400, 'not found')
    # @token_without
    def post():
        result = login_process(json.loads(request.data))
        return result

# @token_required
# @token_without


@user_auth.route('/register')
@user_auth.expect(User_dto.user_register)
class User_register(Resource):
    @staticmethod
    def post():
        user_data = json.loads(request.data)
        response_message = {'message': "failed"}
        if user_data is None:
            resp = make_response(jsonify(response_message))
            resp.status_code = 400
            return resp
        if user_data['email'] == '':
            resp = make_response(jsonify(response_message))
            resp.status_code = 400
            return resp
        if user_data['password'] == '':
            resp = make_response(jsonify(response_message))
            resp.status_code = 400
            return resp
        if user_data['user_name'] == '':
            resp = make_response(jsonify(response_message))
            resp.status_code = 400
            return resp
        # if user_data['email']
        if user.query.filter_by(email=user_data['email']).first():
            resp = make_response(jsonify(response_message))
            resp.status_code = 201
            # print('already had')
            return resp

        data_time = datetime.datetime.now()
        new_user = user(email=user_data['email'], password=user_data['password'], user_name=user_data['user_name'],
                        image_url=user_data['image_url'], password_forgot_question_1=user_data['question_1'],
                        phone_num=user_data['phone_num'], register_time = data_time,
                        password_forgot_answer_1=user_data['answer_1'],
                        password_forgot_question_2=user_data['question_2'],
                        password_forgot_answer_2=user_data['answer_2'],
                        password_forgot_question_3=user_data['question_3'],
                        password_forgot_answer_3=user_data['answer_3'])
        db.session.add(new_user)
        db.session.commit()
        response_message['message'] = 'success'
        resp = make_response(jsonify(response_message))
        resp.status_code = 200
        return resp


# when forget the password, firstly confirm the account is in the database and then return the questions
@user_auth.route('/forgot_password_1')
class forgot_password_1(Resource):
    @staticmethod
    @user_auth.expect(User_dto.user_forgot_1)
    def put():
        email = request.headers['email']
        target = user.query.filter_by(email=email).first()
        if target:
            response_message = {
                'password_forgot_question_1': target.password_forgot_question_1,
                'password_forgot_question_2': target.password_forgot_question_2,
                'password_forgot_question_3': target.password_forgot_question_3
            }
            status_code = 200
        else:
            response_message = {
                'message': "User Not Exist"
            }
            status_code = 201
        resp = make_response(jsonify(response_message))
        resp.status_code = status_code
        return resp


# reconfirm the question and then change the password
@user_auth.route('/forgot_password_2')
class forgot_password_2(Resource):
    @staticmethod
    @user_auth.expect(User_dto.user_forgot_2)
    def post():
        user_data = json.loads(request.data)
        email = user_data['email']
        target = user.query.filter_by(email=email).first()
        if target.password_forgot_answer_1 == user_data['answer_1']:
            if target.password_forgot_answer_2 == user_data['answer_2']:
                if target.password_forgot_answer_3 == user_data['answer_3']:
                    response_message = {
                        'message': "success"
                    }
                    target.password = user_data['new_password']
                    db.session.commit()
                    resp = make_response(jsonify(response_message))
                    resp.status_code = 200
                    return resp
        response_message = {
            'message': "fail"
        }
        resp = make_response(jsonify(response_message))
        resp.status_code = 201
        return resp


# delete the user account if the user would never continue his services.
@user_auth.route('/cancel_user')
class cancel_user(Resource):
    @staticmethod
    @user_auth.response(200, 'success')
    @user_auth.response(400, 'not found')
    def get():
        cancel_account = user.query.filter_by(id=request.args['user_id']).first()
        if cancel_account:
            db.session.delete(cancel_account)
            cancel_liked_list = liked_list.query.filter_by(user_id=request.args['user_id']).all()
            for cancel_liked in cancel_liked_list:
                db.session.delete(cancel_liked)
            cancel_banned_list = banned_list.query.filter_by(user_id=request.args['user_id']).all()
            for cancel_banned in cancel_banned_list:
                db.session.delete(cancel_banned)
            cancel_be_banned_list = banned_list.query.filter_by(banned_user_id=request.args['user_id']).all()
            for cancel_be_banned in cancel_be_banned_list:
                db.session.delete(cancel_be_banned)
            comment_list = comments.query.filter_by(user_id=request.args['user_id']).all()
            for comment in comment_list:
                db.session.delete(comment)
            history_list = history_record.query.filter_by(user_id=request.args['user_id']).all()
            for history in history_list:
                db.session.delete(history)
            db.session.commit()
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 201
        return resp




