import re

with open('vote.html', 'r', encoding='utf-8') as f:
    html = f.read()

links = {
    "Apply to receive a mail ballot here": "https://vote.sos.ri.gov/Home/UpdateVoterRecord?ActiveFlag=3",
    "Track the status of your application and mail ballot here": "https://ballottrax.sos.ri.gov/voter/",
    "Check Your Voter Registration": "https://vote.sos.ri.gov/Home/UpdateVoterRecord?ActiveFlag=0",
    "register on-line": "https://vote.sos.ri.gov/Home/RegistertoVote",
    "confirm your polling location here": "https://vote.sos.ri.gov/Home/PollingPlaces"
}

for text, url in links.items():
    pattern = rf'(<a[^>]*href=")#[^"]*("[^>]*>{re.escape(text)}[^<]*</a>)'
    # Since we don't have the text perfectly matching sometimes, let's just do a string replacement on the entire href
    # Wait, in vote.html, the hrefs are just "#". Let's parse the HTML to replace the hrefs.
    pass

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

for a in soup.find_all('a'):
    if not a.text: continue
    for text, url in links.items():
        if text.lower() in a.text.lower():
            a['href'] = url
            a['target'] = '_blank'
            break

with open('vote.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))
