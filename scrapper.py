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

# from playwright.sync_api import sync_playwright
# from bs4 import BeautifulSoup
# import time
# import random


# def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews{page_no}"

#     reviews = []

#     with sync_playwright() as p:

#         browser = p.chromium.launch(
#             headless=False,
#             slow_mo=500
#         )

#         context = browser.new_context(
#             viewport={"width": 1400, "height": 900},
#             user_agent=(
#                 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/122.0.0.0 Safari/537.36"
#             )
#         )

#         page = context.new_page()

#         try:

#             print("Opening URL...")
#             print(url)

#             page.goto(
#                 url,
#                 timeout=60000,
#                 wait_until="domcontentloaded"
#             )

 
#             time.sleep(random.uniform(5, 8))

      
#             for _ in range(5):

#                 page.mouse.wheel(0, 3000)
#                 time.sleep(2)

#             print("Page Loaded")
#             print("Title:", page.title())

   
#             html = page.content()

     
#             with open("page.html", "w", encoding="utf-8") as f:
#                 f.write(html)

#             soup = BeautifulSoup(html, "html.parser")

  
#             all_divs = soup.find_all("div")
#             # hd = soup._find_all(class_="box")
#             hd = soup.find_all(class_="box")
#             print(hd)

#             print("Total divs:", len(all_divs))

#             for div in all_divs:

#                 text = div.get_text(" ", strip=True)

      
#                 if (
#                     "Likes" in text and
#                     "Dislikes" in text and
#                     len(text) > 200
#                 ):

#                     reviews.append({
#                         "review": text
#                     })

#             browser.close()

#             return {
#                 "success": True,
#                 "page": page_no,
#                 "total_reviews": len(reviews),
#                 "data": reviews
#             }

#         except Exception as e:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


# from playwright.sync_api import sync_playwright
# from playwright.async_api import async_playwright
# import time
# import random


# def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page_no}"

#     reviews = []

#     with sync_playwright() as p:

#         browser = p.chromium.launch(
#             headless=False,
#             slow_mo=300
#         )

#         context = browser.new_context(
#             viewport={"width": 1400, "height": 900},
#             user_agent=(
#                 "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                 "AppleWebKit/537.36 (KHTML, like Gecko) "
#                 "Chrome/122.0.0.0 Safari/537.36"
#             )
#         )

#         page = context.new_page()

#         try:

#             print("Opening:", url)

#             page.goto(
#                 url,
#                 wait_until="domcontentloaded",
#                 timeout=60000
#             )

       
       
#             time.sleep(random.uniform(4, 6))

    
    
#             for _ in range(5):
#                 page.mouse.wheel(0, 2500)
#                 time.sleep(1.5)

      
      
#             cards = page.locator("div[data-testid='review-card']")

#             total = cards.count()

#             print("Total Reviews Found:", total)

#             for i in range(total):

#                 card = cards.nth(i)

#                 try:
#                     rating = card.locator("text=/5").first.inner_text()
#                 except:
#                     rating = ""

#                 try:
#                     likes = card.locator("text=Likes").locator("xpath=..").inner_text()
#                     likes = likes.replace("Likes", "").strip()
#                 except:
#                     likes = ""

#                 try:
#                     dislikes = card.locator("text=Dislikes").locator("xpath=..").inner_text()
#                     dislikes = dislikes.replace("Dislikes", "").strip()
#                 except:
#                     dislikes = ""

#                 reviews.append({
#                     "rating": rating,
#                     "likes": likes,
#                     "dislikes": dislikes
#                 })

#             browser.close()

#             return {
#                 "success": True,
#                 "page": page_no,
#                 "total_reviews": len(reviews),
#                 "data": reviews
#             }

#         except Exception as e:

#             browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


# print(get_reviews(1))



    
# from playwright.async_api import async_playwright
# from bs4 import BeautifulSoup
# import asyncio
# import random
# import re


# async def get_reviews(page_no: int):

#     url = f"https://www.ambitionbox.com/reviews/amazon-reviews?page={page_no}"

#     reviews = []

#     async with async_playwright() as p:

#         browser = await p.chromium.launch(
#             headless=False
#         )

#         page = await browser.new_page()

#         try:

#             print("Opening:", url)

