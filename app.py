import os
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

# A short timeout keeps the app responsive when a website is slow or unavailable.
REQUEST_TIMEOUT_SECONDS = 10


def normalize_url(raw_url: str) -> str:
    """Normalize user input into a valid HTTP or HTTPS URL."""
    url = raw_url.strip()
    if not url:
        raise ValueError("Please enter a website URL.")

    if not url.startswith(("http://", "https://")):
        url = f"https://{url}"

    parsed_url = urlparse(url)
    if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
        raise ValueError("Please enter a valid website URL.")

    return url


def scrape_website(url: str) -> dict:
    """Fetch a webpage and extract useful text and links from the DOM."""
    response = requests.get(
        url,
        timeout=REQUEST_TIMEOUT_SECONDS,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (compatible; WebScraperApp/1.0; +https://localhost)"
            )
        },
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Read the main content types requested by the project brief.
    title = soup.title.get_text(strip=True) if soup.title else "No title found"
    headings = [heading.get_text(strip=True) for heading in soup.find_all("h1")]
    paragraphs = [
        paragraph.get_text(strip=True)
        for paragraph in soup.find_all("p")
        if paragraph.get_text(strip=True)
    ][:5]

    links = []
    for link in soup.find_all("a", href=True):
        text = link.get_text(strip=True) or "Untitled link"
        href = link["href"].strip()
        if href:
            links.append({"text": text, "href": href})
        if len(links) == 10:
            break

    return {
        "url": url,
        "title": title,
        "headings": headings,
        "paragraphs": paragraphs,
        "links": links,
    }


@app.route("/", methods=["GET"])
def index():
    """Render the homepage."""
    return render_template("index.html")


@app.route("/scrape", methods=["POST"])
def scrape():
    """Receive a URL, scrape the page, and return JSON results."""
    payload = request.get_json(silent=True) or {}
    raw_url = payload.get("url", "")

    try:
        url = normalize_url(raw_url)
        scraped_data = scrape_website(url)
        return jsonify({"success": True, "data": scraped_data})
    except ValueError as error:
        return jsonify({"success": False, "error": str(error)}), 400
    except requests.exceptions.Timeout:
        return (
            jsonify(
                {
                    "success": False,
                    "error": "The website took too long to respond. Please try again.",
                }
            ),
            408,
        )
    except requests.exceptions.ConnectionError:
        return (
            jsonify(
                {
                    "success": False,
                    "error": "The website could not be reached. Please check the URL.",
                }
            ),
            502,
        )
    except requests.exceptions.HTTPError as error:
        return (
            jsonify(
                {
                    "success": False,
                    "error": f"The website returned an error: {error.response.status_code}.",
                }
            ),
            502,
        )
    except requests.exceptions.RequestException:
        return (
            jsonify(
                {
                    "success": False,
                    "error": "Something went wrong while fetching the website.",
                }
            ),
            500,
        )


if __name__ == "__main__":
    # Use Render's assigned port in production and default to 5000 locally.
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
