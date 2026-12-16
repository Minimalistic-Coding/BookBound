# 📚 BookBound — Full-Stack Social Library & Real-Time Messenger

A full-stack social book catalog, REST API, and real-time messaging platform built with **Python, Flask, SQLAlchemy 2.0, Socket.IO, and Bootstrap 5**.

![Library Collection](screenshots/library_home.png)

## ✨ Key Features
- **Real-Time WebSocket Messaging:** Private 1-on-1 chat rooms powered by `Flask-SocketIO`, secured with short-lived JWT connection tokens.
- **Full-Text Search & Indexing:** Integrated `Elasticsearch` search across book titles, descriptions, and user profiles.
- **RESTful API with Token Auth:** Complete JSON API (`/api/books`, `/api/users`, `/api/tokens`) secured with HTTP Basic & Bearer Token authentication and paginated hypermedia responses.
- **Multithreaded Web Scraper CLI:** Custom `BeautifulSoup` + `ThreadPoolExecutor` CLI command (`flask book save`) to scrape and populate catalog data concurrently.
- **Multi-Language Localization (i18n):** Full UI translations supporting **English, Urdu, Arabic, Spanish, and Russian** via `Flask-Babel`.
- **Social Graph & Live Notifications:** User profiles, follower feeds, book reviews/comments with AJAX deletion, and background task/unread message notifications.

## 📸 Preview

| Real-Time WebSocket Chat | Book Details & Reviews |
| :---: | :---: |
| ![Real-Time Chat](screenshots/realtime_chat.png) | ![Book Detail](screenshots/book_detail.png) |

## 🛠️ Tech Stack
- **Backend:** Python, Flask (App Factory + Blueprints), SQLAlchemy 2.0, Flask-Migrate (Alembic), PyJWT
- **Real-Time & Search:** Flask-SocketIO, Elasticsearch, Redis / RQ
- **Frontend:** Jinja2, Bootstrap 5, Vanilla JavaScript (ES6+), Moment.js
- **Scraping:** Requests, BeautifulSoup4, lxml, `concurrent.futures`

## 🚀 Quick Local Setup (Runs Out of the Box)
```bash
git clone https://github.com/Minimalistic-Coding/BookBound.git
cd BookBound
python -m venv .venv
.venv\Scripts\activate        # Windows (use `source venv/bin/activate` on macOS/Linux)
pip install -r requirements.txt
flask db upgrade
flask book save             # Scrapes and populates initial book catalog from BooksToScrape
flask run
```
Open `http://127.0.0.1:5000` in your browser. *(Optional: Configure `ELASTICSEARCH_URL`, `REDIS_URL`, or `MAIL_SERVER` via `.env` to enable full-text search and email features.)*