#             await page.goto(
#                 url,
#                 wait_until="networkidle",
#                 timeout=60000
#             )

#             await asyncio.sleep(random.uniform(5, 8))

        
#             for _ in range(8):

#                 await page.mouse.wheel(0, 3000)

#                 await asyncio.sleep(2)

     
#             html = await page.content()

      
#             with open("page.html", "w", encoding="utf-8") as f:
#                 f.write(html)

#             soup = BeautifulSoup(html, "html.parser")

#             text = soup.get_text("\n", strip=True)

        
#             blocks = text.split("Likes")

#             print("Blocks Found:", len(blocks))

#             for block in blocks[1:]:

#                 try:

#                     rating = ""

#                     likes = ""

#                     dislikes = ""

               
#                     rating_match = re.search(
#                         r'(\d\.\d)',
#                         block
#                     )

#                     if rating_match:
#                         rating = rating_match.group(1)

            
#                     if "Dislikes" in block:

#                         likes = block.split(
#                             "Dislikes"
#                         )[0].strip()

             
#                     if "Work Details" in block:

#                         dislikes = block.split(
#                             "Dislikes"
#                         )[1].split(
#                             "Work Details"
#                         )[0].strip()

#                     elif "Helpful Share" in block:

#                         dislikes = block.split(
#                             "Dislikes"
#                         )[1].split(
#                             "Helpful Share"
#                         )[0].strip()

#                     else:

#                         if "Dislikes" in block:
#                             dislikes = block.split(
#                                 "Dislikes"
#                             )[1].strip()

            
#                     likes = likes[:500]
#                     dislikes = dislikes[:500]

#                     if likes or dislikes:

#                         reviews.append({
#                             "rating": rating,
#                             "likes": likes,
#                             "dislikes": dislikes
#                         })

#                 except Exception as e:
#                     print("Parsing Error:", e)

#             await browser.close()

#             return {
#                 "success": True,
#                 "page": page_no,
#                 "total_reviews": len(reviews),
#                 "data": reviews
#             }

#         except Exception as e:

#             await browser.close()

#             return {
#                 "success": False,
#                 "error": str(e)
#             }


from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import asyncio
import random
import re


BASE_URL = (
    "https://www.ambitionbox.com/"
    "reviews/cloud-analogy-reviews?page={}"
)




def clean_text(text: str) -> str:

    text = re.sub(r"\s+", " ", text)

    return text.strip()



def extract_rating(block: str) -> str:
 

   
    match = re.search(
        r"Star\s*([1-5]\.\d)",
        block,
        re.IGNORECASE | re.DOTALL
    )

    if match:
        return match.group(1)

    
    fallback = re.search(
        r"\b([1-5]\.\d)\b",
        block
    )

    if fallback:
        return fallback.group(1)

    return ""



def extract_likes(block: str) -> str:

    likes = ""

    if "Dislikes" in block:

        likes = block.split(
            "Dislikes"
        )[0]


    likes = re.sub(
        r"Star\s*[1-5]\.\d",
        "",
        likes
    )

    categories = [
        "Salary",
        "Company culture",
        "Job security",
        "Promotions",
        "Work-life balance",
        "Skill development",
        "Work satisfaction"
    ]

    for category in categories:
        likes = likes.replace(category, "")

    likes = clean_text(likes)


    likes = likes.lstrip(":").strip()

    return likes[:500]




def extract_dislikes(block: str) -> str:

    dislikes = ""

    if "Dislikes" not in block:
        return dislikes

    try:

        dislikes = block.split(
            "Dislikes"
        )[1]

        stop_words = [
            "Work Details",
            "Helpful Share",
            "Company Response"
        ]

        for word in stop_words:

            if word in dislikes:

                dislikes = dislikes.split(
                    word
                )[0]

        dislikes = clean_text(dislikes)


        dislikes = dislikes.lstrip(":").strip()

        return dislikes[:500]

    except:
        return ""



def extract_detailed_ratings(block: str) -> dict:

    categories = [
        "Salary",
        "Company culture",
        "Job security",
        "Promotions",
        "Work-life balance",
        "Skill development",
        "Work satisfaction"
    ]

    ratings = {}

    for category in categories:

    
        pattern = rf"{re.escape(category)}\s*([1-5]\.\d)"

        match = re.search(
            pattern,
            block,
            re.IGNORECASE
        )

        if match:
            ratings[category] = match.group(1)

    return ratings

