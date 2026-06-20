from bs4 import BeautifulSoup
import re

with open('downloaded_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

soup = BeautifulSoup(html, 'html.parser')

links_to_find = [
    "Apply to receive a mail ballot here.",
    "Track the status of your application and mail ballot here.",
    "You can confirm your polling location here.",
    "Check Your Voter Registration",
    "register on-line"
]

for text in links_to_find:
    for a in soup.find_all('a'):
        if a.text and text.lower() in a.text.lower():
            print(f"[{text}] -> {a.get('href')}")
            break
