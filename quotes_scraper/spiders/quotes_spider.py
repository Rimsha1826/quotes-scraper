import scrapy 

class QuotesSpider(scrapy.Spider):
    name = "quotes"  # spider name (run with: scrapy crawl quotes)
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        for quote in response.css("div.quote"):
            yield {
                "Text": quote.css("span.text::text").get(),
                "Author": quote.css("small.author::text").get(),
                "Tags" : quote.css("div.tags a.tag::text").getall(),

            }
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
