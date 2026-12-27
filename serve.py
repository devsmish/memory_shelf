"""Run Memory Shelf with Waitress on the home network."""

import os

from waitress import serve

from config.wsgi import application

if __name__ == "__main__":
    serve(application, host=os.environ.get("HOST", "127.0.0.1"), port=8000)
