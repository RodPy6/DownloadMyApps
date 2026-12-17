import os


#  Database Credentials
CENTRAL_DB_HOST = os.environ['CENTRAL_DB_HOST']
DB_USER = os.environ['DB_USER']
DB_PASSWORD = os.environ['DB_PASSWORD']
CENTRAL_DB_NAME = os.environ['CENTRAL_DB_NAME']

#  Flask
FLASK_SECRET_KEY = os.environ['FLASK_SECRET_KEY']
SESSION_COOKIE_DOMAIN = os.environ['SESSION_COOKIE_DOMAIN']
FLASK_HOST = os.environ.get("FLASK_HOST", "0.0.0.0")

#  URLs
URL_FOR_AUTH = os.environ['URL_FOR_AUTH']

#  Paths
DOWNLOADABLE_APPS_DIRECTORY = os.environ.get('DOWNLOADABLE_APPS_DIRECTORY')  #  This path should be the same with AdminSuperpowers!

#  Clearance Levels
CLEARANCE = {"user": 1, "trusted": 2, "admin": 3}