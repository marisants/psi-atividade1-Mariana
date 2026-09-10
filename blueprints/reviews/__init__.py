from flask import Blueprint

reviews = Blueprint("reviews", __name__, template_folder = 'templates')

from blueprints.reviews import routes