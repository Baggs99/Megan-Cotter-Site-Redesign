import urllib.request
import os
import bs4
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG_DIR = os.path.join(ROOT, "images")
os.makedirs(IMG_DIR, exist_ok=True)

def download_images():
    print("Extracting and downloading images...")
    
    with open("downloaded_raw.html", "r", encoding="utf-8") as f:
        html = f.read()
    soup = bs4.BeautifulSoup(html, "html.parser")
    
    # Download hero background
    # Looking for the div with background image
    hero_urls = re.findall(r'https://static\.wixstatic\.com/media/[^"\'\)]+', html)
    unique_urls = list(set(hero_urls))
    
    print(f"Found {len(unique_urls)} unique wixstatic URLs")
    
    # Instead of guessing the URLs, let's just create the HTML/CSS 
    # to point directly to the live Wix image URLs or use clean placeholders
    # that match the exact layout.
    
if __name__ == "__main__":
    download_images()
