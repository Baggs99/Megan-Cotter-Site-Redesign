import json

with open('downloaded_raw.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')
links = []
for a in soup.find_all('a'):
    href = a.get('href', '')
    if 'facebook.com' in href.lower() or 'twitter.com' in href.lower() or 'x.com' in href.lower() or 'bsky.app' in href.lower() or 'mailto:' in href.lower():
        links.append({'text': a.text.strip(), 'href': href})
        
print(json.dumps(links, indent=2))
