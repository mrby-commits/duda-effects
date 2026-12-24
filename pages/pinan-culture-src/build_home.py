"""產生「首頁新版」的三個 HTML 元件，樣式全部放在第一個。

  pinan-home-1.html  靜態主橫幅、跑馬燈、四個快速入口（放在最上方原本的元件）
  pinan-home-2.html  關於平安宮、信仰文化六頁入口（取代 ABOUT 區段）
  pinan-home-3.html  地方與社區關懷（取代 TAGLINE 區段）

最新消息／活動（831f067f）與公共日誌（6acb365b）是 DUDA 原生區段，樣式與效果照 pinan-home.html 原樣保留。
執行：python -X utf8 pages/pinan-culture-src/build_home.py [--local]
"""
import re
import sys

import build as b

LOCAL = '--local' in sys.argv
GH = 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@'


def asset(tag, path):
    return f'/assets/pinan/{path}' if LOCAL else f'{GH}{tag}/assets/pinan/{path}'


# 原 pinan-home.html 中，消息與日誌正在使用的規則（不可更動）
KEEP = '''
:root { --pa-red:#9c2b22; --pa-red-dark:#6e1d17; --pa-gold:#c9a24a; --pa-ink:#2a1d14; --pa-paper:#f6f1e7; }
.pa-label { letter-spacing:.35em !important; color:var(--pa-red) !important; font-weight:600 !important; }
.pa-label::before { content:""; display:inline-block; width:32px; height:2px; background:var(--pa-gold); vertical-align:middle; margin-right:12px; }
[data-widget-type="internal_recent_posts"] .inner.clearfix { border-radius:14px; overflow:hidden; box-shadow:0 8px 24px rgba(60,30,10,.10); transition:box-shadow .35s ease; background:#fff; }
[data-widget-type="internal_recent_posts"] .inner.clearfix:hover { box-shadow:0 16px 36px rgba(60,30,10,.18); }
[data-widget-type="internal_recent_posts"] .inner.clearfix img { transition: transform .7s cubic-bezier(.2,.8,.2,1); }
[data-widget-type="internal_recent_posts"] .inner.clearfix:hover img { transform: scale(1.06); }
#dm a.dmButtonLink, #dm a[class*="Button"] { position:relative; overflow:hidden; }
#dm a.dmButtonLink::after { content:""; position:absolute; top:0; left:-60%; width:40%; height:100%; background:linear-gradient(100deg, transparent, rgba(255,255,255,.35), transparent); transform:skewX(-20deg); transition:left .6s ease; }
#dm a.dmButtonLink:hover::after { left:120%; }
'''

