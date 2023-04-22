from .. import db


# create the different model for this project. the models here is about the whole data.
# in utils/dto  the model will be marshall to varies model depended on the function
# create table  then add relationship
class user(db.Model):
    # for the user
    __tablename__ = 'user'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    email = db.Column(db.String(100), unique=True)
    user_name = db.Column(db.String(50))
    password = db.Column(db.String(16))
    phone_num = db.Column(db.String(16))
    image_url = db.Column(db.VARCHAR(512))
    register_time = db.Column(db.DATETIME)
    password_forgot_question_1 = db.Column(db.VARCHAR(512))
    password_forgot_answer_1 = db.Column(db.VARCHAR(512))
    password_forgot_question_2 = db.Column(db.VARCHAR(512))
    password_forgot_answer_2 = db.Column(db.VARCHAR(512))
    password_forgot_question_3 = db.Column(db.VARCHAR(512))
    password_forgot_answer_3 = db.Column(db.VARCHAR(512))


class movie(db.Model):
    __tablename__ = 'movie'
    id = db.Column(db.VARCHAR(512), unique=True, primary_key=True)
    title = db.Column(db.VARCHAR(512))
    image = db.Column(db.VARCHAR(512))
    stars = db.Column(db.VARCHAR(512))
    runtimeStr = db.Column(db.VARCHAR(512))
    description = db.Column(db.VARCHAR(512))
    genres = db.Column(db.VARCHAR(512))
    metacriticRating = db.Column(db.VARCHAR(255))
    plot = db.Column(db.VARCHAR(512))
    imDbRating = db.Column(db.Float)
    imDbRatingVotes = db.Column(db.Integer)
    contentRating = db.Column(db.VARCHAR(512))


class stars(db.Model):
    # for the user
    __tablename__ = 'stars'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    family_name = db.Column(db.String(50))
    given_name = db.Column(db.String(50))
    movies = db.Column(db.String(50))
    # movies = db.relationship('movie', backref='cast', secondary="cast_movies")


class comments(db.Model):
    __tablename__ = 'comments'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    comment = db.Column(db.VARCHAR(512))
    movie_id = db.Column(db.VARCHAR(512))
    imDbRating = db.Column(db.Integer)
    user_id = db.Column(db.Integer)


class banned_list(db.Model):
    __tablename__ = 'banned_list'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    user_id = db.Column(db.Integer)
    banned_user_id = db.Column(db.Integer)


class liked_list(db.Model):
    __tablename__ = 'liked_list'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    user_id = db.Column(db.Integer)
    movie_id = db.Column(db.VARCHAR(512),db.ForeignKey('movie.id'))


class history_record(db.Model):
    __tablename__ = 'history_record'
    id = db.Column(db.Integer, unique=True, primary_key=True)
    user_id = db.Column(db.Integer)
    movie_id = db.Column(db.VARCHAR(512),db.ForeignKey('movie.id'))
    watch_time = db.Column(db.DATETIME)
    # image = db.Column(db.VARCHAR(512))
    movie = db.relationship('movie')