import scrapy

from pep_parse.items import PepParseItem


class PepSpider(scrapy.Spider):
    name = 'pep'
    allowed_domains = ('peps.python.org',)
    start_urls = ['https://peps.python.org/']

    def parse(self, response):
        numerical_url = response.css(
            '#numerical-index a::attr(href)'
        ).get()
        yield response.follow(numerical_url, callback=self.parse_index)

    def parse_index(self, response):
        for row in response.css('table tbody tr'):
            pep_url = row.css('a::attr(href)').get()
            yield response.follow(pep_url, callback=self.parse_pep)

    def parse_pep(self, response):
        name = response.css('h1.page-title::text').get()
        number = response.css(
            'h1.page-title::text'
        ).re_first(r'\d+')
        status = response.xpath(
            'normalize-space('
            '//dt[contains(., "Status")]/following-sibling::dd[1]'
            ')'
        ).get()

        yield PepParseItem(
            number=number,
            name=name,
            status=status,
        )
