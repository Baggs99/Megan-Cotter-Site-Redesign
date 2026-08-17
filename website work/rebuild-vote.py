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
header = header.replace('href="vote.html">Vote', 'href="vote.html" class="active">Vote')

# Extract footer
footer_match = re.search(r'<footer>.*?</footer>', index_html, re.DOTALL)
footer = footer_match.group(0)

# Add custom vote styles
custom_styles = """
    /* VOTE SPECIFIC STYLES */
    .nav-menu .active {
      background-color: #a4b4c7; /* matches the lighter blue/gray in screenshot nav */
      color: white !important;
      padding: 8px 15px;
    }
    
    body {
      background-color: #ffffff;
    }
    
    .vote-page {
      padding: 60px 20px;
      max-width: 980px;
      margin: 0 auto;
    }
    
    .page-title {
      font-family: 'Playfair Display', Georgia, serif;
      font-size: 42px;
      font-weight: 500;
      color: var(--wix-text);
      text-align: center;
      margin-bottom: 20px;
      letter-spacing: 1px;
    }
    
    .page-subtitle {
      font-size: 16px;
      color: var(--wix-text-light);
      max-width: 800px;
      margin: 0 auto 50px;
      line-height: 1.6;
      text-align: center;
    }
    
    .vote-cards-container {
      display: flex;
      flex-direction: column;
      gap: 30px;
      max-width: 800px;
      margin: 0 auto;
    }
    
    .vote-card-large {
      background-color: white;
      border: 1px solid var(--wix-text);
      border-left: 8px solid var(--wix-red);
      border-radius: 4px;
      padding: 30px 40px;
      box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    
    .vote-card-large h2 {
      font-family: var(--font-body);
      font-size: 22px;
      font-weight: 600;
      color: var(--wix-text);
      margin-bottom: 20px;
    }
    
    .vote-card-large p {
      font-size: 14px;
      color: var(--wix-text-light);
      line-height: 1.6;
      margin-bottom: 15px;
    }
    
    .vote-card-large a {
      color: var(--wix-blue);
      font-weight: 600;
      text-decoration: underline;
    }
    
    .vote-card-blue {
      background-color: #eaf6fc;
      border: 1px solid var(--wix-text);
      border-radius: 4px;
      padding: 30px 40px;
      box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }
    
    .vote-card-blue h2 {
      font-family: var(--font-body);
      font-size: 20px;
      font-weight: 600;
      color: var(--wix-text);
      margin-bottom: 20px;
    }
    
    .vote-card-blue p {
      font-size: 13px;
      color: var(--wix-text-light);
      line-height: 1.6;
      margin-bottom: 15px;
    }
    
    .vote-card-blue ul {
      margin-left: 20px;
      margin-bottom: 20px;
      font-size: 13px;
      color: var(--wix-text-light);
      line-height: 1.6;
    }
    
    .vote-card-blue a {
      color: var(--wix-blue);
      font-weight: 600;
      text-decoration: underline;
    }
    
    .town-boxes {
      display: flex;
      gap: 15px;
      margin-top: 25px;
    }
    
    .town-box {
      background-color: #f1f1f1;
      border: 1px solid var(--wix-text);
      border-radius: 8px;
      padding: 20px;
      flex: 1;
      font-size: 12px;
      color: var(--wix-text);
      line-height: 1.5;
    }
    
    .town-box a {
      text-decoration: none;
      word-break: break-all;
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
      .town-boxes {
        flex-direction: column;
      }
      .vote-card-large {
        padding: 20px;
      }
      .vote-card-blue {
        padding: 20px;
      }
      .contact-bubble {
        top: auto;
        bottom: 20px;
      }
    }
"""

styles = styles.replace('</style>', custom_styles + '\n  </style>')

vote_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>How To Vote | Representative Megan Cotter</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
  
{styles}
</head>
<body>

