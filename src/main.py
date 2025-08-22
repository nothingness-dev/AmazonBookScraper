from amazon_book_scraper import AmazonScraper
import random
import time

bot = AmazonScraper()

with open("books/links.txt", "r") as datas:
    links = datas.readlines()

for link in links:
    bot.open(link.strip())
    time.sleep(random.uniform(2 , 5))


bot.close()
