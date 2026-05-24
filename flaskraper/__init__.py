from pathlib import Path

from flask import Flask, render_template, request

from flaskraper.pages.home import get_home_context
from flaskraper.pages.search import get_search_context
from flaskraper.scrapers.registry import DEFAULT_SCRAPER_ID

ROOT_DIR = Path(__file__).resolve().parent.parent


def create_app():
    app = Flask(__name__, template_folder=str(ROOT_DIR / "templates"))

    @app.route("/")
    def home():
        return render_template("home.html", **get_home_context())

    @app.route("/search")
    def search():
        query = request.args.get("q", "")
        site = request.args.get("site", DEFAULT_SCRAPER_ID)
        return render_template("search.html", **get_search_context(query, site))

    return app
