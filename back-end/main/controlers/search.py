from flask_restplus import Namespace, Resource, marshal
from flask import request, make_response, jsonify
from ..utils.dto import Movie_dto
from ..models.models import movie
# search = Namespace('search', description='used for search movies')
search = Movie_dto.search


@search.route('/search_title')
class movie_search(Resource):
    # search the title in the database as it require the similar title
    @staticmethod
    @search.expect(Movie_dto.search_title)
    # @token_without
    def get():
        key_title = request.args['title']
        all_results = movie.query.filter(movie.title.like("%" + key_title + "%") if key_title is not None else "").all()
        response_message = {'movies': marshal(all_results, Movie_dto.movie_model)}
        resp = make_response(jsonify(response_message))
        resp.status_code = 200
        return resp


