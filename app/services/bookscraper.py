from bs4 import BeautifulSoup
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import random

def requester(url=None):

	base_url = "https://books.toscrape.com/"

	source_url = base_url

	if url:
		source_url = base_url + url

	try:
		response = requests.get(source_url)
		if response.ok:
			response.encoding = "utf-8"
			return response.text
	except:
		return None

def scraper(page_num):

	local_url = "https://books.toscrape.com"

	soup = BeautifulSoup(requester(), 'lxml')

	total_pages = soup.find("li", class_="current").text.strip()[-2:]

	if 0 < page_num <= int(total_pages):

		page_link = f"catalogue/page-{page_num}.html"

	else:
		print("Page Number input is greater than total pages!")
		return

	response = requester(page_link)

	soup = BeautifulSoup(response, 'lxml')

	if not response:
		return

	all_books = soup.find_all("li", class_="col-xs-6 col-sm-4 col-md-3 col-lg-3")

	all_books = [f"catalogue/{link.a.get('href')}" for link in all_books]

	with ThreadPoolExecutor() as exe:
		print(f"PAGE-{page_num} | [BOOKS] Fetching {len(all_books)} book pages in parallel...")
		resultant_response = exe.map(requester, all_books)

	for url in resultant_response:
		if not url:
			continue

		book = BeautifulSoup(url, 'lxml')

		try:
			book_info = book.find("div", "col-sm-6 product_main")
			book_name = book_info.h1.text
			book_price = book_info.find('p', class_="price_color").text
			rating = book.find("p", class_="star-rating").get('class')[-1:]
			rating = rating[0]
		except:
			if book_info is None:
				book_name = None
				book_price = None
				availabilty = None
				rating = None

		# Scraping Book's Description:
		try:
			book_description = book.find("div", id="product_description")
			if book_description:
				book_description = book_description.find_next_sibling().text[:-7]
		except:
			book_description = None

		# Scraping Book Image URL
		try:
			book_image = book.find('div', class_="item active").img.get("src")
			if book_image:
				book_image = book_image.split('.')[-2:]
				book_image = ".".join(book_image)
				book_image = local_url + book_image
		except:
			book_image = None

		try:
			float_book_price = float(book_price.split("£")[1])   #'price': '£51.77'
		except:
			float_book_price = None

		try:
			#'rating': 'Three'
			int_rating = None
			match rating:
				case 'One':
					int_rating = 1  
				case 'Two':
					int_rating = 2
				case 'Three':
					int_rating = 3
				case 'Four':
					int_rating = 4
				case 'Five':
					int_rating = 5 
		except:
			int_rating = None

		book_data = {
			'name': book_name,
			'price': float_book_price,
			'rating': int_rating,
			'availability': random.randint(0, 35),
			'description': book_description,
			'cover': book_image
		}

		yield book_data

if __name__ == "__main__":
	data = scraper(2)
	for book in data:
		print(book)