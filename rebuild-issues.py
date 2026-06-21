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
header = header.replace('href="issues.html">Issues', 'href="issues.html" class="active">Issues')

# Extract footer
footer_match = re.search(r'<footer>.*?</footer>', index_html, re.DOTALL)
footer = footer_match.group(0)

# Add custom issues styles
custom_styles = """
    /* ISSUES SPECIFIC STYLES */
    .nav-menu .active {
      background-color: #ffffff;
      color: var(--wix-blue) !important;
      padding: 8px 15px;
    }
    
    .issues-page {
      padding: 55px 20px 70px;
      max-width: 1040px;
      margin: 0 auto;
      text-align: center;
    }
    .page-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 42px;
      font-weight: 500;
      color: var(--wix-text);
      margin-bottom: 50px;
      letter-spacing: 1px;
    }
    .issues-container {
      display: grid;
      grid-template-columns: repeat(2, minmax(280px, 1fr));
      gap: 34px 38px;
      align-items: stretch;
    }
    .issue-card {
      background-color: white;
      border: 1px solid #7c94b6;
      border-radius: 8px;
      width: 100%;
      min-height: 265px;
      padding: 24px 24px 30px;
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
    }
    .issue-card:last-child {
      grid-column: 1 / -1;
      justify-self: center;
      width: min(100%, 470px);
    }
    .issue-img {
      width: 160px;
      height: 160px;
      border-radius: 50%;
      object-fit: cover;
      margin-bottom: 20px;
    }
    .issue-card h3 {
      font-family: var(--font-body);
      font-size: 18px;
      font-weight: 400;
      color: var(--wix-text);
      line-height: 1.3;
    }
    @media (max-width: 760px) {
      .issues-page {
        padding: 40px 20px 55px;
      }
      .page-title {
        font-size: 36px;
        margin-bottom: 35px;
      }
      .issues-container {
        grid-template-columns: 1fr;
        gap: 26px;
      }
      .issue-card:last-child {
        grid-column: auto;
        width: 100%;
      }
    }
"""

styles = styles.replace('</style>', custom_styles + '\n  </style>')

issues_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Issues | Representative Megan Cotter</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
  
{styles}
</head>
<body>

{header}

  <div class="issues-page">
    <h1 class="page-title">What I Stand For</h1>
    
    <div class="issues-container">
      <div class="issue-card">
        <img src="assets/images/priorities/priority-energy.png" alt="Welcome to Richmond" class="issue-img">
        <h3>Fighting for Schools, Kids and Lower Energy Costs</h3>
      </div>
      
      <div class="issue-card">
        <img src="assets/images/priorities/priority-healthcare.png" alt="Wood River Health" class="issue-img">
        <h3>Protecting our Healthcare</h3>
      </div>
      
      <div class="issue-card">
        <img src="assets/images/priorities/priority-forests.png" alt="Forest boardwalk" class="issue-img">
        <h3>Protecting Our Forests, Farmland and Waters</h3>
      </div>
      
      <div class="issue-card">
        <img src="assets/images/priorities/priority-housing.png" alt="For Sale sign" class="issue-img">
        <h3>Keeping Life in Our Communities Affordable</h3>
      </div>
      
      <div class="issue-card">
        <img src="assets/images/priorities/priority-schools.png" alt="Chariho High School" class="issue-img">
        <h3>Fighting for Strong Public Schools</h3>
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

with open('issues.html', 'w', encoding='utf-8') as f:
    f.write(issues_html)
