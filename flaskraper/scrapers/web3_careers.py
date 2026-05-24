import re

from bs4 import BeautifulSoup
import requests

WEB3_CAREERS_BASE_URL = "https://web3.career"


def scrap_pages_in_web3careers(document):
    """Web3 Careers 페이지네이션 링크 요소 목록을 반환한다."""
    nav = document.find("nav", class_="pagy-bootstrap-nav")
    if nav is None:
        return []

    page_numbers = []
    for link in nav.find_all("a", class_="page-link"):
        href = link.get("href", "")
        match = re.search(r"page=(\d+)", href)
        if match:
            page_numbers.append(int(match.group(1)))

    if not page_numbers:
        return [1]

    return list(range(1, max(page_numbers) + 1))


def scrap_jobs_in_web3careers(scrapper):
    """각 페이지에서 제목, 링크, 회사, 설명을 담은 채용 공고 dict 목록을 반환한다."""
    jobs = []

    for page in range(1, scrapper.number_of_pages + 1):
        page_url = scrapper.url if page == 1 else f"{scrapper.url}?page={page}"
        response = requests.get(
            page_url,
            headers={"User-Agent": scrapper.user_agent},
        )

        document = BeautifulSoup(response.text, features="lxml")
        job_rows = document.find_all("tr", class_="table_row")

        for row in job_rows:
            title_el = row.find("h2", class_="my-primary")
            if title_el is None:
                continue

            link_el = title_el.find_parent("a")
            if link_el is None or not link_el.get("href"):
                link_el = row.find("a", attrs={"data-turbo-frame": "job"})
            if link_el is None or not link_el.get("href"):
                continue

            location_tds = row.find_all("td", class_="job-location-mobile")
            company = ""
            location = ""

            if location_tds:
                company_el = location_tds[0].find("h3")
                company = (
                    company_el.text.strip()
                    if company_el
                    else location_tds[0].get_text(strip=True)
                )

            if len(location_tds) > 1:
                location = location_tds[1].get_text(strip=True)

            salary_el = row.find("p", class_="text-salary")
            badges = [
                badge.get_text(strip=True)
                for badge in row.find_all("span", class_="my-badge")
                if badge.get_text(strip=True)
            ]

            description_parts = []
            if location:
                description_parts.append(location)
            if salary_el:
                description_parts.append(salary_el.get_text(strip=True))
            if badges:
                description_parts.append(", ".join(badges))

            href = link_el["href"]
            link = href if href.startswith("http") else f"{WEB3_CAREERS_BASE_URL}{href}"

            jobs.append({
                "title": title_el.text.strip(),
                "link": link,
                "description": " • ".join(description_parts),
                "company": company,
            })

    return jobs
