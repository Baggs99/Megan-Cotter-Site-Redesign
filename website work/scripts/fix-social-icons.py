import re

html_files = ['index.html', 'meet-megan.html', 'issues.html',
              'get-involved.html', 'vote.html', 'community.html']

# Self-contained, correctly colored brand badges.
fb = ('<a href="https://www.facebook.com/CotterforRI" target="_blank" rel="noopener" '
      'class="social-icon facebook" aria-label="Facebook">'
      '<svg viewBox="0 0 24 24" width="32" height="32" aria-hidden="true">'
      '<path fill="#1877F2" d="M24 12.073C24 5.404 18.627 0 12 0S0 5.404 0 12.073C0 18.1 '
      '4.388 23.094 10.125 24v-8.437H7.078v-3.49h3.047V9.43c0-3.014 1.792-4.682 4.533-4.682 '
      '1.312 0 2.686.236 2.686.236v2.964h-1.513c-1.491 0-1.956.93-1.956 1.886v2.266h3.328l-.532 '
      '3.49h-2.796V24C19.612 23.094 24 18.1 24 12.073z"/>'
      '<path fill="#fff" d="M16.671 15.563l.532-3.49h-3.328V9.807c0-.955.465-1.886 '
      '1.956-1.886h1.513V4.957s-1.374-.236-2.686-.236c-2.741 0-4.533 1.668-4.533 4.682v2.644H7.078v3.49h3.047V24a12.13 '
      '12.13 0 003.75 0v-8.437h2.796z"/></svg></a>')

x = ('<a href="https://twitter.com/CotterforRI" target="_blank" rel="noopener" '
     'class="social-icon twitter" aria-label="X (Twitter)">'
     '<svg viewBox="0 0 24 24" width="32" height="32" aria-hidden="true">'
     '<circle cx="12" cy="12" r="12" fill="#000"/>'
     '<path fill="#fff" d="M13.158 10.775 18.434 5h-1.25l-4.58 5.014L8.946 5H4.727l5.532 '
     '7.882L4.727 19h1.25l4.836-5.295L14.66 19h4.219l-5.722-8.225zm-1.712 1.874-.56-.785-4.46-6.243h1.92l3.6 '
     '5.04.56.785 4.679 6.55h-1.92l-3.819-5.347z"/></svg></a>')

bsky = ('<a href="https://bsky.app/profile/cotterforri.bsky.social" target="_blank" rel="noopener" '
        'class="social-icon bluesky" aria-label="Bluesky">'
        '<svg viewBox="0 0 24 24" width="30" height="30" fill="#1185FE" aria-hidden="true">'
        '<path d="M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.905C2.566 1.07 1.018 1.46.517 '
        '4.383.08 6.91 0 7.309 0 7.526c0 1.378 2.016 2.228 3.513 2.502C1.353 10.22.427 11.233.27 '
        '12.635c-.201 1.815 1.258 2.535 4.364 1.722-.962 1.411-1.012 3.018.665 4.545 1.547 1.41 '
        '4.795.836 6.701-1.503 1.906 2.339 5.154 2.913 6.701 1.503 1.677-1.527 1.627-3.134.665-4.545 '
        '3.106.813 4.565.093 4.364-1.722-.157-1.402-1.083-2.415-3.243-2.607 1.497-.274 3.513-1.124 '
        '3.513-2.502 0-.217-.08-.616-.517-3.143-.501-2.923-2.049-3.313-4.685-1.512C16.046 4.747 '
        '13.087 8.686 12 10.8z"/></svg></a>')

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1) Replace each brand anchor (markup)
    html = re.sub(r'<a [^>]*class="social-icon facebook"[^>]*>.*?</a>', fb, html, flags=re.DOTALL)
    html = re.sub(r'<a [^>]*class="social-icon twitter"[^>]*>.*?</a>', x, html, flags=re.DOTALL)
    html = re.sub(r'<a [^>]*class="social-icon bluesky"[^>]*>.*?</a>', bsky, html, flags=re.DOTALL)

    # 2) Remove the per-brand background color overrides (no longer needed)
    html = re.sub(r'\s*\.social-icon\.(facebook|twitter|bluesky)\s*\{[^}]*\}', '', html)

    # 3) Make the base .social-icon circle transparent (badges are self-colored)
    html = re.sub(
        r'(\.social-icon\s*\{[^}]*?)background-color:\s*var\(--wix-blue\);',
        r'\1background-color: transparent;',
        html, flags=re.DOTALL
    )

    # 4) Remove the white ring around footer icons
    html = re.sub(
        r'(\.footer-social\s+\.social-icon\s*\{[^}]*?)border:\s*1px solid white;',
        r'\1border: none;',
        html, flags=re.DOTALL
    )

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)

    print('updated', file)
