import urllib.request
from bs4 import BeautifulSoup
import json

req = urllib.request.Request(
    'https://megancotterri.com/',
    headers={'User-Agent': 'Mozilla/5.0'}
)
with urllib.request.urlopen(req) as response:
    soup = BeautifulSoup(response.read().decode('utf-8'), 'html.parser')
    links = []
    for a in soup.find_all('a'):
        href = a.get('href', '')
        text = a.text.strip()
        if 'facebook.com' in href.lower() or 'twitter.com' in href.lower() or 'x.com' in href.lower() or 'bsky.app' in href.lower() or 'mailto:' in href.lower():
            links.append({'text': text, 'href': href})
            
    print(json.dumps(links, indent=2))
