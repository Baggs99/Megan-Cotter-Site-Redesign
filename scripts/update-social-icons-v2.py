import glob
import re

html_files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

fb_svg = '<svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24"><path d="M14 13.5h2.5l1-4H14v-2c0-1.03 0-2 2-2h1.5V2.14c-.326-.043-1.557-.14-2.857-.14C11.928 2 10 3.657 10 6.7v2.8H7v4h3V22h4v-8.5z"/></svg>'
x_svg = '<svg width="16" height="16" fill="currentColor" viewBox="0 0 24 24"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 22.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'
bsky_svg = '<svg width="28" height="28" fill="currentColor" viewBox="0 0 24 24"><path d="M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.905C2.566 1.07 1.018 1.46.517 4.383.08 6.91 0 7.309 0 7.526c0 1.378 2.016 2.228 3.513 2.502C1.353 10.22.427 11.233.27 12.635c-.201 1.815 1.258 2.535 4.364 1.722-.962 1.411-1.012 3.018.665 4.545 1.547 1.41 4.795.836 6.701-1.503 1.906 2.339 5.154 2.913 6.701 1.503 1.677-1.527 1.627-3.134.665-4.545 3.106.813 4.565.093 4.364-1.722-.157-1.402-1.083-2.415-3.243-2.607 1.497-.274 3.513-1.124 3.513-2.502 0-.217-.08-.616-.517-3.143-.501-2.923-2.049-3.313-4.685-1.512C16.046 4.747 13.087 8.686 12 10.8z"/></svg>'

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # We need to replace the old <a class="social-icon"> tags with new ones that have specific classes
    
    # 1. Facebook
    html = re.sub(
        r'<a [^>]*class="social-icon"[^>]*aria-label="Facebook"[^>]*>.*?</a>',
        f'<a href="https://www.facebook.com/CotterforRI" target="_blank" rel="noopener" class="social-icon facebook" aria-label="Facebook">{fb_svg}</a>',
        html,
        flags=re.DOTALL
    )

    # 2. X (Twitter)
    html = re.sub(
        r'<a [^>]*class="social-icon(?: twitter)?"[^>]*aria-label="X \(Twitter\)"[^>]*>.*?</a>',
        f'<a href="https://twitter.com/CotterforRI" target="_blank" rel="noopener" class="social-icon twitter" aria-label="X (Twitter)">{x_svg}</a>',
        html,
        flags=re.DOTALL
    )

    # 3. Bluesky
    html = re.sub(
        r'<a [^>]*class="social-icon(?: bluesky)?"[^>]*aria-label="Bluesky"[^>]*>.*?</a>',
        f'<a href="https://bsky.app/profile/cotterforri.bsky.social" target="_blank" rel="noopener" class="social-icon bluesky" aria-label="Bluesky">{bsky_svg}</a>',
        html,
        flags=re.DOTALL
    )

    # Inject CSS changes if <style> exists
    # Find .social-icon block
    if '.social-icon.facebook' not in html:
        css_addition = """
    .social-icon.facebook { background-color: var(--wix-blue); }
    .social-icon.twitter { background-color: #000000; }
    .social-icon.bluesky { background-color: transparent; color: var(--wix-blue); }
"""
        html = re.sub(r'(\.social-icon\s*\{[^}]+\})', r'\1' + css_addition, html)

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
