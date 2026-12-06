# DownloadMyApps

A download page for the apps I build, part of **[nikiforos.vip](https://nikiforos.vip)**. Logged-in users see and download only the apps their role allows.

While building my portfolio project, I created small apps and automations and realized how powerful they can be. Even 10 lines of code can make a task easy that was impossible for someone who isn't into tech. That's why I built this feature: to share my future apps with friends, and to use it as portfolio material as well.


![Download page](screenshots/downloads.png)

## How it works

1. The user must be logged in. The session comes from the platform's [Auth](https://github.com/RodPy6/Auth) service, shared across subdomains.
2. The app asks Auth for the user's role **server-to-server**, forwarding the user's cookie.
3. The role maps to a clearance level: `user = 1`, `trusted = 2`, `admin = 3`.
4. The page lists only active apps whose `minimum_clearance` is at or below the user's level.
5. Every download checks clearance **again on the server**, so hiding an app in the page is never the only protection.

Apps are uploaded and managed from the admin panel ([AdminSuperpowers](https://github.com/RodPy6/AdminSuperpowers)). This service only reads.

## Security decisions

| Risk | How it's handled |
|---|---|
| A user types `/download/<id>` for an app above their level | Clearance is checked in the database on every download request, not just when building the page |
| Path traversal (`../../etc/passwd`) | Files are stored under their numeric database id; the route only accepts integers (`/download/<int:app_id>`) and the filename never comes from the user |
| Auth service unreachable | The role falls back to `unknown` (clearance 0), so nothing is shown or downloadable. The service fails closed |
| Database credentials | A dedicated MariaDB user with `SELECT` only on the tables it needs |

## Downloads

Apps are stored as `.zip` files. Users get a readable name, `Name_OS.zip` (e.g. `PassVault_macOS.zip`), built from the database.

The apps are not signed with a paid developer certificate, so browsers may flag the download and macOS asks for confirmation on first launch (System Settings → Privacy & Security → Open Anyway).


## Screenshots

Uploading and managing apps from the admin dashboard ([AdminSuperpowers](https://github.com/RodPy6/AdminSuperpowers)):

![Admin upload panel](screenshots/admin-upload.png)

## Project structure

```
download_my_apps_flask.py   Routes, session check, role lookup, file serving
central_intelligence_db.py  Read-only queries: app list, clearance check, download name, theme
config.py                   Settings from environment variables
exceptions.py               Custom exceptions
nikiforos_i18n.py           Greek / English translations shared across the platform
```

## Running it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

set -a && . ./.env && set +a
gunicorn -w 2 -b 127.0.0.1:5006 download_my_apps_flask:app
```

The `downloadable_applications` table is created by AdminSuperpowers' `set_up.py`.

### Environment variables

| Variable | Purpose |
|---|---|
| `CENTRAL_DB_HOST`, `CENTRAL_DB_NAME` | Shared platform database |
| `DB_USER`, `DB_PASSWORD` | Read-only database user for this service |
| `FLASK_SECRET_KEY`, `SESSION_COOKIE_DOMAIN` | Must match Auth, so the shared session cookie is accepted |
| `URL_FOR_AUTH` | Where logged-out users are redirected |
| `DOWNLOADABLE_APPS_DIRECTORY` | Absolute path where the app files are stored (shared with AdminSuperpowers) |

## Notes

- The frontend templates are generated with AI tools and are not part of this repository.
