import os
import json
import urllib.request
import urllib.error

# Load .env
keys = {}
with open('.env', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if '=' in line and not line.startswith('#'):
            k, v = line.split('=', 1)
            keys[k.strip()] = v.strip()


def req(url, headers=None, data=None, method='GET'):
    headers = headers or {}
    body = json.dumps(data).encode('utf-8') if data is not None else None
    r = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(r, timeout=30) as resp:
            return resp.status, resp.read().decode('utf-8', errors='replace')
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode('utf-8', errors='replace')
    except Exception as e:
        return None, str(e)


def show(name, status, ok, detail=''):
    mark = 'WORKING' if ok else 'FAILED '
    print(f"[{mark}] {name}  (status={status}) {detail}")


# --- OpenAI ---
if 'OPENAI_API_KEY' in keys:
    status, body = req(
        'https://api.openai.com/v1/models',
        headers={'Authorization': f"Bearer {keys['OPENAI_API_KEY']}"}
    )
    ok = status == 200
    detail = '' if ok else body[:160].replace('\n', ' ')
    show('OpenAI', status, ok, detail)

# --- Anthropic ---
if 'ANTHROPIC_API_KEY' in keys:
    status, body = req(
        'https://api.anthropic.com/v1/messages',
        headers={
            'x-api-key': keys['ANTHROPIC_API_KEY'],
            'anthropic-version': '2023-06-01',
            'content-type': 'application/json',
        },
        data={
            'model': 'claude-3-haiku-20240307',
            'max_tokens': 5,
            'messages': [{'role': 'user', 'content': 'hi'}],
        },
        method='POST',
    )
    # 200 = works. 404 model-not-found still means the KEY authenticated.
    ok = status == 200
    key_valid = status in (200, 404) or (status == 400)
    detail = '' if ok else body[:200].replace('\n', ' ')
    show('Anthropic', status, ok, detail)

# --- Gemini ---
if 'GEMINI_API_KEY' in keys:
    status, body = req(
        f"https://generativelanguage.googleapis.com/v1beta/models?key={keys['GEMINI_API_KEY']}"
    )
    ok = status == 200
    detail = '' if ok else body[:160].replace('\n', ' ')
    show('Gemini', status, ok, detail)

# --- NVIDIA ---
if 'NVIDIA_API_KEY' in keys:
    status, body = req(
        'https://integrate.api.nvidia.com/v1/models',
        headers={'Authorization': f"Bearer {keys['NVIDIA_API_KEY']}"}
    )
    ok = status == 200
    detail = '' if ok else body[:160].replace('\n', ' ')
    show('NVIDIA', status, ok, detail)

# --- ElevenLabs (TTS, not LLM, but included) ---
if 'ELEVENLABS_API_KEY' in keys:
    status, body = req(
        'https://api.elevenlabs.io/v1/user',
        headers={'xi-api-key': keys['ELEVENLABS_API_KEY']}
    )
    ok = status == 200
    detail = '' if ok else body[:160].replace('\n', ' ')
    show('ElevenLabs', status, ok, detail)
