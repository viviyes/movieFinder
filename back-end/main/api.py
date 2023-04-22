from flask import Blueprint
from flask_restplus import Api
from .controlers.user import user_auth
# from .utils.dto import User_dto
from .controlers.user_edit import user_edit
from .controlers.search import search
from .controlers.comment import comment
blueprint = Blueprint("api", __name__)

api = Api(
    blueprint,
    title="movie finder api",
    version='2.3',
    description='it is for the movie finder backend',
    authorizations={
        "apiKey": {
            "type": "apiKey",
            "name": "token_for_authorization",
            "in": "header"
        }
    },
    security="apiKey"
)
# user_auth = User_dto.user_auth
api.add_namespace(user_auth, '/user_auth')
api.add_namespace(user_edit, '/user_edit')
api.add_namespace(search, '/movie_search')
api.add_namespace(comment, '/comment')



