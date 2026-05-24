from bs4 import BeautifulSoup
import requests


class Scrapper:
    """Inject site-specific parsers to scrape paginated job listings."""

    def __init__(self, url, user_agent, scrap_pages, scrap_jobs):
        self.url = url
        self.user_agent = user_agent
        self.scrap_pages = scrap_pages
        self.scrap_jobs = scrap_jobs

    def scrap_website(self):
        self.response = requests.get(
            self.url,
            headers={"User-Agent": self.user_agent},
        )
        return self

    def parse_document(self):
        self.document = BeautifulSoup(self.response.text, features="lxml")
        return self

    def calculate_number_of_pages(self):
        length_of_pages = len(self.scrap_pages(self.document))

        if length_of_pages > 1:
            self.number_of_pages = length_of_pages
        else:
            self.number_of_pages = 1

        return self

    def find_jobs(self):
        self.jobs = self.scrap_jobs(self)
        return self

    def get_jobs(self):
        return self.jobs
