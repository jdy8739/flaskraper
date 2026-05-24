from dataclasses import dataclass
from typing import Callable

from flaskraper.scrapers.berlin_startup_jobs import (
    scrap_jobs_in_berlinstartupjobs,
    scrap_pages_in_berlinstartupjobs,
)
from flaskraper.scrapers.web3_careers import (
    scrap_jobs_in_web3careers,
    scrap_pages_in_web3careers,
)
from flaskraper.scrapers.we_work_remotely import (
    scrap_jobs_in_weworkremotely,
    scrap_pages_in_weworkremotely,
)

BuildUrl = Callable[[str], str]
ScrapPages = Callable
ScrapJobs = Callable


@dataclass(frozen=True)
class ScraperConfig:
    id: str
    name: str
    build_url: BuildUrl
    scrap_pages: ScrapPages
    scrap_jobs: ScrapJobs
    search_placeholder: str = "What do you want to scrape?"


DEFAULT_SCRAPER_ID = "berlinstartupjobs"


SCRAPERS: dict[str, ScraperConfig] = {
    "berlinstartupjobs": ScraperConfig(
        id="berlinstartupjobs",
        name="Berlin Startup Jobs",
        build_url=lambda query: f"https://berlinstartupjobs.com/skill-areas/{query}",
        scrap_pages=scrap_pages_in_berlinstartupjobs,
        scrap_jobs=scrap_jobs_in_berlinstartupjobs,
        search_placeholder="Try python, javascript, or typescript",
    ),
    "web3careers": ScraperConfig(
        id="web3careers",
        name="Web3 Careers",
        build_url=lambda query: f"https://web3.career/{query}-jobs",
        scrap_pages=scrap_pages_in_web3careers,
        scrap_jobs=scrap_jobs_in_web3careers,
        search_placeholder="Try python, rust, or solidity",
    ),
    "weworkremotely": ScraperConfig(
        id="weworkremotely",
        name="We Work Remotely",
        build_url=lambda query: (
            f"https://weworkremotely.com/remote-jobs/search?term={query}"
        ),
        scrap_pages=scrap_pages_in_weworkremotely,
        scrap_jobs=scrap_jobs_in_weworkremotely,
        search_placeholder="Try python, react, or design",
    ),
}


def get_scraper(scraper_id: str) -> ScraperConfig:
    return SCRAPERS.get(scraper_id, SCRAPERS[DEFAULT_SCRAPER_ID])


def list_scrapers() -> list[dict[str, str]]:
    return [{"id": scraper.id, "name": scraper.name} for scraper in SCRAPERS.values()]
