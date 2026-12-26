"""產生「信仰文化」與「平安宮文化」兩個主頁，沿用子頁的樣式與字型。

文字取自兩頁原有內容與各子頁。執行：python -X utf8 pages/pinan-culture-src/build_mains.py
"""
import pathlib, re
P = pathlib.Path(__file__).resolve().parent.parent
G = 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@'
S = 'https://irp.cdn-website.com/c18db201/dms3rep/multi/opt/'
gods = (P / 'pinan-gods.html').read_text(encoding='utf8').replace('\r\n', '\n')
intro = (P / 'pinan-culture-intro.html').read_text(encoding='utf8').replace('\r\n', '\n')
HEAD = intro[:intro.index('.pa-intro {')]            # 共用樣式（到標題保護規則為止）
INTRO_CSS = intro[intro.index('.pa-intro {'):intro.index('</style>')]
INTRO = intro[intro.index('<section class="pa-sec">'):intro.index('</section>') + 10]
TAIL = '\n<div data-rb="FadeIn" data-target=".pa-reveal" data-distance="30" data-threshold="0.08"></div>\n' + gods[gods.index('<div class="pa-lb"'):]

CSS = '''
/* 主頁共用 */
%s { display:none !important; }
section.flex-element:has(.pa) .flex-element.widget-wrapper:not(:has(.pa)) { display:none !important; }
.pm-head { max-width:52em; }
.pm-gods { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(18px, 2.4vw, 40px); margin-top:clamp(28px, 3vw, 48px); }
.pa .pm-god { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.05fr); background:#fffaf0; overflow:hidden; box-shadow:0 14px 40px rgba(60,25,12,.12); }
.pm-god__pic, .pm-card__pic { overflow:hidden; background:#3a1510; }
.pm-god__pic { aspect-ratio:3/4; }
.pm-card__pic { aspect-ratio:16/9; }
.pm-god__pic img, .pm-card__pic img { width:100%%; height:100%%; object-fit:cover; transition:transform .8s cubic-bezier(.2,.8,.2,1); }
.pm-god:hover img, .pm-card:hover img { transform:scale(1.05); }
.pm-god__text { display:flex; flex-direction:column; justify-content:center; align-items:flex-start; padding:clamp(22px, 2.6vw, 48px); }
.pm-tag { font-size:15px; font-weight:600; color:var(--red); letter-spacing:.16em; margin-bottom:6px !important; }
.pm-god p, .pm-card p { font-size:clamp(16px, 1.15vw, 18px); }
.pm-more { display:inline-block; margin-top:18px; padding:9px 26px; border-radius:999px; background:var(--red); color:#fff !important; font-size:16px; font-weight:600; letter-spacing:.14em; transition:background .25s ease; }
.pm-god:hover .pm-more, .pm-card:hover .pm-more { background:var(--red-dk); }
.pm-cards { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:clamp(18px, 1.8vw, 30px); margin-top:clamp(18px, 2.4vw, 40px); }
.pa .pm-card { display:flex; flex-direction:column; background:#fffaf0; overflow:hidden; box-shadow:0 14px 40px rgba(60,25,12,.12); }
.pm-card__text { flex:1; display:flex; flex-direction:column; align-items:flex-start; padding:clamp(18px, 1.6vw, 28px); }
.pm-card .pm-more { margin-top:auto; }
.pm-card p { margin-bottom:18px; }
.pa .pm-card .pa-h3 { font-size:clamp(20px, 1.5vw, 24px) !important; letter-spacing:.06em !important; }

.pm-sys { list-style:none; margin:clamp(28px, 3vw, 48px) 0 0; padding:0; display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(12px, 1.6vw, 28px); }
.pm-sys li { position:relative; text-align:center; }
.pm-sys li::before { content:""; position:absolute; top:clamp(52px, 5.4vw, 84px); left:-50%%; width:100%%; height:2px; background:var(--gold); }
.pm-sys li:first-child::before { display:none; }
.pm-sys span { position:relative; z-index:1; display:block; width:clamp(104px, 10.8vw, 168px); aspect-ratio:1/1; margin:0 auto 16px; border-radius:50%%; overflow:hidden; border:4px solid var(--gold); background:#3a1510; }
.pm-sys img { width:100%%; height:100%%; object-fit:cover; }
.pm-sys b { display:block; color:var(--gold-hi); font-size:clamp(18px, 1.45vw, 23px); font-weight:900; letter-spacing:.08em; line-height:1.5; }
.pm-sys small { display:block; color:var(--on-dark); font-size:15px; line-height:1.7; letter-spacing:.04em; }

.pm-row { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 2fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pm-row--flip .pm-row__text { order:2; }
.pm-row--flip { grid-template-columns:minmax(0, 2fr) minmax(0, 1fr); }
.pm-row__text p { font-size:clamp(16px, 1.2vw, 18px); }
.pm-row__sub { color:var(--red); font-weight:600; letter-spacing:.08em; margin-bottom:12px !important; }
.pa-sec--dark .pm-row__sub { color:var(--gold-hi); }
.pa-sec--dark .pm-more { background:var(--gold); color:var(--ink) !important; }
.pm-more:hover { background:var(--red-dk); }
.pa-sec--dark .pm-more:hover { background:var(--gold-hi); }
.pm-pics { display:grid; gap:clamp(8px, 1vw, 16px); }
.pm-pics--4 { grid-template-columns:repeat(2, minmax(0, 1fr)); }
.pm-pics--4t { grid-template-columns:repeat(4, minmax(0, 1fr)); }
.pm-pics--3 { grid-template-columns:repeat(3, minmax(0, 1fr)); }
.pm-pics figure { position:relative; overflow:hidden; aspect-ratio:3/2; background:#3a1510; }
.pm-pics--4t figure { aspect-ratio:9/16; }
.pm-pics--3 figure { aspect-ratio:3/4.6; }
.pm-pics img { width:100%%; height:100%%; object-fit:cover; }
.pm-pics figcaption { position:absolute; left:0; right:0; bottom:0; padding:30px 14px 10px; color:#fff; font-size:16px; font-weight:600; letter-spacing:.1em; line-height:1.5; pointer-events:none; background:linear-gradient(transparent, rgba(18,8,6,.85)); }

@media (max-width: 1200px) { .pm-cards { grid-template-columns:repeat(2, minmax(0, 1fr)); } }
@media (max-width: 1000px) {
  .pm-row, .pm-row--flip { grid-template-columns:minmax(0, 1fr); }
  .pm-row--flip .pm-row__text { order:0; }
  .pm-sys { grid-template-columns:repeat(3, minmax(0, 1fr)); row-gap:30px; }
  .pm-sys li:nth-child(4)::before { display:none; }
}
@media (max-width: 820px) { .pa .pm-god { grid-template-columns:minmax(0, 1fr); } .pm-god__pic { aspect-ratio:4/5; } }
@media (max-width: 560px) {
  .pa-hero__sub { letter-spacing:.05em; }
  .pm-gods, .pm-cards { grid-template-columns:minmax(0, 1fr); }
  .pm-pics--4t { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pm-pics--4t figure { aspect-ratio:3/4; }
  .pm-pics--3 { gap:6px; }
  .pm-pics figcaption { font-size:14px; padding:24px 8px 8px; letter-spacing:.04em; }
  .pm-sys { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pm-sys li::before { display:none; }
  .pm-sys li:nth-child(even)::before { display:block; }
}
'''

