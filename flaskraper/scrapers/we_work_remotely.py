from bs4 import BeautifulSoup
import requests

WE_WORK_REMOTELY_BASE_URL = "https://weworkremotely.com"


def scrap_pages_in_weworkremotely(document):
    """We Work Remotely search results do not use pagination."""
    return [1]


def scrap_jobs_in_weworkremotely(scrapper):
    """각 페이지에서 제목, 링크, 회사, 설명을 담은 채용 공고 dict 목록을 반환한다."""
    jobs = []

    for page in range(1, scrapper.number_of_pages + 1):
        response = requests.get(
            scrapper.url,
            headers={"User-Agent": scrapper.user_agent},
        )

        document = BeautifulSoup(response.text, features="lxml")
        jobs_section = document.find("section", class_="jobs", id="category-2")
        if jobs_section is None:
            continue

        listings = jobs_section.find_all("li", class_="new-listing-container")

        for listing in listings:
            title_el = listing.find("h3", class_="new-listing__header__title")
            if title_el is None:
                continue

            link_el = title_el.find_parent("a")
            if link_el is None or not link_el.get("href"):
                link_el = listing.find("a", href=True)
            if link_el is None or not link_el.get("href"):
                continue

            company_el = listing.find("p", class_="new-listing__company-name")
            description_el = listing.find(
                "p",
                class_=lambda value: value
                and "new-listing__company-headquarters" in value,
            )
            categories = [
                category.get_text(strip=True)
                for category in listing.find_all(
                    "p",
                    class_=lambda value: value
                    and "new-listing__categories__category" in value,
                )
            ]

            description_parts = []
            if description_el:
                description_parts.append(description_el.get_text(strip=True))
            if categories:
                description_parts.append(", ".join(categories))

            href = link_el["href"]
            link = (
                href
                if href.startswith("http")
                else f"{WE_WORK_REMOTELY_BASE_URL}{href}"
            )

            jobs.append({
                "title": title_el.get_text(strip=True),
                "link": link,
                "description": " • ".join(description_parts),
                "company": company_el.get_text(strip=True) if company_el else "",
            })

    return jobs
