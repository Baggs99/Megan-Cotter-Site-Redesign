with open('index.html', 'r', encoding='utf-8') as f:
    for line in f:
        if 'href="#' in line:
            print(line.strip())