def hero(title, sub, lead, strips):
    pics = ''.join(f'<div class="pa-strip"><img src="{u}" alt="{a}" style="object-position:{p}"></div>' for u, a, p in strips)
    return f'''<header class="pa-hero">
  <div class="pa-hero__text">
    <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(44px, 6.4vw, 104px)" data-color="#fff" data-font-weight="900">{title}</div>
    <p class="pa-hero__sub">{sub}</p>
    <p class="pa-hero__lead">{lead}</p>
  </div>
  <div class="pa-strips">{pics}</div>
</header>
'''

def page(name, hide, body, extra=''):
    ids = ', '.join(f'[id="{i}"]:not(:has(.pa))' for i in hide)
    css = HEAD + extra + CSS % ids
    s = css + '</style>\n\n<div class="pa">\n' + body + TAIL
    style = s[s.index('<style>') + 7:s.index('</style>')]
    assert not re.search(r'[<>&]', style), 'css'
    assert '<!--' not in s
    (P / name).write_text(s, encoding='utf8', newline='\n')
    print(name, len(s))

QS, FR = G + 'pinan-wen-1/assets/pinan/wen/qs-portrait.jpg', G + 'pinan-wen-1/assets/pinan/wen/fr-portrait.jpg'
WF = G + 'pinan-wufu-1/assets/pinan/wufu/five.jpg'
GY = G + 'pinan-guanyin-1/assets/pinan/guanyin/main.jpg'

