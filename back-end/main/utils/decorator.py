
from functools import wraps
from flask import request, make_response,jsonify
from .token import TOKEN
# @token_required
# @token_without
# as the token has some problems, we did not use the decorator as well.


def token_required(f):
    @wraps(f)
    def decorate(*args, **kwargs):
        token = request.headers.get('token')
        if not token:
            resp = make_response(jsonify({'error':'token is missing'}))
            resp.status_code = 401
            return resp

        user = TOKEN.confirm_token(token)

        if not user:
            resp = make_response(jsonify({'error': 'token is invalid'}))
            resp.status_code = 401
            return resp

        return f(*args, **kwargs)
    return decorate()


def token_without(f):
    @wraps(f)
    def decorate(*args, **kwargs):
        user = None
        token = request.headers.get('token')
        if token:
            user = TOKEN.confirm_token(token)

        return f(*args, **kwargs)
    return decorate()
