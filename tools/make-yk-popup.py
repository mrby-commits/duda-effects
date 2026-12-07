import base64, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
TAG = 'v0.5.1'
src = (root / 'pages/yktown-popup.src.html').read_text(encoding='utf-8')
cdn = 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@%s/assets/yktown/popup/soup-preorder.webp' % TAG
(root / 'pages/yktown-popup.html').write_text(src.replace('__IMG__', cdn), encoding='utf-8')
local = src.replace('__IMG__', 'assets/yktown/popup/soup-preorder.webp')
test = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>popup test</title><body style="margin:0;min-height:200vh;background:#f4efe6"><h1 style="font-family:sans-serif;padding:40px">首頁內容</h1>' + local + '</body>'
(root / 'yktown-popup-test.html').write_text(test, encoding='utf-8')
print(len(src.replace('__IMG__', cdn)), 'chars')
