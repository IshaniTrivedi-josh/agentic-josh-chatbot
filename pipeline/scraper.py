from langchain_community.document_loaders import PlaywrightURLLoader
from constants import INTENT_TO_URL

def scrape_text(url: str, use_playwright=False) -> str:
    if use_playwright:
        loader = PlaywrightURLLoader(urls=[url], remove_selectors=["header", "footer"])
    else:
        from langchain_community.document_loaders.web_base import WebBaseLoader
        loader = WebBaseLoader(url)
    
    docs = loader.load()
    return " ".join(doc.page_content for doc in docs)

def save_scraped_data():
    for intent, url in INTENT_TO_URL.items():
        use_browser = intent == "job"  # Only use Playwright for job site
        text = scrape_text(url, use_playwright=use_browser)
        with open(f"data/{intent}.txt", "w", encoding="utf-8") as f:
            f.write(text)
