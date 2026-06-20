import urllib.request
from bs4 import BeautifulSoup

req = urllib.request.Request(
    'https://megancotterri.com/vote',
    headers={'User-Agent': 'Mozilla/5.0'}
)
with urllib.request.urlopen(req) as response:
    soup = BeautifulSoup(response.read().decode('utf-8'), 'html.parser')
    for a in soup.find_all('a'):
        if a.text and 'polling' in a.text.lower():
            print(a.text, '->', a.get('href'))
