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
header = header.replace('href="meet-megan.html">Meet Megan', 'href="meet-megan.html" class="active">Meet Megan')

# Extract footer
footer_match = re.search(r'<footer>.*?</footer>', index_html, re.DOTALL)
footer = footer_match.group(0)

# Extract scripts
scripts_match = re.search(r'<script>.*?</script>', index_html, re.DOTALL)
scripts = scripts_match.group(0)

# Add custom meet megan styles
custom_styles = """
    /* MEET MEGAN SPECIFIC STYLES */
    .nav-menu .active {
      background-color: white;
      color: var(--wix-blue) !important;
      padding: 8px 15px;
    }
    
    .meet-megan-page {
      padding: 60px 20px;
      max-width: 980px;
      margin: 0 auto;
    }
    .page-title {
      font-family: var(--font-heading);
      font-size: 38px;
      font-weight: 500;
      color: var(--wix-text);
      text-align: center;
      margin-bottom: 50px;
      letter-spacing: 1px;
    }
    .meet-grid {
      display: flex;
      gap: 50px;
    }
    .meet-text {
      flex: 1;
      font-family: var(--font-body);
      font-size: 15px;
      color: var(--wix-text);
      line-height: 1.6;
    }
    .meet-text h2 {
      font-family: var(--font-heading);
      font-size: 22px;
      font-weight: 400;
      margin-bottom: 25px;
      color: var(--wix-text);
    }
    .meet-text p {
      margin-bottom: 20px;
    }
    .meet-text a {
      color: var(--wix-blue);
      text-decoration: underline;
    }
    .meet-sidebar {
      width: 300px;
      flex-shrink: 0;
    }
    .sidebar-photo {
      width: 100%;
      height: auto;
      margin-bottom: 20px;
    }
    .btn-solid-red {
      display: block;
      background-color: var(--wix-red);
      color: white;
      text-align: center;
      padding: 12px;
      border-radius: 25px;
      font-weight: 600;
      margin-bottom: 15px;
      font-family: var(--font-body);
      font-size: 14px;
      transition: background-color 0.2s;
    }
    .btn-solid-red:hover {
      background-color: var(--wix-red-dark);
      color: white;
    }
    .sidebar-text {
      font-size: 13px;
      text-align: center;
      margin-bottom: 25px;
      color: var(--wix-text);
      line-height: 1.4;
      padding: 0 10px;
    }
    .contact-bubble {
      position: fixed;
      right: 0;
      top: 250px;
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
      .meet-grid {
        flex-direction: column;
      }
      .meet-sidebar {
        width: 100%;
        max-width: 400px;
        margin: 0 auto;
        order: -1; /* Move photo to top on mobile */
      }
      .contact-bubble {
        top: auto;
        bottom: 20px;
      }
    }
"""

styles = styles.replace('</style>', custom_styles + '\n  </style>')

meet_megan_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Meet Megan | Representative Megan Cotter</title>
  
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">
  
{styles}
</head>
<body>