{header}

  <a href="mailto:Megan@MeganCotterRI.com" class="contact-bubble">Contact Megan</a>

  <div class="vote-page">
    <h1 class="page-title">How To Vote</h1>
    <p class="page-subtitle">There are 3 ways to vote in the general election on November 3rd, 2026. You can check to make sure you're registered to vote at the link below.</p>
    
    <div class="vote-cards-container">
      
      <!-- Card 1 -->
      <div class="vote-card-large">
        <h2>1. Mail Ballot</h2>
        <p>The deadline for applying to vote by mail in the 11/3 general election is Tuesday 10/13/2026 at 4:00 pm. If you have not applied for a mail ballot by 10/13, then you must vote either early in-person at Town Hall, or at your polling location on election day.</p>
        <p>Mail ballots will be sent to all voters who completed and returned their mail ballot application before the deadline.<br><a href="#">Apply to receive a mail ballot here.</a></p>
        <p><a href="#">Track the status of your application and mail ballot here.</a></p>
        <p>Once you complete you mail ballot, you can drop it off at town hall in a secure dropbox outside or at the Board of Canvassers if during business hours.</p>
      </div>

      <!-- Card 2 -->
      <div class="vote-card-large">
        <h2>2. Early In-Person at Town Hall</h2>
        <p>The next easiest way to vote early is by casting your vote at Town Hall during the early in-person voting period. From Wednesday, October 14 - Monday, November 2 (ends at 4 p.m.) you can vote at the Board of Canvassers located in Town Hall during regular business hours.</p>
        
        <div class="town-boxes">
          <div class="town-box">
            Exeter Board of Canvassers<br>
            Exeter Town Hall<br>
            675 Ten Rod Road<br>
            Exeter, RI 02822<br>
            Phone: (401) 294-2287<br>
            Email: <a href="mailto:canvassers@exeterri.gov">canvassers@exeterri.gov</a><br>
            Hours: 8:30 am - 4:00 pm<br>
            Monday - Friday
          </div>
          <div class="town-box">
            Hopkinton Board of Canvassers<br>
            Hopkinton Town Hall<br>
            One Townhouse Road<br>
            Hopkinton, RI 02833<br>
            Phone: (401) 377-7778<br>
            Email: <a href="mailto:townclerk@hopkintonri.org">townclerk@hopkintonri.org</a><br>
            Hours: 8:30 am - 4:30 pm<br>
            Monday - Friday
          </div>
          <div class="town-box">
            Richmond Board of Canvassers<br>
            Richmond Town Hall<br>
            5 Richmond Townhouse Rd<br>
            Wyoming, RI 02898<br>
            Phone: (401) 539-9000<br>
            Email: <a href="mailto:townclerk@richmondri.com">townclerk@richmondri.com</a><br>
            Hours: 9:00 am - 4:00 pm<br>
            Monday - Friday
          </div>
        </div>
      </div>

      <!-- Card 3 -->
      <div class="vote-card-large">
        <h2>3. On Election Day</h2>
        <p>You can vote at your usual polling location on election day, November 3rd Make sure to check your polling location prior to election day, as they often change. <a href="#">You can confirm your polling location here.</a></p>
        <p>Expect lines on election day and be sure to bring your ID.</p>
      </div>

      <!-- Card 4 -->
      <div class="vote-card-blue">
        <h2>Check Your Voter Registration</h2>
        <p><a href="#">Check Your Voter Registration</a></p>
        <p>If you are not registered to vote, you can <a href="#">register on-line</a>. You will need:</p>
        <ul>
          <li>Your Rhode Island DMV issued driver's license or State ID number</li>
          <li>Your name as it appears on your Rhode Island driver's license or State ID card</li>
          <li>Your date of birth</li>
        </ul>
        <p>Alternatively, you may complete the form without your driver's license or State ID number for paper submission.</p>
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

with open('vote.html', 'w', encoding='utf-8') as f:
    f.write(vote_html)
