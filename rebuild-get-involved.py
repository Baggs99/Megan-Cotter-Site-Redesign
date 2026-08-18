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
header = header.replace('href="get-involved.html">Get Involved', 'href="get-involved.html" class="active">Get Involved')

# Extract footer
footer_match = re.search(r'<footer>.*?</footer>', index_html, re.DOTALL)
footer = footer_match.group(0)

# Add custom get-involved styles
custom_styles = """
    /* GET INVOLVED SPECIFIC STYLES */
    .nav-menu .active {
      background-color: #a4b4c7; /* matches the lighter blue/gray in screenshot nav */
      color: white !important;
      padding: 8px 15px;
    }
    
    body {
      background-color: #f1f1f1;
    }
    
    .get-involved-page {
      padding: 80px 20px;
      max-width: 980px;
      margin: 0 auto;
      text-align: center;
    }
    
    .page-title {
      font-family: var(--font-heading);
      font-size: 38px;
      font-weight: 500;
      color: var(--wix-text);
      margin-bottom: 20px;
      letter-spacing: 1px;
    }
    
    .page-subtitle {
      font-size: 16px;
      color: var(--wix-text);
      max-width: 800px;
      margin: 0 auto 50px;
      line-height: 1.6;
    }
    
    .action-grid-3 {
      display: flex;
      justify-content: center;
      gap: 20px;
      flex-wrap: wrap;
      margin-bottom: 50px;
    }
    
    .action-card {
      background-color: white;
      border: 1px solid var(--wix-text);
      border-left: 5px solid var(--wix-blue);
      border-radius: 4px;
      width: 100%;
      max-width: 280px;
      padding: 30px 20px;
      text-align: center;
      display: flex;
      flex-direction: column;
      box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    
    .action-card h3 {
      font-family: var(--font-body);
      font-size: 20px;
      font-weight: 400;
      color: var(--wix-text);
      margin-bottom: 20px;
    }
    
    .action-card p {
      font-size: 13px;
      color: var(--wix-text);
      line-height: 1.5;
      margin-bottom: 25px;
      flex-grow: 1;
    }
    
    .btn-solid-red {
      display: inline-block;
      background-color: var(--wix-red);
      color: white;
      text-align: center;
      padding: 10px 30px;
      border-radius: 25px;
      font-weight: 600;
      font-family: var(--font-body);
      font-size: 14px;
      transition: background-color 0.2s;
    }
    
    .btn-solid-red:hover {
      background-color: var(--wix-red-dark);
      color: white;
    }
    
    .contact-link {
      font-size: 14px;
      font-weight: 600;
      color: var(--wix-text);
    }
    
    .contact-link a {
      color: var(--wix-blue);
      text-decoration: underline;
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
    
    @media (max-width: 800px) {
      .contact-bubble {
        top: auto;
        bottom: 20px;
      }
    }
"""

styles = styles.replace('</style>', custom_styles + '\n  </style>')

get_involved_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Get Involved | Representative Megan Cotter</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
  
{styles}
</head>
<body>

{header}

  <a href="mailto:Megan@MeganCotterRI.com" class="contact-bubble">Contact Megan</a>

  <div class="get-involved-page">
    <h1 class="page-title">Get Involved</h1>
    <p class="page-subtitle">We can't win this campaign alone! Our democracy is stronger when we all participate. Thank you to everyone who has stepped up to help bring change to the Rhode Island State House.</p>
    
    <div class="action-grid-3">
      <div class="action-card">
        <h3>Volunteer</h3>
        <p>Help us reach voters with our message of strengthening our community and fighting for working families.</p>
        <div><a href="#" class="btn-solid-red">Volunteer</a></div>
      </div>
      
      <div class="action-card">
        <h3>Join Our Email List</h3>
        <p>Stay up-to-date on our campaign. Sign up to receive email updates from the campaign trail!</p>
        <div><a href="#signup-form" class="btn-solid-red">Subscribe</a></div>
      </div>
      
      <div class="action-card">
        <h3>Make a Donation</h3>
        <p>We won't take money from corporate PACs, fossil fuel interests or the NRA. We rely on donations from people like you.</p>
        <div><a href="https://secure.actblue.com/donate/friends-of-megan-cotter" target="_blank" class="btn-solid-red">Donate</a></div>
      </div>
    </div>
    
    <p class="contact-link">Please reach out with your ideas and questions! Contact me at <a href="mailto:Megan@megancotterri.com">Megan@megancotterri.com →</a></p>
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

with open('get-involved.html', 'w', encoding='utf-8') as f:
    f.write(get_involved_html)
