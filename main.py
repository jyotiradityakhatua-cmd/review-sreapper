from fastapi import FastAPI
from scrapper import scrape_reviews
from models import ScrapeRequest

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Review Scraper API!"}


@app.post("/scrape")
def scrape(data: ScrapeRequest):
    reviews = scrape_reviews(data.url, data.max_pages)
    return {"total_reviews": len(reviews), "reviews": reviews}

# @app.get("reviews/{asin}")
# def get_reviews(asin: str, page: int = 1):
#     base_url = f"https://www.ambitionbox.com/reviews/amazon-reviews{asin}"
#     reviews = scrape_reviews(base_url, page)
#     return {"total_reviews": len(reviews), "reviews": reviews}