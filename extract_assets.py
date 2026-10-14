import json, re, base64, os

with open('index.original.html', 'r', encoding='utf-8') as f:
    html = f.read()

m = re.search(r'<script id="site-data" type="application/json">(.*?)</script>', html, re.DOTALL)
if m:
    d = json.loads(m.group(1))
    vit_b64 = d.get('images', {}).get('vit', '')
    if vit_b64 and vit_b64.startswith('data:image'):
        header, data = vit_b64.split(',', 1)
        with open('vit_logo.png', 'wb') as f:
            f.write(base64.b64decode(data))
        print('vit_logo.png written, size:', os.path.getsize('vit_logo.png'))
    bg_b64 = d.get('images', {}).get('bg', '')
    if bg_b64 and bg_b64.startswith('data:image'):
        header, data = bg_b64.split(',', 1)
        with open('campus_bg.jpg', 'wb') as f:
            f.write(base64.b64decode(data))
        print('campus_bg.jpg written, size:', os.path.getsize('campus_bg.jpg'))