{header}

  <a href="mailto:Megan@MeganCotterRI.com" class="contact-bubble">Contact Megan</a>

  <div class="meet-megan-page">
    <h1 class="page-title">Meet Megan</h1>
    
    <div class="meet-grid">
      <div class="meet-text">
        <h2>Dear Neighbor,</h2>
        
        <p>My name is Megan Cotter, and I am the State Representative for District 39 in Richmond, Hopkinton, and Exeter. When I ran, I knocked on doors after work and on weekends, and I heard concerns about rising taxes, trash services, funding for our schools and protecting our open spaces. I met many caring people who, like me, were nervous about the future.</p>

        <p>As a working mom, I went to the State House to get things done. Rhode Island families deserve better from state government, and we need a voice in the General Assembly that understands this district, and promotes compassion and unity over hatred and division, and gets things done.</p>

        <p>I learned these values from my father. I grew up on Hilltop Avenue in Providence – mom was a waitress and dad sold heating and air conditioning systems. My parents divorced, but my dad was my everything.</p>

        <p>He could tell you what was wrong with your boiler from hearing it over the phone. He took us to church every Sunday at St. Augustine's. He taught us kindness. When the church offered meals to homeless people, he made sure we all helped.</p>

        <p>He taught us to work hard. At Classical High School, I served as class treasurer and played basketball. I waited tables after school at Newport Creamery. I was a triple major at the University of Rhode Island -- in English, Comparative Literature, and Classical Studies. It was a lot of work, but I was raised to believe that education was important.</p>

        <p>In college, I met my amazing husband, Chris, and soon we had three children. I realized daycare would take my whole paycheck, so I stayed home during the day and waitressed at night. Chris worked full time, and we barely saw each other. The rent, utilities, healthcare and student loans were suffocating. I understand what it means to stretch a budget, and I know the impact of rising prices on a family.</p>

        <p>Like many families, we dug in. When my kids started school, I went back to work. I got a sales job in the food industry. I was the only woman on my team. I hustled and moved up the ladder, eventually landing a job traveling the country to help a local seafood company become one of the largest players in the industry. I was a top performer, but I learned my male colleagues were paid twice as much, so I moved to a company that believes in equal pay for equal work. Over my career, I have learned a lot about the role of small businesses in our economy and the challenges that women face in the workforce.</p>

        <p>After years of scrimping and saving, Chris and I bought a house in Exeter. The strong schools and natural beauty make the area a perfect place to raise a family. Our kids are thriving in the public schools, but a quality public education should not create a local tax burden if the state won't fund their fair share. Every family in Rhode Island should have the chance to own a home and send their kids to great schools. As your state representative, I fought for and won more state funding for our schools without new taxes.</p>

        <p>In 2016, my father -- the man who taught me caring -- was diagnosed with stage 4 colon cancer. He kept his sense of humor even through chemotherapy. "Things could always be worse," he would say. At 57, he passed away.</p>

        <p>I saw how big the healthcare bills were. How many people wait too long to go to the doctor because of the cost? I believe everyone should have access to quality, affordable healthcare. So last year I worked with RIPTA to get funding for Wood River Health to purchase a new van for our community. I will keep bringing people together to work toward practical solutions.</p>

        <p>Around the one-year anniversary of my father's death, a battery explosion burned our home to the ground. We lost everything we owned, but we gained something more important: a new understanding of community.</p>

        <p>I raced home to find my husband and son in an ambulance -- cold but safe. The other kids were at school. Immediately neighbors started looking, and found our dog, Toast.</p>

        <p>In the following days, we visited the site where our home used to stand. I will never forget the neighbor who took off her scarf and put it around my neck saying: don't worry, you are going to get through this. I still have that scarf.</p>

        <p>Help came from every direction. We never asked, but neighbors, friends and strangers stepped up to help. They took the worst experience in our children's lives and transformed it into a lesson about generosity. So, when given a choice, we did not hesitate to rebuild. This was where our children should grow up.</p>

        <p>These memories came back during the 2023 Exeter brush fire. I went to the scene with food for the firefighters and residents. The fire got dangerously close to houses, but our brave volunteer firefighters stopped it. Afterwards, one of our amazing fire chiefs explained that the state wasn't doing enough to manage our forest to prevent future fires.</p>

        <p>We needed action. I wrote legislation to create a commission on forest management and fire prevention, and the commission heard the same thing from fire departments and state environmental experts: our state has ignored our forests for years. I spent a lot of time educating other elected officials about our rural concerns: they didn't know that Rhode Island has lost more than 200,000 acres of farmland since the 1950s.</p>

        <p>Through hard work, we added funding for rangers and forest management to the budget, and $5 million for farm preservation, $5 million for forest management, and $3 million for open space to the state's green bond. So many people worked hard for this huge win for rural communities.</p>

        <p>I listened to the community, I worked collaboratively at the State House, and we got results. I am very proud that we increased the tax exemption for Social Security and retirement income and restored cost of living adjustments for retirees. I am proud that in my first term I secured more funding for schools.</p>

        <p>My family is committed to giving back to the community that gave us so much. We are active in our church, we donate, we volunteer, and we keep an ear open for families who need a hand or a meal. I ran for office because I am committed to this community and the values that I see every day throughout Hopkinton, Exeter, and Richmond. We need leaders who can bring us together across differences -- not further divide us -- to demand dignity for every Rhode Islander. That work is not done, so I'm running again -- the State House still needs a big dose of good old rural Rhode Island common sense.</p>

        <p>I am not a career politician. I am a working mom who stands up for families. I know that if we work together we can make real progress, because I've seen it happen. I'd love to hear your ideas for our community. Feel free to reach out to me at <a href="mailto:Megan@MeganCotterRI.com">Megan@MeganCotterRI.com</a> or 401-541-5588.</p>

        <p>Representing you and the people of District 39 has been a great honor and truly inspiring. I respectfully ask for your vote on November 5th.</p>
      </div>

      <div class="meet-sidebar">
        <img src="images/megan-best-vertical.png" alt="Megan Cotter" class="sidebar-photo">
        
        <a href="vote.html" class="btn-solid-red">Learn About 3 Ways to Vote</a>
        <br>
        <a href="get-involved.html" class="btn-solid-red">Volunteer</a>
        <p class="sidebar-text">Sign up to get involved and spread the word about our campaign.</p>
        
        <a href="https://secure.actblue.com/donate/friends-of-megan-cotter" target="_blank" class="btn-solid-red">Donate</a>
        <p class="sidebar-text">Our campaign is funded by the people, not corporate PAC money.</p>
      </div>
    </div>
  </div>

{footer}

{scripts}
</body>
</html>"""

with open('meet-megan.html', 'w', encoding='utf-8') as f:
    f.write(meet_megan_html)
