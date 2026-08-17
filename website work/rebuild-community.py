import re

with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# Extract styles
style_match = re.search(r'<style>.*?</style>', index_html, re.DOTALL)
styles = style_match.group(0)

# Extract header
header_match = re.search(r'<header>.*?</header>', index_html, re.DOTALL)
header = header_match.group(0)
# Update active class
header = header.replace('class="active">Home', '>Home')
header = header.replace('href="community.html">Community', 'href="community.html" class="active">Community')

# The user explicitly wanted to ensure the Donate button is red, 
# The header in index.html already has class="nav-donate", 
# which is styled in index.html to be var(--wix-red). Let's make sure it's correct.

# Extract footer
footer_match = re.search(r'<footer>.*?</footer>', index_html, re.DOTALL)
footer = footer_match.group(0)

# Add custom community styles
custom_styles = """
    /* COMMUNITY SPECIFIC STYLES */
    .nav-menu .active {
      background-color: #a4b4c7; /* lighter blue for the active nav */
      color: white !important;
      padding: 8px 15px;
    }
    
    body {
      background-color: #ffffff;
    }
    
    .community-page {
      padding: 60px 20px;
      max-width: 1080px;
      margin: 0 auto;
      text-align: center;
    }
    
    .page-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 42px;
      font-weight: 500;
      color: var(--wix-text);
      text-align: center;
      margin-bottom: 50px;
      letter-spacing: 1px;
    }
    
    .quote-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 30px;
    }
    
    .quote-card {
      background-color: #eaf6fc;
      border: 1px solid var(--wix-text);
      border-left: 8px solid var(--wix-blue);
      border-radius: 4px;
      padding: 30px;
      text-align: left;
      display: flex;
      flex-direction: column;
      box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    
    .quote-card p {
      font-size: 14px;
      color: var(--wix-text);
      line-height: 1.6;
      margin-bottom: 25px;
      flex-grow: 1;
    }
    
    .quote-author {
      font-size: 14px;
      color: var(--wix-text-light);
    }
    
    .contact-bubble {
      position: fixed;
      right: 0;
      top: 350px;
      background-color: #1c52d8;
      color: white;
      padding: 10px 15px;
      border-radius: 20px 0 0 20px;
      font-weight: 600;
      font-size: 14px;
      z-index: 1000;
      box-shadow: -2px 2px 10px rgba(0,0,0,0.2);
    }
    .contact-bubble:hover {
      background-color: #1541b0;
    }
    
    @media (max-width: 900px) {
      .quote-grid {
        grid-template-columns: repeat(2, 1fr);
      }
    }
    
    @media (max-width: 650px) {
      .quote-grid {
        grid-template-columns: 1fr;
      }
      .contact-bubble {
        top: auto;
        bottom: 20px;
      }
    }
"""

styles = styles.replace('</style>', custom_styles + '\n  </style>')

community_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Community | Representative Megan Cotter</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
  
{styles}
</head>
<body>

{header}

  <a href="mailto:Megan@MeganCotterRI.com" class="contact-bubble">Contact Megan</a>

  <div class="community-page">
    <h1 class="page-title">What People Are Saying</h1>
    
    <div class="quote-grid">
      <div class="quote-card">
        <p>"I grew up in Megan's district. It's never easy to run, but it really couldn't have been easy to champion the causes she did in the district she did. Nonetheless, she did so marvelously and she made my hometown proud."</p>
        <div class="quote-author">— Michael Niemeyer, Hopkinton/Westerly</div>
      </div>
      
      <div class="quote-card">
        <p>"Megan understands how to transcend politics by understanding what people need as humans...and what is important to people in rural communities (and I assume other communities as well!)"</p>
        <div class="quote-author">— Chip Heil, Hopkinton</div>
      </div>
      
      <div class="quote-card">
        <p>"I look forward to voting for Megan again because she is dedicated to making our beautiful district a more just, sustainable, and inclusive place to live. I look forward to having an elected official who values me as an LGBTQ+ person, someone who believes in science, someone who works for the people."</p>
        <div class="quote-author">— Dan Fitzgerald, Hopkinton</div>
      </div>
      
      <div class="quote-card">
        <p>"Because you have stood up to those who are trying to tear down our schools."</p>
        <div class="quote-author">— Susan, Hopkinton</div>
      </div>
      
      <div class="quote-card">
        <p>"Because we finally have a representative who listens and responds to the people."</p>
        <div class="quote-author">— Jane, Exeter</div>
      </div>
      
      <div class="quote-card">
        <p>"Megan is a tireless advocate for her constituents. She brings people together to solve real problems."</p>
        <div class="quote-author">— Mark, Richmond</div>
      </div>
    </div>
  </div>

{footer}

  <script>
    document.addEventListener('DOMContentLoaded', function() {{
      var navToggle = document.getElementById('nav-toggle');
      var navMenu = document.getElementById('nav-menu');
      if (navToggle && navMenu) {{
        navToggle.addEventListener('click', function() {{
          navMenu.classList.toggle('active');
        }});
      }}
    }});
  </script>
</body>
</html>"""

with open('community.html', 'w', encoding='utf-8') as f:
    f.write(community_html)