def extract_work_details(block: str) -> str:

    match = re.search(
        r"Work Details\s*(.*?)(?:Likes|Dislikes|$)",
        block,
        re.IGNORECASE | re.DOTALL
    )

    if match:

        work_details = match.group(1)

      
        work_details = re.sub(r"\s+", " ", work_details)

        return work_details.strip()

    return ""


def parse_review(block: str):

    return {

        "overall_rating": extract_rating(block),

        "detailed_ratings": extract_detailed_ratings(block),

        "work_details": extract_work_details(block),

        "likes": extract_likes(block),

        "dislikes": extract_dislikes(block)

    }

# async def scrape_multiple_pages(start_page: int = 1, end_page: int = 12):

#     all_reviews = []

#     for page_no in range(start_page, end_page + 1):

#         print(f"\nSCRAPING PAGE {page_no} ")

#         result = await get_reviews(page_no)

#         if result["success"]:

#             all_reviews.extend(result["data"])

#             print(
#                 f"Page {page_no} scraped: "
#                 f"{len(result['data'])} reviews"
#             )

#         else:

#             print(
#                 f"Failed on page {page_no}:",
#                 result["error"]
#             )

     
#         await asyncio.sleep(random.uniform(3, 6))

#     return {
#         "total_pages": end_page - start_page + 1,
#         "total_reviews": len(all_reviews),
#         "data": all_reviews
#     }

async def scrape_multiple_pages():

    page_no = 1

    all_reviews = []

   
    scraped_pages = {}

    while True:

        print(f"\nSCRAPING PAGE {page_no}")

        result = await get_reviews(page_no)

      
        if (
            not result["success"]
            or not result["data"]
        ):

            print(
                f"No data found on page {page_no}. "
                f"Stopping scraper."
            )

            break


        reviews = result["data"]


        scraped_pages[page_no] = reviews

        all_reviews.extend(reviews)

        print(
            f"Page {page_no} scraped: "
            f"{len(reviews)} reviews"
        )

  
        page_no += 1


        await asyncio.sleep(random.uniform(3, 6))

    return {
        "success": True,


        "total_pages_scraped": len(scraped_pages),

 
        "total_reviews": len(all_reviews),

  
        "scraped_pages": scraped_pages,

   
        "data": all_reviews
    }
# class NoMoreDataFound(Exception):
#     pass


# async def scrape_multiple_pages(start_page: int = 1):

#     all_reviews = []


#     pages_with_data = {}

  
#     empty_pages = {}

#     page_no = start_page
#     consecutive_empty_pages = 0

#     while True:

#         print(f"\nSCRAPING PAGE {page_no}")

#         try:
#             result = await get_reviews(page_no)

#             if result["success"] and result["data"]:

#                 reviews = result["data"]

         
#                 consecutive_empty_pages = 0

   
#                 pages_with_data[page_no] = reviews

    
#                 all_reviews.extend(reviews)

#                 print(
#                     f"Page {page_no} scraped: "
#                     f"{len(reviews)} reviews"
#                 )

#             else:

#                 consecutive_empty_pages += 1

         
#                 empty_pages[page_no] = {
#                     "status": "empty",
#                     "data": []
#                 }

#                 print(f"No data found on page {page_no}")

#                 if consecutive_empty_pages >= 2:

#                     raise NoMoreDataFound(
#                         f"No data found for 2 consecutive pages "
#                         f"starting from page {page_no - 1}"
#                     )

#         except Exception as e:

#             print(f"Error on page {page_no}: {e}")


#             if isinstance(e, NoMoreDataFound):
#                 break

#         page_no += 1

#         await asyncio.sleep(random.uniform(3, 6))

#     return {
#         "total_pages_scraped": len(pages_with_data),
#         "total_reviews": len(all_reviews),


#         "data": all_reviews,


#         "pages_with_data": pages_with_data,

#         "empty_pages": empty_pages
#     }


