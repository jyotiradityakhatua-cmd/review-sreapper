# import requests
# from bs4 import BeautifulSoup
# from fake_useragent import UserAgent

# ua= UserAgent()

# Headers = {
#     "User-Agent": ua.random,
#     "Accept-Language": "en-US,en;q=0.9"
# }

# # def get_reviews(url):
# #     response = requests.get(url, headers=Headers)
# #     soup = BeautifulSoup(response.content, "html.parser")
# #     reviews = soup.find_all("div", class_="review")
# #     return reviews

# def get_reviews(product_asin:str, page:int=1):
#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page}"
#     response = requests.get(url, headers=Headers)

#     if response.status_code != 200:
#         return {"error": f"Failed to retrieve reviews. Status code: {response.status_code}, blocked or failed request."}
        
#     soup = BeautifulSoup(response.text, "html.parser")
#     reviews = []
#     review_blocks = soup.select(".review")

#     for review in review_blocks:
#         title = review.select_one(".review-title").get_text(strip=True) if review.select_one(".review-title") else "No Title"
#         rating = review.select_one(".review-rating").get_text(strip=True) if review.select_one(".review-rating") else "No Rating"
#         body = review.select_one(".review-text").get_text(strip=True) if review.select_one(".review-text") else "No Review Text"
#         reviews.append({"title": title.text.strip() if title else "No Title", "rating": rating.text.strip() if rating else "No Rating", "body": body.text.strip() if body else "No Review Text"})
#     return reviews
# from playwright.sync_api import sync_playwright
# import time


# def scrape_reviews(base_url: str, max_pages: int = 50):
#     all_reviews = []

#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=True)
#         page = browser.new_page()

#         for page_num in range(1, max_pages + 1):
#             url = f"{base_url}?page={page_num}"
#             print(f"Scraping: {url}")

#             try:
#                 page.goto(url, timeout=60000)
#                 page.wait_for_selector(".review-content", timeout=10000)
#             except Exception:
#                 print(f"No reviews found on page {page_num}. Ending scrape.")
#                 break

#             review_cards = page.query_selector_all(".review-content")

#             if not review_cards:
#                 print(f"No review cards on page {page_num}. Stopping.")
#                 break

#             for card in review_cards:
#                 try:
#                     text = card.inner_text().strip()
#                     if text:
#                         all_reviews.append({"text": text})
#                 except Exception:
#                     continue

#             time.sleep(2)  

#         browser.close()

#     return all_reviews

# def scrape_reviews(base_url: str, max_scrolls: int = 20):
#     all_reviews = []

#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)  
#         page = browser.new_page()

#         page.goto(base_url, timeout=60000)
#         page.wait_for_timeout(5000)

#         for i in range(max_scrolls):
#             page.mouse.wheel(0, 3000)
#             page.wait_for_timeout(3000)

#             review_cards = page.query_selector_all("div")
#             print("Total divs:", len(review_cards))

           
#             for card in review_cards:
#                 text = card.inner_text().strip()
#                 if len(text) > 100 and "Helpful" in text:
#                     all_reviews.append({"text": text})

#             print(f"Scroll {i}: {len(all_reviews)} collected")

#         browser.close()

#     return all_reviews






#--
# import requests
# from bs4 import BeautifulSoup
# from fake_useragent import UserAgent
# import time

# ua = UserAgent()

# HEADERS = {
#     "User-Agent": ua.random,
#     "Accept-Language": "en-US,en;q=0.9",
# }


# def get_reviews(page: int = 1):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page}"

#     response = requests.get(url, headers=HEADERS)

#     if response.status_code != 200:
#         return {
#             "error": f"Failed request. Status code: {response.status_code}"
#         }

#     soup = BeautifulSoup(response.text, "html.parser")

#     reviews_data = []

  
#     review_cards = soup.select("div.review-card")

#     for card in review_cards:


#         reviewer = card.select_one("h2.review-title")
#         reviewer_name = reviewer.get_text(strip=True) if reviewer else "N/A"

   
#         review_text_tag = card.select_one("div.review-content")
#         review_text = (
#             review_text_tag.get_text(" ", strip=True)
#             if review_text_tag
#             else "N/A"
#         )

    
#         rating_tag = card.select_one("span.rating")
#         rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"


#         meta_tag = card.select_one("span.author-info")
#         meta = meta_tag.get_text(" ", strip=True) if meta_tag else "N/A"


#         reviewer_id = card.get("data-id", "N/A")

