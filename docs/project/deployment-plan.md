# Deployment Plan — PythonAnywhere

The app is deployed on **PythonAnywhere** (this replaces the earlier Render plan).

**Live site:** https://mahmoud1425.pythonanywhere.com
**Account:** mahmoud1425 · **Python:** 3.10 · **Virtualenv:** cmr-venv

## How it was deployed
1. Created a free Beginner account on pythonanywhere.com.
2. In a Bash console: `git clone https://github.com/mahmoud1425/campus-maintenance-reporter.git`
3. `mkvirtualenv --python=python3.10 cmr-venv` then `pip install Flask`
4. Web tab → Add a new web app → Manual configuration → Python 3.10.
5. Set the virtualenv path to /home/mahmoud1425/.virtualenvs/cmr-venv
6. WSGI file: add the project and src folders to sys.path, set DATABASE to /home/mahmoud1425/campus-maintenance-reporter/data/app.db and SECRET_KEY, then `from webapp import create_app` and `application = create_app()`.
7. Click Reload. The app creates and seeds its SQLite database automatically on first start.

## Updating the live site after a code change
In a PythonAnywhere Bash console: `cd ~/campus-maintenance-reporter && git pull`, then click Reload on the Web tab.

## Renewal note
The free web app is disabled on 10 January 2027 unless renewed: Web tab → "Run until 1 month from today". Renew before the Week 12 demo.
