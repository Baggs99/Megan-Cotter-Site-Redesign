import glob
import re

html_files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # For Facebook
    html = re.sub(
        r'<a[^>]+href="[^"]*"[^>]*class="social-icon"[^>]*>.*?<svg[^>]*class="lucide-facebook".*?</a>',
        r'<a href="https://www.facebook.com/CotterforRI" target="_blank" rel="noopener" class="social-icon" aria-label="Facebook">\n            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-facebook"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>\n          </a>',
        html,
        flags=re.DOTALL
    )

    # For Twitter/X
    html = re.sub(
        r'<a[^>]+href="[^"]*"[^>]*class="social-icon"[^>]*>.*?<svg[^>]*class="lucide-twitter".*?</a>',
        r'<a href="https://twitter.com/CotterforRI" target="_blank" rel="noopener" class="social-icon" aria-label="Twitter">\n            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-twitter"><path d="M22 4s-.7 2.1-2 3.4c1.6 10-9.4 17.3-18 11.6 2.2.1 4.4-.6 6-2C3 15.5.5 9.6 3 5c2.2 2.6 5.6 4.1 9 4-.9-4.2 4-6.6 7-3.8 1.1 0 3-1.2 3-1.2z"/></svg>\n          </a>',
        html,
        flags=re.DOTALL
    )

    # For Bluesky
    html = re.sub(
        r'<a[^>]+href="[^"]*"[^>]*class="social-icon"[^>]*>.*?<svg[^>]*class="lucide-cloud".*?</a>',
        r'<a href="https://bsky.app/profile/cotterforri.bsky.social" target="_blank" rel="noopener" class="social-icon" aria-label="Bluesky">\n            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-cloud"><path d="M17.5 19c-2.5 0-4-1.9-5.5-4-1.5 2.1-3 4-5.5 4-2.8 0-4.5-2.2-4.5-5.5 0-3.3 2.5-6.5 5.5-6.5C10 7 11.5 8.9 12 10.5c.5-1.6 2-3.5 4.5-3.5 3 0 5.5 3.2 5.5 6.5 0 3.3-1.7 5.5-4.5 5.5z"/></svg>\n          </a>',
        html,
        flags=re.DOTALL
    )

    # Email updates
    html = re.sub(r'href="#"([^>]*>Megan@megancotterri\.com)', r'href="mailto:Megan@megancotterri.com"\1', html, flags=re.IGNORECASE)
    html = re.sub(r'href="#"([^>]*>Hello@megancotterri\.com)', r'href="mailto:Hello@megancotterri.com"\1', html, flags=re.IGNORECASE)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
