import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

bubble_style = """
    .contact-bubble {
      position: fixed;
      right: 20px;
      bottom: 20px;
      background-color: var(--wix-blue);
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

if '.contact-bubble' not in html:
    html = html.replace('</style>', bubble_style + '</style>')
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
