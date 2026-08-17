import glob
import re

html_files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

bubble_css_pattern = re.compile(r'\s*\.contact-bubble\s*\{[^}]*\}\s*\.contact-bubble:hover\s*\{[^}]*\}\s*(?:@media[^\{]+\{\s*\.contact-bubble\s*\{[^}]*\}\s*\})?', re.DOTALL)

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # Remove inline contact-bubble css
    html = bubble_css_pattern.sub('', html)
    
    # Add the bubble html if not exists
    if 'class="contact-bubble"' not in html:
        # insert right before </body>
        html = html.replace('</body>', '  <a href="mailto:Megan@MeganCotterRI.com" class="contact-bubble">Contact Megan</a>\n</body>')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)