def god(url, img, alt, tag, name, text):
    return f'''      <a class="pm-god pa-reveal" href="{url}"><div class="pm-god__pic"><img src="{img}" alt="{alt}" loading="lazy"></div><div class="pm-god__text"><p class="pm-tag">{tag}</p><h3 class="pa-h3">{name}</h3><p>{text}</p><span class="pm-more">了解詳情</span></div></a>
'''
def card(url, img, alt, name, text, pos='center'):
    return f'''      <a class="pm-card pa-reveal" href="{url}"><div class="pm-card__pic"><img src="{img}" alt="{alt}" loading="lazy" style="object-position:{pos}"></div><div class="pm-card__text"><h3 class="pa-h3">{name}</h3><p>{text}</p><span class="pm-more">了解詳情</span></div></a>
'''
def node(url, img, name, a, b, pos='center'):
    return f'      <li><a href="{url}"><span><img src="{img}" alt="{name}" loading="lazy" style="object-position:{pos}"></span><b>{name}</b><small>{a}<br>{b}</small></a></li>\n'

belief = hero('信仰文化', '承千歲聖德・傳信仰文化・護佑地方平安',
  '平安宮以開基溫府千歲為主祀，奉祀溫府夫人、五府千歲及宮內眾神，融合道教與佛教信仰，庇佑地方安寧、護佑信眾平安。',
  [(QS, '開基溫府千歲', 'center 50%'), (FR, '開基溫府夫人', 'center 50%'), (GY, '觀音殿觀音佛祖', 'center')]) + '''
<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">信仰文化導覽</h2>
    <div class="pm-gods">
''' + god('/wenfu-qiansui', S + 'HB6_3467-1-1920w.jpg', '平安宮開基溫府千歲神尊', '平安宮開基主神', '開基溫府千歲', '聖德顯赫、護佑信眾，為地方重要的信仰中心。') \
    + god('/wenfu-furen', S + 'HB6_3487-1-1920w.jpg', '平安宮開基溫府夫人神尊', '與千歲同尊', '開基溫府夫人', '慈德護佑，庇佑家宅平安、護佑地方安寧。') + '''    </div>
    <div class="pm-cards">
''' + card('/deities', S + 'art01-1920w.jpg', '平安宮正殿', '平安宮眾神信仰', '奉祀多尊神明，各司職掌、護佑信眾，共同守護地方平安。') \
    + card('/wufu-qiansui', S + 'pinan-wufu-card-169-1920w.jpg', '平安宮天公壇供奉的五府千歲神尊', '五府千歲信仰', '傳承五府千歲信仰，結合地方信仰與文化傳統，廣受信眾敬仰。') \
    + card('/faith', S + 'Belief02-1920w.jpg', '平安宮佛像與觀音壁畫', '佛道信仰文化', '融合道教與佛教信仰，弘揚善德、淨化人心，傳承民間宗教文化。') \
    + card('/guanyin', GY, '平安宮觀音殿觀音佛祖', '觀音殿信仰', '中央供奉觀音佛祖，左右殿供奉地藏王、準提觀音、普賢與文殊菩薩。') + '''    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">平安宮信仰體系</h2>
    <ul class="pm-sys">
''' + node('/wenfu-qiansui', QS, '主祀信仰', '開基溫府千歲', '平安宮開基主神', 'center 45%') + node('/wenfu-furen', FR, '夫人信仰', '開基溫府夫人', '慈德護佑・庇佑眾生', 'center 45%') \
    + node('/deities', S + 'art01-1920w.jpg', '眾神信仰', '宮內諸神', '各司職掌・共護平安') + node('/wufu-qiansui', WF, '五府千歲信仰', '五府千歲', '護佑地方・信仰綿延') \
    + node('/faith', S + 'art03-1920w.jpg', '佛道信仰', '融合佛道・弘揚善德', '傳承宗教文化') + node('/guanyin', GY, '觀音殿信仰', '觀音佛祖', '尋聲救苦・有感皆通') + '''    </ul>
  </div>
</section>
'''
page('pinan-belief.html', ['0c6adf8d', 'ed66af74', '47cefc3e', '86d9fc60', 'ad66ca68'], belief)

