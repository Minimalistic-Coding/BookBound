from app.services.bookscraper import scraper
from app.models import Book
from app import db
from sqlalchemy import select, exists

def scrape_data():
	total_books = Book.query.count()

	last_page = (total_books // 20) + 1

	books_gen = []
	for idx in range(last_page, last_page + 6):
		data = scraper(idx)
		books_gen.append(data)

	return books_gen

def save_data(data_gen):
	try:
		for data in data_gen:
			if not data:
				raise ValueError("Scraper returned no data!")

			for book in data:
				book_title = book.get("name")
				book_price = book.get("price")
				book_rating = book.get("rating")
				book_availability = book.get("availability")
				book_description = book.get("description")
				book_cover = book.get("cover")

				existence = db.session.execute(db.select(Book).filter_by(title=book_title)).scalar_one_or_none()

				if not existence:
					book_obj = Book(title=book_title,
									price=book_price,
									rating=book_rating,
									availability=book_availability,
									description=book_description,
									cover=book_cover)
					if book_obj:
						try:
							db.session.add(book_obj)
						except Exception as e:
							print(f"ERROR : {e}")
							continue
			
		db.session.commit()
		print("All Pages Saved Successfully!")
				
	except Exception as e:
		db.session.rollback()
		print(f"ERROR : {e}. No books were saved.")