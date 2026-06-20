import urllib.request
from bs4 import BeautifulSoup

req = urllib.request.Request(
    'https://megancotterri.com/community',
    headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0'}
)
with urllib.request.urlopen(req, timeout=40) as response:
    html = response.read().decode('utf-8')

soup = BeautifulSoup(html, 'html.parser')

# Wix rich text paragraphs
for p in soup.find_all('p'):
    txt = p.get_text(" ", strip=True)
    if txt and len(txt) > 3:
        print(repr(txt))