#         reviews_data.append({
#             "reviewer_id": reviewer_id,
#             "reviewer_name": reviewer_name,
#             "rating": rating,
#             "meta": meta,
#             "review": review_text
#         })

#     return reviews_data


# if __name__ == "__main__":

#     reviews = get_reviews(1)

#     for r in reviews[:5]:
#         print(r)
            




# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup


# def get_reviews(page: int = 1):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page}"

#     all_reviews = []

#     with sync_playwright() as p:

#         browser = p.chromium.launch(headless=True)

#         page_obj = browser.new_page()

#         page_obj.goto(url, timeout=60000)

#         page_obj.wait_for_timeout(5000)

#         html = page_obj.content()

#         soup = BeautifulSoup(html, "html.parser")

#         # inspect manually if needed
#         # print(soup.prettify()[:5000])

#         review_cards = soup.select("div.review-card")

#         print("Found:", len(review_cards))

#         for card in review_cards:


#             name_tag = card.select_one("h2")
#             name = name_tag.get_text(strip=True) if name_tag else "N/A"


#             review_tag = card.select_one(".review-content")
#             review = review_tag.get_text(" ", strip=True) if review_tag else "N/A"


#             rating_tag = card.select_one(".rating")
#             rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

      
#             review_id = card.get("data-id", "N/A")

#             all_reviews.append({
#                 "reviewer_name": name,
#                 "review_id": review_id,
#                 "rating": rating,
#                 "review": review
#             })

#         browser.close()

#     return all_reviews


# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup


# def get_reviews(page: int = 1):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page}"

#     all_reviews = []

#     with sync_playwright() as p:

#         browser = p.chromium.launch(
#             headless=True,
#             args=[
#                 "--disable-blink-features=AutomationControlled",
#                 "--disable-http2"
#             ]
#         )

#         context = browser.new_context(
#             user_agent=(
#                 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/124.0.0.0 Safari/537.36"
#             ),
#             viewport={"width": 1280, "height": 720},
#             locale="en-US"
#         )

#         page_obj = context.new_page()

#         page_obj.set_extra_http_headers({
#             "Accept-Language": "en-US,en;q=0.9",
#             "Upgrade-Insecure-Requests": "1"
#         })

#         page_obj.goto(
#             url,
#             timeout=60000,
#             wait_until="domcontentloaded"
#         )

#         page_obj.wait_for_timeout(5000)

#         html = page_obj.content()

#         soup = BeautifulSoup(html, "html.parser")

#         review_cards = soup.select("div.review-card")

#         print("Found:", len(review_cards))

#         for card in review_cards:

#             name_tag = card.select_one("h2")
#             name = name_tag.get_text(strip=True) if name_tag else "N/A"

#             review_tag = card.select_one(".review-content")
#             review = review_tag.get_text(" ", strip=True) if review_tag else "N/A"

#             rating_tag = card.select_one(".rating")
#             rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

#             review_id = card.get("data-id", "N/A")

#             all_reviews.append({
#                 "reviewer_name": name,
#                 "review_id": review_id,
#                 "rating": rating,
#                 "review": review
#             })

#         browser.close()

#     return all_reviews


# from fastapi import FastAPI
# from playwright.sync_api import (
#     sync_playwright,
#     TimeoutError as PlaywrightTimeoutError
# )
# from playwright_stealth import stealth_sync
# import random
# import time

# app = FastAPI()


# def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page_no}"

#     with sync_playwright() as p:

#         # Launch browser
#         browser = p.chromium.launch(
#             headless=False,
#             slow_mo=100
#         )

#         # Browser context
#         context = browser.new_context(
#             user_agent=(
#                 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/122.0.0.0 Safari/537.36"
#             ),
#             viewport={"width": 1400, "height": 900}
#         )

#         page = context.new_page()

#         # Anti-bot bypass
#         stealth_sync(page)

#         try:

#             # Random human-like delay
#             time.sleep(random.uniform(2, 5))

#             # Open URL
#             page.goto(
#                 url,
#                 timeout=120000,
#                 wait_until="networkidle"
#             )

#             # Wait for reviews container
#             page.wait_for_selector(
#                 ".review-card",
#                 timeout=30000
#             )

#             # Extract review cards
#             reviews = page.query_selector_all(".review-card")

#             final_data = []

#             for review in reviews:

#                 try:
#                     title = review.query_selector(
#                         ".review-title"
#                     )

#                     rating = review.query_selector(
#                         ".rating"
#                     )

#                     content = review.query_selector(
#                         ".review-description"
#                     )

#                     final_data.append({
#                         "title": title.inner_text().strip() if title else None,
#                         "rating": rating.inner_text().strip() if rating else None,
#                         "content": content.inner_text().strip() if content else None,
#                     })

