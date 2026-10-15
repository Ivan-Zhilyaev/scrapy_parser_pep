import re
from urllib.parse import urlparse

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Паук для парсинга документов PEP."""

    name = 'pep'
    start_urls = ['https://peps.python.org/']
    allowed_domains = [
        urlparse(url).netloc for url in start_urls
    ]

    def parse(self, response):
        """Собирает ссылки на все документы PEP."""
        pep_links = response.css(
            'section#index-by-category '
            'tbody tr td:nth-child(2) a::attr(href)'
        ).getall()

        for pep_link in pep_links:
            yield response.follow(
                pep_link, callback=self.parse_pep
            )

    def parse_pep(self, response):
        """Парсит страницу одного документа PEP."""
        title = response.css('h1.page-title::text').get().strip()
        number = title.split()[1]
        name = re.split(r'[–-]', title, maxsplit=1)[-1].strip()
        status = response.xpath(
            '//dt[contains(., "Status")]'
            '/following-sibling::dd[1]//text()'
        ).get()
        status = status.strip() if status else ''

        yield PepParseItem(
            number=number,
            name=name,
            status=status,
        )
