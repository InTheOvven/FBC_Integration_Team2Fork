from flask import Flask
from flask_cors import CORS
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import os

from app.siteCalendar.routes import calendar_bp

app = Flask(__name__)
#Gonna comment this out, the following line will get this among other things from config.py in root folder
#app.config['SECRET_KEY'] = os.getenv("SECRET_KEY")
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)
app.register_blueprint(calendar_bp)
CORS(app)

from app import routes, models