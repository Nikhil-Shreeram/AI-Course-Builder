import requests
from bs4 import BeautifulSoup
import os
import json

def search_and_scrape_topic(topic: str, num_articles=5): # Increased from 3 to 5
    """
    Uses the Serper.dev API to find relevant links for a topic and then
    scrapes the content of those pages.
    """
    print(f"Searching and scraping for topic: {topic}")
    
    # --- Step 1: Search for links using Serper API ---
    serper_api_key = os.getenv('SERPER_API_KEY')
    if not serper_api_key:
        print("Error: SERPER_API_KEY environment variable not set.")
        return None

    search_url = "https://google.serper.dev/search"
    payload = json.dumps({
        "q": f"{topic} tutorial",
        "num": num_articles # This will now use 5
    })
    headers = {
        'X-API-KEY': serper_api_key,
        'Content-Type': 'application/json'
    }

    try:
        response = requests.post(search_url, headers=headers, data=payload)
        response.raise_for_status()
        search_results = response.json()
        links = [result['link'] for result in search_results.get('organic', [])]
        if not links:
            print("No links found from search API.")
            return None
    except requests.RequestException as e:
        print(f"Error calling search API: {e}")
        return None

    # --- Step 2: Scrape the content from the found links ---
    scraped_content = ""
    scrape_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    for link in links:
        try:
            print(f"Scraping link: {link}")
            article_response = requests.get(link, headers=scrape_headers, timeout=10)
            article_response.raise_for_status()
            
            # Use BeautifulSoup to parse and extract text
            article_soup = BeautifulSoup(article_response.text, 'html.parser')
            
            # Extract text from paragraphs. This is a generic approach.
            paragraphs = article_soup.find_all('p')
            content = "\n".join([p.get_text() for p in paragraphs])
            scraped_content += f"\n\n--- Article from {link} ---\n{content}"
            
        except requests.RequestException as e:
            print(f"Could not scrape {link}: {e}")
            continue

    return scraped_content if scraped_content else None
