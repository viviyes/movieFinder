from flask_restplus import Namespace, Resource, marshal
from flask import request, make_response, jsonify
import json
from ..utils.dto import Movie_dto
from .. import db
# it's for user to edit his own info.
from ..models.models import user, liked_list, movie, history_record
from ..utils.dto import User_edit_dto
import datetime

# in this part, the function is shown as its name
# user_edit = Namespace('edit_user', description='used for editing information')
user_edit = User_edit_dto.user_edit


@user_edit.route('/edit_user')
class edit_user(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.edit_user)
    def post():
        user_data = json.loads(request.data)
        user_id = user_data['user_id']
        target_user = user.query.filter_by(id=user_id).first()
        if user_data['new_password'] != '':
            if user_data['old_password'] == target_user.password:
                target_user.password = user_data['new_password']
            else:
                resp = make_response(jsonify({'message': "password error"}))
                resp.status_code = 201
                return resp
        if user_data['user_name'] != '':
            target_user.user_name = user_data['user_name']
        if user_data['phone_num'] != '':
            target_user.phone_num = user_data['phone_num']
        db.session.commit()
        resp = make_response(jsonify({'message': "success"}))
        resp.status_code = 200
        return resp


@user_edit.route('/edit_image')
class edit_image(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.edit_image)
    def put():
        user_id = request.headers['user_id']
        target_user = user.query.filter_by(id=user_id).first()
        target_user.image_url = request.headers['image_url']
        db.session.commit()
        resp = make_response(jsonify({'message': "success"}))
        resp.status_code = 200
        return resp


@user_edit.route('/show_liked_list')
class show_liked_list(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.show_liked_list)
    def get():
        user_id = request.args['user_id']
        target_user = user.query.filter_by(id=user_id).first()
        user_liked_list = liked_list.query.filter_by(user_id=user_id).all()
        return_list = []
        if user_liked_list:
            for i in user_liked_list:
                result = movie.query.filter_by(id=i.movie_id).first()
                return_list.append(marshal(result, Movie_dto.movie_model))

        response_message = {'user_id': target_user.id,
                            'image_url': target_user.image_url,
                            'user_name': target_user.user_name,
                            'movies': return_list}
        resp = make_response(jsonify(response_message))
        resp.status_code = 200
        return resp


@user_edit.route('/add_liked_list')
class add_liked_list(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.add_liked_list)
    def get():
        # user_id = request.args['user_id']
        # movie_id = request.args['movie_id']
        new_like = liked_list(user_id=request.args['user_id'], movie_id=request.args['movie_id'])
        db.session.add(new_like)
        db.session.commit()
        resp = make_response(jsonify({'message': 'success'}))
        resp.status_code = 200
        return resp


@user_edit.route('/delete_liked_list')
class delete_liked_list(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.add_liked_list)
    def get():
        delete_like = liked_list.query.filter_by(user_id=request.args['user_id'],
                                                 movie_id=request.args['movie_id']).first()
        if delete_like:
            db.session.delete(delete_like)
            db.session.commit()
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 400
        return resp


@user_edit.route('/like_or_not')
class like_or_not(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.add_liked_list)
    def get():
        like_or_not = liked_list.query.filter_by(user_id=request.args['user_id'],
                                                 movie_id=request.args['movie_id']).first()
        if like_or_not:
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 201
        return resp


@user_edit.route('/show_history')
class show_history(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.show_history)
    def get():
        history = history_record.query.filter_by(
            user_id=request.args['user_id']).order_by(-history_record.watch_time).all()

        result = marshal(history, User_edit_dto.history_record)
        if history:
            resp = make_response(jsonify({'movies': result}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 201
        return resp


@user_edit.route('/add_history')
class add_history(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.add_history_record)
    def post():
        history_data = json.loads(request.data)
        history = history_record.query.filter_by(movie_id=history_data['movie_id'],
                                                 user_id=history_data['user_id']).first()
        if history:
            history.watch_time = datetime.datetime.now()
            db.session.commit()
            resp = make_response(jsonify({'message': "success"}))
            resp.status_code = 200
            return resp
        # new_history = history_record(image=history_data['image'], movie_id=history_data['movie_id'],
        #                              user_id=history_data['user_id'], watch_time=datetime.datetime.now())

        result = movie.query.filter_by(id=history_data['movie_id']).first()
        if not result:
            new_movie = movie(id=history_data['movie_id'], title=history_data['title'],
                              image=history_data['image'])
            if history_data['imDbRating']:
                new_movie.imDbRating = history_data['imDbRating']
            if history_data['imDbRatingVotes']:
                new_movie.imDbRatingVotes = history_data['imDbRatingVotes']
            if history_data['year']:
                new_movie.description = history_data['year']
            if history_data['runtimeStr']:
                new_movie.runtimeStr = history_data['runtimeStr']
            if history_data['plot']:
                new_movie.plot = history_data['plot']
            if history_data['stars']:
                new_movie.stars = history_data['stars']
            if history_data['genres']:
                new_movie.genres = history_data['genres']
            if history_data['metacriticRating']:
                new_movie.metacriticRating = history_data['metacriticRating']
            if history_data['contentRating']:
                new_movie.contentRating = history_data['contentRating']

            db.session.add(new_movie)
        new_history = history_record(movie_id=history_data['movie_id'],
                                     user_id=history_data['user_id'], watch_time=datetime.datetime.now())
        db.session.add(new_history)
        db.session.commit()
        resp = make_response(jsonify({'message': "success"}))
        resp.status_code = 200
        return resp


@user_edit.route('/delete_history')
class delete_history(Resource):
    @staticmethod
    @user_edit.expect(User_edit_dto.delete_history_record)
    def get():
        del_history = history_record.query.filter_by(user_id=request.args['user_id'],
                                                     movie_id=request.args['movie_id']).first()
        if del_history:
            db.session.delete(del_history)
            db.session.commit()
            resp = make_response(jsonify({'message': 'success'}))
            resp.status_code = 200
        else:
            resp = make_response(jsonify({'message': 'failed'}))
            resp.status_code = 400
        return resp
