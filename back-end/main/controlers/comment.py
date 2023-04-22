from flask_restplus import Namespace, Resource, marshal
from flask import request, make_response, jsonify
from ..models.models import comments, banned_list, user
from ..utils.dto import Comment_dto, User_dto
from .. import db
import json

# comment = Namespace('comment', description='used for comments')
comment = Comment_dto.comment


# comment part: show comment and delete user's own comment and ban someone
@comment.route('/show_comment')
class show_comment(Resource):
    @staticmethod
    @comment.expect(Comment_dto.show_comment)
    def get():
        result = []

        banned_user = banned_list.query.filter_by(user_id=request.args['user_id']).all()
        b_list = []
        if banned_user:
            for i in banned_user:
                b_list.append(int(i.banned_user_id))

        all_results = comments.query.filter_by(movie_id=request.args['movie_id']).all()
        for a_comment in all_results:
            if a_comment.user_id not in b_list:
                comment_user = user.query.filter_by(id=a_comment.user_id).first()
                user_result = marshal(comment_user, User_dto.user_comment_model)
                comment_1 = marshal(a_comment, Comment_dto.comment_model)
                mer_comment = {**comment_1, **user_result}
                result.append(mer_comment)

        # answer = marshal(result, Comment_dto.comment_model)
        response_message = {'comments': result}
        resp = make_response(jsonify(response_message))
        resp.status_code = 200
        return resp


@comment.route('/add_comment')
class add_comment(Resource):
    @staticmethod
    @comment.expect(Comment_dto.comment_model)
    def post():
        comment_data = json.loads(request.data)
        new_comment = comments(comment=comment_data['comment'], movie_id=comment_data['movie_id'],
                               user_id=comment_data['user_id'], imDbRating=comment_data['imDbRating'])
        db.session.add(new_comment)
        db.session.commit()
        # answer = marshal(result, Comment_dto.comment_model)
        resp = make_response(jsonify({'message': "success"}))
        resp.status_code = 200
        return resp


@comment.route('/delete_comment')
class delete_comment(Resource):
    @staticmethod
    @comment.expect(Comment_dto.delete_comment)
    def get():
        del_comment = comments.query.filter_by(user_id=request.args['user_id'],
                                               movie_id=request.args['movie_id']).first()
        if del_comment:
            db.session.delete(del_comment)
            db.session.commit()
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 400
        return resp


@comment.route('/add_banned_list')
class add_banned_list(Resource):
    @staticmethod
    @comment.expect(Comment_dto.add_banned_list_model)
    def get():
        new_ban = banned_list(user_id=request.args['user_id'], banned_user_id=request.args['banned_user_id'])
        db.session.add(new_ban)
        db.session.commit()
        resp = make_response(jsonify({'message': 'success'}))
        resp.status_code = 200
        return resp


@comment.route('/delete_banned_list')
class delete_banned_list(Resource):
    @staticmethod
    @comment.expect(Comment_dto.add_banned_list_model)
    def get():
        delete_ban = banned_list.query.filter_by(user_id=request.args['user_id'],
                                                 banned_user_id=request.args['banned_user_id']).first()
        if delete_ban:
            db.session.delete(delete_ban)
            db.session.commit()
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 400
        return resp


@comment.route('/show_banned_list')
class show_banned_list(Resource):
    @staticmethod
    @comment.expect(Comment_dto.show_banned_list)
    def get():
        ban_list = banned_list.query.filter_by(user_id=request.args['user_id']).all()
        ban_name_list = []
        if ban_list:
            for ban in ban_list:
                banned_name = user.query.filter_by(id=ban.banned_user_id).first()
                ban_name_list.append(marshal(banned_name, User_dto.user_comment_model))

        resp = make_response(jsonify({'user_list': ban_name_list}))
        resp.status_code = 200
        return resp
