from flaskraper.scrapers.scrapper import Scrapper

DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)


def run_scraper(url, scrap_pages, scrap_jobs, user_agent=DEFAULT_USER_AGENT):
    try:
        scrapper = Scrapper(
            url=url,
            user_agent=user_agent,
            scrap_pages=scrap_pages,
            scrap_jobs=scrap_jobs,
        )

        return (
            scrapper.scrap_website()
            .parse_document()
            .calculate_number_of_pages()
            .find_jobs()
            .get_jobs()
        ) or []
    except Exception:
        return []
