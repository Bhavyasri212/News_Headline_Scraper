from flask import Flask, render_template, jsonify
import requests
from bs4 import BeautifulSoup
from datetime import datetime

app = Flask(__name__)

SECTIONS = {
    "Home": "https://www.bbc.com/news",
    "World": "https://www.bbc.com/news/world",
    "Technology": "https://www.bbc.com/news/technology",
    "Science": "https://www.bbc.com/news/science_and_environment",
    "Business": "https://www.bbc.com/news/business",
}

def scrape_bbc_news():
    all_headlines = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    for section, url in SECTIONS.items():
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            for h2 in soup.find_all("h2"):
                title = h2.get_text(strip=True)
                parent = h2.find_parent("a")
                if parent and parent.get("href"):
                    link = parent["href"]
                    if not link.startswith("http"):
                        link = "https://www.bbc.com" + link
                    all_headlines.append({
                        "Section": section,
                        "Title": title,
                        "Link": link,
                        "Scraped_At": timestamp
                    })
        except:
            continue
    return all_headlines

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/scrape", methods=["GET"])
def scrape():
    headlines = scrape_bbc_news()
    return jsonify(headlines)

if __name__ == "__main__":
    app.run(debug=True)