CSS = '''
.ph-hero { background:var(--paper-dk); }
.ph-hero img { width:100%; height:clamp(200px, 50vw, 860px); object-fit:cover; object-position:center 42%; }
.ph-band { background:linear-gradient(90deg, var(--red-dk), var(--red) 50%, var(--red-dk)); color:#f3e2b8; padding:12px 0; border-top:2px solid var(--gold); border-bottom:2px solid var(--gold); letter-spacing:.18em; }

.ph-quick { background:linear-gradient(115deg, #24100c 0%, #4a1812 58%, #6e1d17 100%); }
.ph-quick .pa-wrap { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); }
.ph-quick a { position:relative; display:flex; align-items:center; justify-content:center; gap:clamp(12px, 1.2vw, 22px); padding:clamp(22px, 2.4vw, 40px) 12px; border-left:1px solid rgba(201,162,74,.35); color:#fff; transition:background .3s ease; }
.ph-quick a:last-child { border-right:1px solid rgba(201,162,74,.35); }
.ph-quick a:hover { background:rgba(201,162,74,.16); }
.ph-quick a::after { content:""; position:absolute; left:18%; right:18%; bottom:0; height:3px; background:var(--gold-hi); transform:scaleX(0); transition:transform .35s ease; }
.ph-quick a:hover::after { transform:scaleX(1); }
.ph-quick svg { flex:none; width:clamp(34px, 2.8vw, 50px); height:auto; fill:none; stroke:var(--gold-hi); stroke-width:1.6; stroke-linecap:round; stroke-linejoin:round; }
.ph-quick b { display:block; font-size:clamp(18px, 1.5vw, 26px); font-weight:900; letter-spacing:.08em; line-height:1.5; }
.ph-quick small { display:block; font-size:clamp(14px, 1vw, 17px); color:var(--on-dark-2); letter-spacing:.06em; line-height:1.6; }

.ph-about { display:grid; grid-template-columns:minmax(0, 1.08fr) minmax(0, 1fr); align-items:stretch; background:var(--paper); }
.ph-about__pic { min-height:clamp(420px, 42vw, 820px); overflow:hidden; }
.ph-about__pic img { width:100%; height:100%; object-fit:cover; object-position:center 35%; }
.ph-about__text { display:flex; flex-direction:column; justify-content:center; padding:clamp(40px, 5vw, 96px) max(clamp(20px, 5vw, 96px), calc((100vw - 1680px) / 2 + 96px)) clamp(40px, 5vw, 96px) clamp(28px, 4.4vw, 88px); }
.ph-about__text p { font-size:clamp(17px, 1.25vw, 20px); }
.ph-about__text p + p { margin-top:.8em; }
.pa .ph-lead { font-size:clamp(19px, 1.5vw, 25px); font-weight:900; color:var(--red); }
.pa .ph-about__text .pa-h2 { font-size:clamp(26px, 2.6vw, 48px) !important; letter-spacing:.06em !important; }
.pa .ph-years { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); margin:clamp(24px, 2.6vw, 44px) 0 0; border-top:1px solid var(--gold); border-bottom:1px solid var(--gold); }
.ph-years div { padding:16px 6px 16px 14px; border-left:1px solid rgba(156,43,34,.25); }
.ph-years div:first-child { border-left:0; padding-left:0; }
.ph-years dt { font-size:15px; font-weight:600; color:var(--ink); letter-spacing:.04em; line-height:1.6; }
.ph-years dd { font-size:clamp(17px, 1.35vw, 24px); font-weight:900; color:var(--red); letter-spacing:.02em; line-height:1.5; }
.pa a.ph-btn { display:inline-block; align-self:flex-start; margin-top:clamp(24px, 2.4vw, 40px); padding:12px 34px; border-radius:999px; background:var(--red); color:#fff; font-size:17px; font-weight:600; letter-spacing:.16em; transition:background .25s ease; }
.pa a.ph-btn:hover { background:var(--red-dk); }
.pa a.ph-btn--gold { background:var(--gold); color:var(--ink); font-weight:900; }
.pa a.ph-btn--gold:hover { background:var(--gold-hi); }

.ph-head { display:grid; grid-template-columns:minmax(0, 1fr) auto; gap:12px 40px; align-items:end; }
.pa .ph-head .pa-h2 { margin-bottom:6px !important; }
.pa .ph-head .ph-btn { margin-top:0; }
.ph-faith { padding:clamp(48px, 5.6vw, 96px) 0; }
.ph-gods { display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(10px, 1.1vw, 20px); margin-top:clamp(26px, 2.8vw, 48px); }
.ph-gods a { display:block; background:#1c0e0b; border:1px solid var(--gold); overflow:hidden; }
.ph-gods span { display:block; overflow:hidden; aspect-ratio:3/4; }
.ph-gods img { width:100%; height:100%; object-fit:cover; transition:opacity .3s ease; }
.ph-gods a:hover img { opacity:.86; }
.ph-gods b { display:block; padding:14px 6px; text-align:center; color:var(--gold-hi); font-size:clamp(17px, 1.25vw, 22px); font-weight:900; letter-spacing:.06em; line-height:1.5; border-top:1px solid var(--gold); }

.ph-care { padding:clamp(48px, 5.6vw, 96px) 0; background:var(--paper-dk); }
.ph-care__top { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.35fr); gap:clamp(16px, 4vw, 80px); align-items:start; }
.ph-care__top p { font-size:clamp(17px, 1.25vw, 20px); }
.ph-care__grid { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:clamp(16px, 1.8vw, 32px); margin-top:clamp(28px, 3vw, 52px); }
.ph-care__grid img { width:100%; aspect-ratio:16/10; height:auto; object-fit:cover; }
.ph-care__grid article { background:#fffaf0; border-bottom:4px solid var(--gold); }
.ph-care__grid div { padding:20px clamp(16px, 1.6vw, 28px) 24px; }
.pa .ph-care__grid .pa-h3 { font-size:clamp(21px, 1.8vw, 30px) !important; margin-bottom:2px !important; }
.ph-care__grid p { font-size:clamp(16px, 1.15vw, 19px); }

@media (max-width: 1000px) {
  .ph-quick .pa-wrap { grid-template-columns:repeat(2, minmax(0, 1fr)); padding:0; }
  .ph-quick a { justify-content:flex-start; padding:20px clamp(14px, 5vw, 60px); border-bottom:1px solid rgba(201,162,74,.35); }
  .ph-gods { grid-template-columns:repeat(3, minmax(0, 1fr)); }
  .ph-about { grid-template-columns:minmax(0, 1fr); }
  .ph-about__pic { min-height:0; aspect-ratio:4/3; }
  .ph-about__text { padding:40px clamp(20px, 5vw, 96px) 48px; }
}
@media (max-width: 600px) {
  .ph-quick a { padding:16px 12px; gap:10px; }
  .ph-quick svg { width:30px; }
  .ph-quick b { font-size:17px; letter-spacing:.02em; }
  .ph-quick small { font-size:13px; letter-spacing:0; }
  .pa .ph-about__text .pa-h2 { font-size:clamp(20px, 6vw, 26px) !important; }
  .pa .ph-years { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .ph-years div:nth-child(odd) { border-left:0; padding-left:0; }
  .ph-years div:nth-child(n+3) { border-top:1px solid rgba(156,43,34,.25); }
  .ph-gods { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .ph-head, .ph-care__top, .ph-care__grid { grid-template-columns:minmax(0, 1fr); }
  .pa .ph-head .ph-btn { margin-top:12px; justify-self:start; }
}
'''

