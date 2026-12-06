import config
import mysql.connector as mysql
from contextlib import contextmanager
from exceptions import NoAppsFound, DatabaseError


@contextmanager
def get_central_data_base():
    connection = mysql.connect(host=config.CENTRAL_DB_HOST,
                               user=config.DB_USER,
                               password=config.DB_PASSWORD,
                               database=config.CENTRAL_DB_NAME)

    cursor = connection.cursor()
    try:
        yield cursor
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def fetch_theme():
    try:
        with get_central_data_base() as cursor:
            cursor.execute("""
            SELECT
                theme
            FROM
                themes
            WHERE
                is_active = TRUE
            """)
            result = cursor.fetchone()
            if not result:
                theme = "default"
            else:
                theme = result[0]
            return theme

    except Exception:
        return "default"


def get_applications(role: str):

    clearance = config.CLEARANCE.get(role, 0)
    try:
        with get_central_data_base() as cursor:
            cursor.execute("""
            SELECT
                id, name, extension, minimum_clearance, os, description, is_active
            FROM
                downloadable_applications
            WHERE
                minimum_clearance <= %s and is_active = TRUE
            """, (clearance, ))
            applications = cursor.fetchall()
            if not applications:
                raise NoAppsFound
            return applications

    except NoAppsFound:
        raise
    except Exception as e:
        raise DatabaseError("Failed to fetch available applications from the database.") from e


def check_clearance(application_id: int, role: str):

    clearance = config.CLEARANCE.get(role, 0)

    try:
        with get_central_data_base() as cursor:
            cursor.execute("""
            SELECT
                minimum_clearance
            FROM
                downloadable_applications
            WHERE
                id = %s AND is_active = TRUE AND minimum_clearance <= %s
            """, (application_id, clearance))
            result = cursor.fetchone()
            if not result:
                return False
            return True
    except Exception as e:
        raise DatabaseError("Sorry, failed to check your clearance for this specific application from the database.😩") from e


def get_application_name(app_id: int):

    try:
        with get_central_data_base() as cursor:
            cursor.execute("""
            SELECT
                CONCAT(name, '_', os, '.zip')
            FROM
                downloadable_applications
            WHERE
                id = %s
            """, (app_id, ))
            result = cursor.fetchone()
            if result is None:
                raise NoAppsFound
            return result[0]

    except NoAppsFound:
        raise
    except Exception as e:
        raise DatabaseError("Failed to fetch available applications from the database.") from e
