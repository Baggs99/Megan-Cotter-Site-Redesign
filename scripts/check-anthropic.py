import json
import urllib.request
import urllib.error

keys = {}
with open('.env', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if '=' in line and not line.startswith('#'):
            k, v = line.split('=', 1)
            keys[k.strip()] = v.strip()

r = urllib.request.Request(
    'https://api.anthropic.com/v1/models',
    headers={
        'x-api-key': keys['ANTHROPIC_API_KEY'],
        'anthropic-version': '2023-06-01',
    },
)
try:
    with urllib.request.urlopen(r, timeout=30) as resp:
        status = resp.status
        body = resp.read().decode('utf-8', errors='replace')
except urllib.error.HTTPError as e:
    status = e.code
    body = e.read().decode('utf-8', errors='replace')

print('status:', status)
if status == 200:
    data = json.loads(body)
    print('Key VALID. Available models:')
    for m in data.get('data', []):
        print('  -', m.get('id'))
else:
    print('Key check response:', body[:300])
