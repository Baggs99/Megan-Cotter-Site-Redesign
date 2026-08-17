files = ['index.html', 'meet-megan.html', 'issues.html', 'get-involved.html',
         'vote.html', 'community.html', 'rebuild-meet-megan.py', 'rebuild-issues.py',
         'rebuild-get-involved.py', 'rebuild-vote.py', 'rebuild-community.py']

old = "    .logo-box img {\n      height: 70px;\n      width: auto;\n    }"
new = "    .logo-box img {\n      height: 100px;\n      width: auto;\n    }"

for f in files:
    try:
        with open(f, 'r', encoding='utf-8') as fh:
            content = fh.read()
    except FileNotFoundError:
        print('skip (not found):', f)
        continue

    if old in content:
        content = content.replace(old, new)
        with open(f, 'w', encoding='utf-8') as fh:
            fh.write(content)
        print('updated', f)
    else:
        print('no match in', f)
