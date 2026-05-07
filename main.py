# from fastapi import FastAPI
# from scrapper import get_reviews
# from models import ScrapeRequest

# app = FastAPI()

# @app.get("/")
# def home():
#     return {"message": "Review Scraper API!"}


# @app.post("/scrape")
# def scrape(data: ScrapeRequest):
#     reviews = scrape_reviews(data.url, data.max_pages)
#     return {"total_reviews": len(reviews), "reviews": reviews}

# @app.get("reviews/{asin}")
# def get_reviews(asin: str, page: int = 1):
#     base_url = f"https://www.ambitionbox.com/reviews/amazon-reviews{asin}"
#     reviews = scrape_reviews(base_url, page)
#     return {"total_reviews": len(reviews), "reviews": reviews}


# from fastapi import FastAPI
# from scrapper import get_reviews

# app = FastAPI()


# @app.get("/")
# def home():
#     return {"message": "Review Scraper API!"}


# @app.get("/reviews")
# def reviews(page: int = 1):

#     data = get_reviews(page)

#     return {
#         "total_reviews": len(data),
#         "reviews": data
#     }

# main.py

# main.py

# main.py

from fastapi import FastAPI
from scrapper import get_reviews

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "AmbitionBox Review Scraper API Running"
    }


@app.get("/reviews/{page}")
def reviews(page: int):

    return get_reviews(page)