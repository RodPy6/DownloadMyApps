import os


# APP HOST
FLASK_HOST = os.environ.get("FLASK_HOST", "0.0.0.0")

CENTRAL_DB_HOST = os.environ['CENTRAL_DB_HOST']
DB_USER = os.environ['DB_USER']
DB_PASSWORD = os.environ['DB_PASSWORD']
CENTRAL_DB_NAME = os.environ['CENTRAL_DB_NAME']

FLASK_SECRET_KEY = os.environ['FLASK_SECRET_KEY']
SESSION_COOKIE_DOMAIN = os.environ['SESSION_COOKIE_DOMAIN']

URL_FOR_AUTH = os.environ['URL_FOR_AUTH']

DOWNLOADABLE_APPS_DIRECTORY = os.environ['DOWNLOADABLE_APPS_DIRECTORY']

CLEARANCE = {"user": 1, "trusted": 2, "admin": 3}