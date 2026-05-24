from flaskraper.scrapers.registry import DEFAULT_SCRAPER_ID, get_scraper, list_scrapers
from flaskraper.scrapers.runner import run_scraper


def get_search_context(query="", site=DEFAULT_SCRAPER_ID):
    scraper = get_scraper(site)
    jobs = []

    if query:
        jobs = run_scraper(
            scraper.build_url(query),
            scraper.scrap_pages,
            scraper.scrap_jobs,
        )

    return {
        "query": query,
        "site": scraper.id,
        "site_name": scraper.name,
        "jobs": jobs,
        "scrapers": list_scrapers(),
        "search_placeholder": scraper.search_placeholder,
    }