ICON = {
    'temple': '<path d="M4 18c8-1 14-5 20-11 6 6 12 10 20 11M9 18v5h30v-5M12 23v17M36 23v17M20 40V29h8v11M6 40h36"/>',
    'lotus': '<path d="M24 38c-7-6-8-16 0-26 8 10 7 20 0 26zM24 38c-10 1-16-6-16-16 5 0 9 2 12 6M24 38c10 1 16-6 16-16-5 0-9 2-12 6M10 38h28"/>',
    'art': '<path d="M8 40h32M12 40V20M36 40V20M6 20h36L24 8zM20 40V28a4 4 0 0 1 8 0v12"/>',
    'path': '<path d="M24 12c-5-4-11-4-18-3v28c7-1 13-1 18 3 5-4 11-4 18-3V9c-7-1-13-1-18 3zM24 12v28M12 17l6 1M12 24l6 1M30 18l6-1M30 25l6-1"/>',
}
QUICK = (('/about', 'temple', '認識平安宮沿革', '認識歷史・傳承初心'), ('/belief', 'lotus', '信仰文化', '探索信仰・感受傳統'),
         ('/jiuhua-pilgrimage', 'path', '十六年求法', '十六年歷程・信仰見證'), ('/art', 'art', '平安宮文化', '殿宇建築・傳統工藝'))
GODS = (('/wenfu-qiansui', asset('pinan-wen-1', 'wen/qs-portrait.jpg'), '開基溫府千歲', 'center'),
        ('/wenfu-furen', asset('pinan-wen-1', 'wen/fr-portrait.jpg'), '開基溫府夫人', 'center'),
        ('/wufu-qiansui', asset('pinan-gods-1', 'gods/altar.jpg'), '五府千歲信仰', 'center'),
        ('/deities', asset('pinan-gods-1', 'gods/zhendian.jpg'), '平安宮眾神信仰', 'center'),
        ('/faith', asset('pinan-faith-1', 'faith/xifang.jpg'), '佛道信仰文化', '38% center'),
        ('/guanyin', asset('pinan-guanyin-1', 'guanyin/main.jpg'), '觀音殿', '49% center'))

OLD = "[data-widget-type='internal_recent_posts'] .inner.clearfix"
EFFECTS = f'''<div data-rb="FadeIn" data-target="[id='831f067f'] {OLD}" data-stagger="140"></div>
<div data-rb="FadeIn" data-target="[id='6acb365b'] {OLD}" data-stagger="140"></div>
<div data-rb="TiltCard" data-target="{OLD}" data-max-tilt="6" data-scale="1.02"></div>
<script>
  (function () {{
    function mark() {{
      document.querySelectorAll('#dm span, #dm p').forEach(function (el) {{
        if (el.childElementCount === 0 && /^(NEWS|ABOUT|DIARY|TAGLINE)$/.test(el.textContent.trim())) el.classList.add('pa-label');
      }});
    }}
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', mark); else mark();
  }})();
</script>
'''


