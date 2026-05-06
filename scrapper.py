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
from playwright.sync_api import sync_playwright
import time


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

def scrape_reviews(base_url: str, max_scrolls: int = 20):
    all_reviews = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  
        page = browser.new_page()

        page.goto(base_url, timeout=60000)
        page.wait_for_timeout(5000)

        for i in range(max_scrolls):
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(3000)

            review_cards = page.query_selector_all("div")
            print("Total divs:", len(review_cards))

           
            for card in review_cards:
                text = card.inner_text().strip()
                if len(text) > 100 and "Helpful" in text:
                    all_reviews.append({"text": text})

            print(f"Scroll {i}: {len(all_reviews)} collected")

        browser.close()

    return all_reviews


            




