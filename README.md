# Web Scraper App

A simple responsive Flask web application that scrapes a webpage and displays:

- The page title
- All `H1` headings
- The first 5 paragraphs
- The first 10 links

The frontend is built with HTML, CSS, and vanilla JavaScript, and it is designed to work well on both desktop and mobile browsers.

## Project Structure

```text
web-scraper-app/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── README.md
```

## Requirements

- Python 3
- `pip`

## Installation

```bash
pip install -r requirements.txt
```

## Run the App

```bash
python app.py
```

The Flask application runs on [http://localhost:5000](http://localhost:5000).

## Deploy on Render

This project is ready to deploy as a permanent web app on Render.

1. Push the project to a GitHub repository.
2. Log in to [Render](https://render.com/) and create a new `Web Service`.
3. Connect your GitHub repository.
4. Use these settings:

```text
Environment: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

5. Deploy the service.

After deployment, Render will give you a public URL for the app. You can also connect a custom domain in the Render dashboard if you want your own website address.

## Local and Production Run Modes

- Local development:

```bash
python app.py
```

- Production hosting:

```bash
gunicorn app:app
```

## Features

- Responsive mobile-first layout
- Scrollable results section with cards
- Loading indicator during scraping
- Error handling for:
  - Invalid URL
  - Website not reachable
  - Timeout

## How It Works

1. Enter a website URL on the homepage.
2. Click `Scrape Website`.
3. The frontend sends a `POST` request to the Flask backend.
4. The backend uses `requests` to fetch the HTML.
5. `BeautifulSoup` parses the page with `html.parser`.
6. The app displays the extracted information in cards.
