import re

import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    """Паук для парсинга документов PEP."""

    name = 'pep'
    allowed_domains = ['peps.python.org']
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        """Собирает ссылки на все документы PEP."""
        pep_links = response.css(
            'section#index-by-category tbody tr td:nth-child(2) a::attr(href)'
        ).getall()

        for pep_link in pep_links:
            yield response.follow(
                pep_link, callback=self.parse_pep
            )

    def parse_pep(self, response):
        """Парсит страницу одного документа PEP."""
        # Заголовок вида "PEP 8 – Style Guide for Python Code".
        title = response.css('h1.page-title::text').get().strip()
        # Номер PEP — второе слово в заголовке.
        number = title.split()[1]
        # Название — всё после тире.
        name = re.split(r'[–-]', title, maxsplit=1)[-1].strip()
        # Статус — из блока с полями PEP.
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
