import urllib.request
from bs4 import BeautifulSoup
import re

req = urllib.request.Request(
    'https://megancotterri.com/vote',
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0'}
)

try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        
    soup = BeautifulSoup(html, 'html.parser')
    
    links_to_find = [
        "Apply to receive a mail ballot here.",
        "Track the status of your application and mail ballot here.",
        "You can confirm your polling location here.",
        "Check Your Voter Registration",
        "register on-line"
    ]
    
    for text in links_to_find:
        found = False
        for a in soup.find_all('a'):
            if a.text and text.lower() in a.text.lower():
                print(f"[{text}] -> {a.get('href')}")
                found = True
                break
        if not found:
            print(f"[{text}] -> Not found")
except Exception as e:
    print("Failed to fetch:", e)
