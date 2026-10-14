import scrapy


class PepParseItem(scrapy.Item):
    """Модель документа PEP."""

    number = scrapy.Field()
    name = scrapy.Field()
    status = scrapy.Field()
