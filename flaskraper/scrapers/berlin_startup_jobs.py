from bs4 import BeautifulSoup
import requests


def scrap_pages_in_berlinstartupjobs(document):
    """Berlin Startup Jobs 페이지네이션 링크 요소 목록을 반환한다."""
    nav = document.find("ul", class_="bsj-nav")
    if nav is None:
        return []

    return nav.find_all("a", class_="page-numbers")


def scrap_jobs_in_berlinstartupjobs(scrapper):
    """각 페이지에서 제목, 링크, 회사, 설명을 담은 채용 공고 dict 목록을 반환한다."""
    jobs = []

    for page in range(1, scrapper.number_of_pages + 1):
        response = requests.get(
            scrapper.url + f"/page/{page}/",
            headers={"User-Agent": scrapper.user_agent},
        )

        document = BeautifulSoup(response.text, features="lxml")
        job_container = document.find("ul", class_="jobs-list-items")
        if job_container is None:
            continue

        job_list = job_container.find_all("li", class_="bjs-jlid")

        for job_item in job_list:
            job_title = job_item.find("h4", class_="bjs-jlid__h")
            if job_title is None:
                continue

            link_el = job_title.find("a")
            if link_el is None or not link_el.get("href"):
                continue

            company_el = job_item.find("a", class_="bjs-jlid__b")
            description_el = job_item.find("div", class_="bjs-jlid__description")

            jobs.append({
                "title": job_title.text.strip(),
                "link": link_el["href"],
                "description": description_el.text.strip() if description_el else "",
                "company": company_el.text.strip() if company_el else "",
            })

    return jobs