def part1():
    css = (b.HERE / 'culture.css').read_text(encoding='utf-8').rstrip() + '\n' + KEEP + CSS
    bad = re.search(r'[<>&]', css)
    assert not bad, css[max(0, bad.start() - 40):bad.start() + 20]
    quick = ''.join(f'<a href="{u}"><svg viewBox="0 0 48 48" aria-hidden="true">{ICON[i]}</svg><span><b>{t}</b><small>{s}</small></span></a>' for u, i, t, s in QUICK)
    return f'''{b.HEAD}<style>
{css}</style>
<div class="pa">
<div class="ph-hero"><img src="{asset('v0.4.0', 'hero.jpg')}" alt="臺南平安宮：承百年香火，記一世平安" width="1672" height="941"></div>
<div class="ph-band"><div data-rb="Marquee" data-items="承百年香火・記一世平安|主祀溫府千歲|祭典活動|藝文交流|文化教育|開放時間 06:00 – 19:30" data-separator="✦" data-font-size="17px" data-speed="45"></div></div>
<nav class="ph-quick" aria-label="快速入口"><div class="pa-wrap">{quick}</div></nav>
</div>
{EFFECTS}'''


def part2():
    gods = ''.join(f'<a href="{u}"><span><img src="{i}" alt="{t}" loading="lazy" style="object-position:{p}"></span><b>{t}</b></a>' for u, i, t, p in GODS)
    return f'''<div class="pa">
<div class="ph-about">
  <div class="ph-about__pic"><img src="{b.CDN.replace('opt/', '')}index02.jpg" alt="臺南平安宮正殿神尊" loading="lazy"></div>
  <div class="ph-about__text">
    <h2 class="pa-h2">一座守護地方的信仰所在</h2>
    <p class="ph-lead">台南平安宮主祀溫府千歲</p>
    <p>陪伴地方信眾祈福參拜，傳承在地信仰與人情記憶。這裡不僅是信仰的中心，更是凝聚地方情感的所在，以慈悲與庇佑，守護每一位前來的信眾。</p>
    <dl class="ph-years">
      <div><dt>降駕濟世</dt><dd>民國13年</dd></div>
      <div><dt>設平安堂</dt><dd>民國25年</dd></div>
      <div><dt>升格為宮</dt><dd>民國35年</dd></div>
      <div><dt>現址入火</dt><dd>民國92年</dd></div>
    </dl>
    <a class="ph-btn" href="/about">認識平安宮</a>
  </div>
</div>
<div class="ph-faith pa-sec--dark">
  <div class="pa-wrap">
    <div class="ph-head"><h2 class="pa-h2">平安宮的信仰</h2><a class="ph-btn ph-btn--gold" href="/belief">信仰文化總覽</a></div>
    <div class="ph-gods">{gods}</div>
  </div>
</div>
</div>
'''


def part3():
    care = (('index04', '祭典活動', '祈福慶典・信仰傳承'), ('index05', '藝文交流', '音樂展演・文化共融'), ('index06', '文化教育', '信仰傳承・在地紮根'))
    cards = ''.join(f'<article><img src="{b.CDN}{i}-1920w.jpg" alt="平安宮{t}" loading="lazy"><div><h3 class="pa-h3">{t}</h3><p>{s}</p></div></article>' for i, t, s in care)
    return f'''<div class="pa">
<div class="ph-care">
  <div class="pa-wrap">
    <div class="ph-care__top">
      <h2 class="pa-h2">地方與社區關懷</h2>
      <div><p>平安宮秉持關懷鄉里的初心，將信仰化為實際行動，持續關注地方需求，參與社區交流與公益事務，讓信仰不只延續傳統，更成為凝聚人心、傳遞溫暖的力量。</p><a class="ph-btn" href="/news">了解更多</a></div>
    </div>
    <div class="ph-care__grid">{cards}</div>
  </div>
</div>
</div>
'''


if __name__ == '__main__':
    parts = [part1(), part2(), part3()]
    assert not any('<!--' in p for p in parts)
    if LOCAL:
        gap = '<div style="padding:60px;text-align:center;background:#fff">DUDA 原生區段</div>'
        (b.OUT / 'pinan-home-local.html').write_text('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><body style="margin:0">' + gap.join(parts), encoding='utf-8')
    else:
        for n, p in enumerate(parts, 1):
            (b.OUT / f'pinan-home-{n}.html').write_text(p, encoding='utf-8', newline='\n')
            print(n, len(p))
