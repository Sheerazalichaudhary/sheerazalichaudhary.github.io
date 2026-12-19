import re, json, html, collections, os
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h = open(os.path.join(root, 'data', 'old-index.html'), encoding='utf8').read()
figs = re.findall(r'<figure class="pin[^>]*>.*?</figure>', h, flags=re.S)
pieces = []
for f in figs:
    g = lambda p, d='': (re.search(p, f, flags=re.S) or [None, d])[1]
    cat = g(r'data-cat="([^"]*)"')
    title = html.unescape(g(r'data-title="([^"]*)"'))
    src = g(r'<img src="([^"]+)"')
    srcset = re.findall(r'(\S+)\s+(\d+)w', g(r'srcset="([^"]+)"'))
    w = int(g(r'width="(\d+)"', 0) or 0)
    ht = int(g(r'height="(\d+)"', 0) or 0)
    sub = html.unescape(g(r'<p class="s">(.*?)</p>')).replace('\ufffd', '·').replace('\u00b7', '·')
    sm = srcset[0][0] if srcset else src
    pieces.append(dict(cat=cat, title=title, src=src, sm=sm, w=w, h=ht, sub=sub))
json.dump(pieces, open(os.path.join(root, 'data', 'pieces.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
c = collections.Counter(p['cat'] for p in pieces)
print(len(pieces), dict(c))
print('non-local src:', [p['src'] for p in pieces if not p['src'].startswith('assets/')][:5])
missing = [p['src'] for p in pieces if not os.path.exists(os.path.join(root, 'site', p['src']))]
print('missing files:', missing[:5], len(missing))
for p in pieces[:6]:
    print(p['cat'], '|', p['title'], '|', p['sub'], '|', p['w'], p['h'])
