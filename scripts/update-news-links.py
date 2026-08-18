import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

links = {
    "Read more about my proposed sales tax holiday→": "https://www.rilegislature.gov/pressrelease/_layouts/15/ril.pressrelease.inputform/DisplayForm.aspx?List=c8baae31-3c10-431c-8dcd-9dbbe21ce3e9&ID=376478",
    "Check out this article in the Westerly Sun→": "https://www.thewesterlysun.com/news/charlestown/rep-cotter-sponsors-legislation-on-tax-holiday-weeks-for-local-businesses/article_3d3ff1c6-df55-41d7-b54a-507010fb221e.html",
    "Read more on School Regionalization→": "https://www.rilegislature.gov/pressrelease/_layouts/RIL.PressRelease.ListStructure/Forms/DisplayForm.aspx?List=c8baae31-3c10-431c-8dcd-9dbbe21ce3e9&ID=376429",
    "As a legislator and mom, learn how I seek to protect kids from digital harm →": "https://www.progressive-charlestown.com/2026/04/local-reps-tina-spears-and-megan-cotter.html",
    "Read more on Recreation Grant for Summer Camps→": "https://www.thewesterlysun.com/daily-news-alerts/rep-megan-cotter-sponsors-recreation-grant-for-summer-camps/article_9b6a8fab-0629-4529-891f-4996bf497a7f.html",
    "How I am protecting us from price-gouging utilities →": "https://www.progressive-charlestown.com/2026/03/sen-gu-rep-cotter-introduce-bills-to.html",
    "Read more about how I am helping seniors →": "https://www.progressive-charlestown.com/2026/03/rep-megan-cotter-introduces-bill-to.html"
}

for text, url in links.items():
    # Replace href="#" with the real href while preserving the link text
    # Finding the exact block
    # We'll use a regex that finds <a href="#">Text</a>
    pattern = rf'<a href="#">({re.escape(text)})</a>'
    replacement = rf'<a href="{url}" target="_blank" rel="noopener">\1</a>'
    html = re.sub(pattern, replacement, html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
