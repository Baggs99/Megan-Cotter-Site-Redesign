import re

subpages = ['meet-megan.html', 'issues.html', 'get-involved.html', 'vote.html', 'community.html']

# Match the contact-bubble anchor regardless of attribute order, plus surrounding whitespace/newline.
pattern = re.compile(r'[ \t]*<a[^>]*class="contact-bubble"[^>]*>Contact Megan</a>\s*\n?')
pattern2 = re.compile(r'[ \t]*<a[^>]*contact-bubble[^>]*>Contact Megan</a>\s*\n?')

for file in subpages:
    with open(file, 'r', encoding='utf-8') as f:
        html = f.read()

    before = html
    html = pattern.sub('', html)
    html = pattern2.sub('', html)

    if html != before:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(html)
        print('removed from', file)
    else:
        print('no match in', file)