async def get_reviews(page_no: int):

    url = BASE_URL.format(page_no)

    reviews = []

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=False
        )

        page = await browser.new_page()

        try:

            print(f"\nOpening: {url}")

            await page.goto(
                url,
                wait_until="networkidle",
                timeout=60000
            )

            await asyncio.sleep(
                random.uniform(5, 8)
            )

   

            for _ in range(8):

                await page.mouse.wheel(
                    0,
                    3000
                )

                await asyncio.sleep(2)

        

            html = await page.content()

            with open(
                "page.html",
                "w",
                encoding="utf-8"
            ) as f:

                f.write(html)

     

            soup = BeautifulSoup(
                html,
                "html.parser"
            )

            text = soup.get_text(
                "\n",
                strip=True
            )

       

            blocks = text.split("Likes")

            print(
                f"Blocks Found: {len(blocks)}"
            )

        
            for block in blocks[1:]:

                try:

                    review = parse_review(block)

                    if (
                        review["likes"]
                        or review["dislikes"]
                    ):

                        reviews.append(review)

                except Exception as e:

                    print(
                        "Parsing Error:",
                        e
                    )

            await browser.close()

            return {
                "success": True,
                "page": page_no,
                "total_reviews": len(reviews),
                "data": reviews
            }

        except Exception as e:

            await browser.close()

            return {
                "success": False,
                "error": str(e)
            }




# async def main():

#     result = await get_reviews(1)

#     print("\nFINAL RESULT\n")

#     for idx, review in enumerate(
#         result["data"],
#         start=1
#     ):

#         print(
#             f"\nREVIEW {idx} "
#         )

#         print(
#             "Overall Rating:",
#             review["overall_rating"]
#         )

#         print("\nDetailed Ratings:")

#         for key, value in review[
#             "detailed_ratings"
#         ].items():

#             print(f"{key}: {value}")

#         print("\nLikes:")
#         print(review["likes"])

#         print("\nDislikes:")
#         print(review["dislikes"])

# async def main():

#     result = await get_reviews(1)

#     if not result["success"]:

#         print("Failed to fetch reviews:", result["error"])
#         return

#     reviews = result["data"]

#     print("\nFINAL RESULT \n")
#     print(f"Total Reviews: {len(reviews)}\n")

#     for idx, review in enumerate(reviews, start=1):

#         print(f"\n REVIEW {idx}")

#         print(f"Overall Rating: {review.get('overall_rating', '')}")

       
#         print("\nDetailed Ratings:")

#         detailed = review.get("detailed_ratings", {})

#         if detailed:

#             for key, value in detailed.items():
#                 print(f"  {key}: {value}")

#         else:
#             print("  No ratings found")

   
#         work_details = review.get("work_details", "")
#         if work_details:
#             print("\nWork Details:")
#             print(f"  {work_details}")

     
#         print("\nLikes:")
#         print(review.get("likes", ""))

 
#         print("\nDislikes:")
#         print(review.get("dislikes", ""))
async def main():


    result = await scrape_multiple_pages()

    if not result["success"]:

        print("\nFailed to scrape reviews")
        return

    reviews = result["data"]

    print("\n" + "=" * 70)
    print("FINAL SCRAPING RESULT")
    print("=" * 70)

    print(
        f"\nTotal Pages Scraped : "
        f"{result['total_pages_scraped']}"
    )

    print(
        f"Total Reviews Scraped : "
        f"{result['total_reviews']}\n"
    )

    for idx, review in enumerate(reviews, start=1):

        print("\n" + "-" * 70)
        print(f"REVIEW #{idx}")
        print("-" * 70)


        overall_rating = review.get("overall_rating", "N/A")

        print(f"\nOverall Rating: {overall_rating}")


        print("\nDetailed Ratings:")

        detailed = review.get("detailed_ratings", {})

        if detailed:

            for key, value in detailed.items():

                print(f"  • {key}: {value}")

        else:

            print("  No detailed ratings found")


        work_details = review.get("work_details", "")

        if work_details:

            print("\nWork Details:")
            print(f"  {work_details}")


        likes = review.get("likes", "")

        print("\nLikes:")

        if likes:

            print(f"  {likes}")

        else:

            print("  No likes mentioned")


        dislikes = review.get("dislikes", "")

        print("\nDislikes:")

        if dislikes:

            print(f"  {dislikes}")

        else:

            print("  No dislikes mentioned")

    print("\n" + "=" * 70)
    print("SCRAPING COMPLETED")
    print("=" * 70)
if __name__ == "__main__":

    asyncio.run(main())