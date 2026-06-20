import re

css = """
.contact-bubble {
  position: fixed;
  right: 20px;
  bottom: 20px;
  background-color: var(--wix-blue, #1c52d8);
  color: white;
  padding: 12px 24px;
  border-radius: 30px;
  font-weight: 600;
  text-decoration: none;
  box-shadow: 0 4px 12px rgba(0,0,0,0.2);
  z-index: 1000;
  transition: background-color 0.3s, transform 0.2s;
  font-size: 15px;
}

.contact-bubble:hover {
  background-color: var(--navy-deep, #0e2350);
  color: white;
  text-decoration: none;
  transform: translateY(-2px);
}
"""

with open('styles.css', 'r', encoding='utf-8') as f:
    content = f.read()

if '.contact-bubble' not in content:
    with open('styles.css', 'a', encoding='utf-8') as f:
        f.write("\n" + css)

# Clean up all inline contact bubble CSS from html files
html_files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    # Broad regex to remove .contact-bubble CSS
    html = re.sub(r'\s*\.contact-bubble\s*\{[^}]+\}', '', html)
    html = re.sub(r'\s*\.contact-bubble:hover\s*\{[^}]+\}', '', html)
    html = re.sub(r'\s*@media\s*\([^)]+\)\s*\{\s*\.contact-bubble\s*\{[^}]+\}\s*\}', '', html)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(html)

