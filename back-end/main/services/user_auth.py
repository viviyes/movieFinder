from ..models.models import user
from flask import make_response, jsonify
from .. import db
from ..utils.dto import User_dto
from flask_restplus import marshal
from ..utils.token import TOKEN
# user login_process. separated from the controlers.


def login_process(user_info):
    # param:   user_info:{"email", "password"}

    response_message = {}
    # user_id = 0
    status_code = 200
    user_data = user.query.filter_by(email=user_info['email']).first()

    if user_data is None:
        response_message['message'] = "user not exist"
        status_code = 201
    else:
        if user_data.password != user_info["password"]:
            response_message['message'] = "password failed"
            status_code = 201
        else:
            user_id = user_data.id
            response_message['token'] = TOKEN.generate_token(user_id)
            response_message['user'] = marshal(user_data, User_dto.user_model)
    resp = make_response(jsonify(response_message))
    resp.status_code = status_code

    return resp