def row(url, name, sub, text, cls, pics, flip=False, tone=''):
    f = ''.join(f'<figure><img src="{u}" alt="平安宮{c}" data-cap="{c}" loading="lazy"><figcaption>{c}</figcaption></figure>' for u, c in pics)
    return f'''
<section class="pa-sec{tone}">
  <div class="pa-wrap pm-row{' pm-row--flip' if flip else ''}">
    <div class="pm-row__text pa-reveal"><h2 class="pa-h2">{name}</h2><p class="pm-row__sub">{sub}</p><p>{text}</p><a class="pm-more" href="{url}">了解更多</a></div>
    <div class="pm-pics {cls}">{f}</div>
  </div>
</section>
'''
art = hero('平安宮文化', '一座宮廟如何承載藝術、建築與信仰', '平安宮融合傳統建築工藝、彩繪雕刻與佛道信仰，展現宮廟藝術之美與地方文化底蘊。',
  [(S + 'art05-1920w.jpg', '平安宮石獅', 'center'), (S + 'art09-1920w.jpg', '平安宮藻井', 'center'), (S + 'art10-1920w.jpg', '平安宮門神彩繪', 'center')]) + '\n' + INTRO + '\n' \
  + row('/art/halls', '殿宇建築', '正殿・三川殿・觀音殿・佛祖殿', '融合傳統建築工藝與現代設計，展現平安宮莊嚴宏偉的建築風格與信仰空間。', 'pm-pics--4',
        [(S + 'art01-1920w.jpg', '正殿'), (S + 'art04-1920w.jpg', '三川殿'), (S + 'art02-1920w.jpg', '觀音殿'), (S + 'art03-1920w.jpg', '佛祖殿')], tone=' pa-sec--alt') \
  + row('/art/crafts', '傳統工藝', '石雕・木雕・剪黏・屋頂工藝', '匠心傳承的宮廟工藝，從石雕龍柱、木雕裝飾到剪黏與燕尾脊，展現精湛的傳統技藝與藝術價值。', 'pm-pics--4t',
        [(S + 'art05-1920w.jpg', '石雕工藝'), (S + 'art07-1920w.jpg', '木雕工藝'), (G + 'pinan-culture-2/assets/pinan/culture/mosaic-dragon.jpg', '剪黏藝術'), (S + 'art06-1920w.jpg', '屋頂工藝')], True, ' pa-sec--dark') \
  + row('/art/paintings', '宗教藝術', '門神彩繪・殿宇彩繪・藻井藝術', '以彩繪、壁畫與藻井等藝術，呈現佛道文化與神聖意涵，是平安宮重要的宗教藝術資產。', 'pm-pics--3',
        [(S + 'art10-1920w.jpg', '門神彩繪'), (S + 'art09-1920w.jpg', '藻井藝術'), (S + 'art08-1920w.jpg', '殿宇彩繪')]) \
  + row('/art/features', '特色文化', '祈願亭・歷史迴廊・祈願燈座', '平安宮獨具的文化特色，包含祈願亭、歷史迴廊與祈願燈座，展現信仰中的護佑與祈福文化。', 'pm-pics--3',
        [(S + 'art11-1920w.jpg', '祈願亭'), (S + 'art14-1920w.jpg', '歷史迴廊'), (S + 'art12-1920w.jpg', '祈願燈座')], True, ' pa-sec--alt')
page('pinan-art.html', ['2a8eb89e', 'cbb3c8be', '807cd0e8', 'e47b3f30', '0d793813', 'db7c90f6'], art, INTRO_CSS)
