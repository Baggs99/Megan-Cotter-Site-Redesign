from bs4 import BeautifulSoup
import re

with open('downloaded_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

links_to_find = [
    "Read more about my proposed sales tax holiday",
    "Check out this article in the Westerly Sun",
    "Read more on School Regionalization",
    "As a legislator and mom, learn how I seek to protect kids from digital harm",
    "Read more on Recreation Grant for Summer Camps",
    "How I am protecting us from price-gouging utilities",
    "Read more about how I am helping seniors"
]

for text in links_to_find:
    # Find a tag containing this text (partially or fully)
    a_tags = soup.find_all('a', string=re.compile(text, re.IGNORECASE))
    if not a_tags:
        # Try searching by full text content of tags
        for a in soup.find_all('a'):
            if a.text and text.lower() in a.text.lower():
                print(f"[{text}] -> {a.get('href')}")
                break
    else:
        print(f"[{text}] -> {a_tags[0].get('href')}")
