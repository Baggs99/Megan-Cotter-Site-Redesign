import glob
import re

html_files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    html = re.sub(
        r'<a href="#" class="social-icon" aria-label="Facebook">',
        r'<a href="https://www.facebook.com/CotterforRI" target="_blank" rel="noopener" class="social-icon" aria-label="Facebook">',
        html
    )

    html = re.sub(
        r'<a href="#" class="social-icon" aria-label="X \(Twitter\)">',
        r'<a href="https://twitter.com/CotterforRI" target="_blank" rel="noopener" class="social-icon" aria-label="X (Twitter)">',
        html
    )

    html = re.sub(
        r'<a href="#" class="social-icon" aria-label="Bluesky">',
        r'<a href="https://bsky.app/profile/cotterforri.bsky.social" target="_blank" rel="noopener" class="social-icon" aria-label="Bluesky">',
        html
    )
    
    # We should also replace the "Meet Megan" link that was href="#" in index.html
    html = re.sub(r'href="#"([^>]*>Meet Megan)', r'href="meet-megan.html"\1', html)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
