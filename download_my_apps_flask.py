import config
import pathlib
import requests
import nikiforos_i18n
import central_intelligence_db
from exceptions import DatabaseError, NoAppsFound, APIError
from flask import Flask, render_template, send_from_directory, flash, redirect, url_for, session, request, jsonify

PUBLIC_ENDPOINTS = {"monitor_service_health",
                    "static"}

app = Flask(__name__)
app.secret_key = config.FLASK_SECRET_KEY
app.config["SESSION_COOKIE_DOMAIN"] = config.SESSION_COOKIE_DOMAIN
app.config["SESSION_COOKIE_SECURE"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

nikiforos_i18n.init_app(app)

@app.before_request
def protect_routes():
    if request.endpoint not in PUBLIC_ENDPOINTS and not session.get("user_id"):
        flash("You have to log to download my apps.🫪")
        return redirect(config.URL_FOR_AUTH)


def fetch_role():
    try:
        response = requests.get("http://127.0.0.1:5000/api/download_my_apps/give_user_role",
                                cookies=request.cookies,
                                allow_redirects=False,
                                timeout=5)
        if response.status_code != 200:
            flash("Sorry, fetching your clearance status failed and apps will stay hidden...😞")
            role = "unknown"
        else:
            role = response.json()["user_role"]
        return role

    except Exception:
        flash("Sorry, fetching your clearance status failed and apps will stay hidden...😞")
        role = "unknown"
        return role


@app.context_processor
def context_processor():
    no_apps, database_failed = False, False
    theme = central_intelligence_db.fetch_theme()

    try:
        role = fetch_role()
        applications = central_intelligence_db.get_applications(role)

    # I will make a different front end animation for each flag
    except NoAppsFound:
        no_apps = True
        applications = []
    except DatabaseError:
        database_failed = True
        applications = []

    return {
            "theme": theme,
            "applications": applications,
            "role": role,
            "no_apps": no_apps,
            "database_failed": database_failed
            }


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(DatabaseError)
def database_error(e):
    app.logger.exception(e)
    flash(str(e))
    return render_template("database_failure.html"), 500


@app.errorhandler(APIError)
def api_error(e):
    flash(str(e))
    return render_template("no_apps.html"), 500


@app.route("/download_my_apps/monitor_service_health")
def monitor_service_health():
    return jsonify("OK"), 200

@app.route("/")
def follow_me():
    return redirect(url_for("download_my_apps"))


@app.route("/download_my_apps")
def download_my_apps():
    return render_template("download_my_apps.html")


@app.route("/download/<int:app_id>")
def download_this_app(app_id):

    if not central_intelligence_db.check_clearance(app_id, fetch_role()):
        flash("You are not authorized to download this application.🤬")
        return redirect(url_for("download_my_apps"))

    app_name = central_intelligence_db.get_application_name(app_id)

    pathlib.Path(config.DOWNLOADABLE_APPS_DIRECTORY).mkdir(parents=True, exist_ok=True)
    return send_from_directory(
        config.DOWNLOADABLE_APPS_DIRECTORY, str(app_id),
        as_attachment=True,
        download_name=app_name
        )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006, debug=False)