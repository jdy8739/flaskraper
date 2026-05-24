from flaskraper.scrapers.registry import DEFAULT_SCRAPER_ID, list_scrapers


def get_home_context():
    return {
        "title": "Flask Scraper",
        "tagline": "Search the web for content to scrape.",
        "search_placeholder": "What do you want to scrape?",
        "scrapers": list_scrapers(),
        "default_site": DEFAULT_SCRAPER_ID,
    }
