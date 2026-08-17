import re

with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

urls = set(re.findall(r'https://static\.wixstatic\.com/[^"\'\)\s]+', html))
for url in sorted(urls):
    print(url)
