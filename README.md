# Flask Security Demo

A small Flask app used to practice finding and fixing security problems with GitHub's built-in security tools.

## What the app does
- `/user?name=` looks up a user in a SQLite database
- `/ping?host=` checks whether a host is reachable
- `/config` accepts a YAML config in a POST request

## Run it locally
```
pip install -r requirements.txt
python app.py
```
