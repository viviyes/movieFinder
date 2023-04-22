from flask_sqlalchemy import SQLAlchemy
from flask import Flask

app = Flask(__name__)
# for connecting to the online database
db_uri = "mysql+pymysql://9900try:9900mars@150.230.10.5:3306/9900"
# set the configuration for the app. especially the keep track of the modifications
app.config['DEBUG'] = True
app.config['SQLALCHEMY_DATABASE_URI']=db_uri
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=True

db = SQLAlchemy(app)


