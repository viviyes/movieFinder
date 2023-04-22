from flask_restplus import fields, Namespace


class User_dto:
    user_auth = Namespace('authentication', description='used for authentication')

    user_login = user_auth.model("login_model", {
        'email': fields.String,
        'password': fields.String
    })

    user_register = user_auth.model("register_model", {
        'email': fields.String,
        'password': fields.String,
        'user_name': fields.String,
        'phone_num': fields.String,
        'image_url': fields.String,
        'question_1': fields.String,
        'question_2': fields.String,
        'question_3': fields.String,
        'answer_1': fields.String,
        'answer_2': fields.String,
        'answer_3': fields.String
    })

    user_forgot_1 = user_auth.model("forgot_model_1", {
        'email': fields.String
    })

    user_forgot_2 = user_auth.model("forgot_model_2", {
        'email': fields.String,
        'answer_1': fields.String,
        'answer_2': fields.String,
        'answer_3': fields.String,
        'new_password': fields.String
    })

    user_model = user_auth.model("login_return_model", {
        'id': fields.Integer,
        'email': fields.String,
        'user_name': fields.String,
        'image_url': fields.String,
        'phone_num': fields.String,
        'register_time' : fields.String
    })

    user_list_model = user_auth.model("user_list_model", {
        'total_number': fields.Integer,
        'users': fields.List(fields.Nested(user_model))
    })

    user_comment_model = user_auth.model("user_comment_model", {
        'id':fields.String,
        'user_name': fields.String,
        'image_url': fields.String
    })


class Movie_dto:
    search = Namespace('search', description='used for search movies')
    movie_model = search.model("movie_model", {
        'id': fields.String,
        'title': fields.String,
        'image': fields.String,
        'stars': fields.String,
        'runtimeStr': fields.String,
        'description': fields.String,
        'genres': fields.String,
        'metacriticRating': fields.String,
        'plot': fields.String,
        'imDbRating': fields.Float,
        'imDbRatingVotes': fields.Integer,
        'contentRating': fields.String
    })

    movie_list_model = search.model("movie_list_model", {
        'total_number': fields.Integer,
        'movies': fields.List(fields.Nested(movie_model))
    })

    search_title = search.model("search_title", {
        'title': fields.String
    })


class User_edit_dto:
    user_edit = Namespace('user_edit', description='used for editing user data')

    edit_user = user_edit.model("edit_user", {
        'user_id': fields.Integer,
        'user_name': fields.String,
        'phone_num': fields.String,
        'old_password': fields.String,
        'new_password': fields.String
    })

    edit_image = user_edit.model("edit_image", {
        'user_id': fields.Integer,
        'image_url': fields.String
    })

    change_password = user_edit.model("change_password", {
        'user_id': fields.Integer,
        'old_password': fields.String,
        'new_password': fields.String
    })

    show_liked_list = user_edit.model("show_liked_list", {
        'user_id': fields.Integer
    })

    add_liked_list = user_edit.model("add_liked_list", {
        'user_id': fields.Integer,
        'movie_id': fields.String
    })

    show_history = user_edit.model("show_history", {
        'user_id': fields.Integer
    })

    history_record = user_edit.model("history_record", {
        'user_id': fields.Integer,
        'watch_time': fields.String,
        'movie': fields.Nested(Movie_dto.movie_model)
    })

    add_history_record = user_edit.model("add_history_record", {
        'user_id': fields.Integer,
        'movie_id': fields.String,
        'image': fields.String
    })

    delete_history_record = user_edit.model("delete_history_record", {
        'user_id': fields.Integer,
        'movie_id': fields.String
    })




class Comment_dto:
    comment = Namespace('comment', description='used for comments')
    comment_model = comment.model("comment_model", {
        'comment': fields.String,
        'movie_id': fields.String,
        'user_id': fields.Integer,
        'imDbRating': fields.Float
    })

    movie_list_model = comment.model("comment_list_model", {
        'total_number': fields.Integer,
        'comments': fields.List(fields.Nested(comment_model))
    })

    add_banned_list_model = comment.model("comment_list_model", {
        'user_id': fields.Integer,
        'banned_user_id': fields.Integer
    })

    show_comment = comment.model("show_comment", {
        'user_id': fields.Integer,
        'movie_id': fields.String
    })

    delete_comment = comment.model("delete_comment", {
        'user_id': fields.Integer,
        'movie_id': fields.String
    })

    show_banned_list = comment.model("show_banned_list", {
        'user_id': fields.Integer
    })