#                 except Exception as e:
#                     print("Review parse error:", e)

#             browser.close()

#             return {
#                 "success": True,
#                 "total_reviews": len(final_data),
#                 "data": final_data
#             }

#         except PlaywrightTimeoutError:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": "Page load timeout"
#             }

#         except Exception as e:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


# @app.get("/reviews/{page}")
# def reviews(page: int):

#     data = get_reviews(page)

#     return data


# scrapper.py

# from playwright.sync_api import (
#     sync_playwright,
#     TimeoutError as PlaywrightTimeoutError
# )

# import random
# import time


# def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page_no}"

#     with sync_playwright() as p:

#         browser = p.chromium.launch(
#             headless=False,
#             slow_mo=100
#         )

#         context = browser.new_context(
#             user_agent=(
#                 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/122.0.0.0 Safari/537.36"
#             ),
#             viewport={
#                 "width": 1400,
#                 "height": 900
#             }
#         )

#         page = context.new_page()

#         try:

#             # Human-like delay
#             time.sleep(random.uniform(2, 5))

#             # Open page
#             page.goto(
#                 url,
#                 timeout=120000,
#                 wait_until="networkidle"
#             )

#             # Wait for reviews
#             page.wait_for_selector(
#                 ".review-card",
#                 timeout=30000
#             )

#             review_cards = page.query_selector_all(
#                 ".review-card"
#             )

#             reviews = []

#             for card in review_cards:

#                 try:

#                     title = card.query_selector(
#                         ".review-title"
#                     )

#                     rating = card.query_selector(
#                         ".rating"
#                     )

#                     description = card.query_selector(
#                         ".review-description"
#                     )

#                     reviews.append({
#                         "title": title.inner_text().strip() if title else None,
#                         "rating": rating.inner_text().strip() if rating else None,
#                         "description": description.inner_text().strip() if description else None
#                     })

#                 except Exception as e:
#                     print("Card parsing error:", e)

#             browser.close()

#             return {
#                 "success": True,
#                 "page": page_no,
#                 "total_reviews": len(reviews),
#                 "reviews": reviews
#             }

#         except PlaywrightTimeoutError:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": "Page load timeout"
#             }

#         except Exception as e:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


# from playwright.sync_api import (
#     sync_playwright,
#     TimeoutError as PlaywrightTimeoutError
# )

# import time
# import random


# def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page_no}"

#     with sync_playwright() as p:

#         browser = p.chromium.launch(
#             headless=False
#         )

#         context = browser.new_context(
#             user_agent=(
#                 "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/122.0.0.0 Safari/537.36"
#             )
#         )

#         page = context.new_page()

#         try:

#             time.sleep(random.uniform(2, 5))

#             page.goto(
#                 url,
#                 timeout=120000,
#                 wait_until="networkidle"
#             )

#             print(page.title())

#             browser.close()

#             return {
#                 "success": True,
#                 "message": "Page loaded successfully"
#             }

#         except PlaywrightTimeoutError:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": "Timeout error"
#             }

#         except Exception as e:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


# scrapper.py

from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
import time
import random


def get_reviews(page_no: int):

    url = f"https://www.ambitionbox.com/reviews/amazon-reviews{page_no}"

    reviews = []

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )

        context = browser.new_context(
            viewport={"width": 1400, "height": 900},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            )
        )

        page = context.new_page()

        try:

            print("Opening URL...")
            print(url)

            page.goto(
                url,
                timeout=60000,
                wait_until="domcontentloaded"
            )

 
            time.sleep(random.uniform(5, 8))

      
            for _ in range(5):

                page.mouse.wheel(0, 3000)
                time.sleep(2)

            print("Page Loaded")
            print("Title:", page.title())

   
            html = page.content()

     
            with open("page.html", "w", encoding="utf-8") as f:
                f.write(html)

            soup = BeautifulSoup(html, "html.parser")

  
            all_divs = soup.find_all("div")
            # hd = soup._find_all()

            print("Total divs:", len(all_divs))

            for div in all_divs:

                text = div.get_text(" ", strip=True)

      
                if (
                    "Likes" in text and
                    "Dislikes" in text and
                    len(text) < 200
                ):

                    reviews.append({
                        "review": text
                    })

            browser.close()

            return {
                "success": True,
                "page": page_no,
                "total_reviews": len(reviews),
                "data": reviews
            }

        except Exception as e:

            browser.close()

            return {
                "success": False,
                "error": str(e)
            }




    

