"""產生「平安宮文化」01 導言與 02–05 分頁，每頁輸出一個可直接貼進 DUDA HTML 元件的檔案。

補照片：在 PHOTOS 填入圖片網址（None 代表顯示「照片待補」佔位框），再執行
    python -X utf8 pages/pinan-culture-src/build.py
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
CDN = 'https://irp.cdn-website.com/c18db201/dms3rep/multi/opt/'


def site(n):
    """現有 /art 頁已在使用的照片。"""
    return f'{CDN}art{n:02d}-1920w.jpg'


def pic(n):
    """從使用者照片挑選、裁切後放在 assets/pinan/culture 的照片。"""
    return f'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-culture-1/assets/pinan/culture/{n}.jpg'


# ───────── 照片 ─────────
PHOTOS = {
    # 02 殿宇建築
    '正殿': site(1), '正殿-1': pic('main-shrine'), '正殿-2': pic('main-inside'),
    '三川殿': site(4), '三川殿-1': pic('front-view'), '三川殿-2': pic('front-plaque'),
    '觀音殿': site(2), '觀音殿-1': pic('guanyin-shrine'), '觀音殿-2': pic('guanyin-inside'),
    '佛祖殿': site(3), '佛祖殿-1': pic('buddha-mural'), '佛祖殿-2': pic('buddha-lamps'),
    # 03 傳統工藝
    '石雕': pic('stone-dragon'), '石獅': site(5), '龍柱': pic('dragon-column'), '木雕': site(7), '剪黏': 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-culture-2/assets/pinan/culture/mosaic-dragon.jpg',
    '燕尾脊': pic('eaves'), '琉璃瓦': site(6), '屋頂裝飾': pic('roof-dragons'),
    # 04 宗教藝術
    '門神彩繪': site(10), '藻井藝術': site(9), '正殿彩繪': site(1), '觀音殿彩繪': pic('guanyin-ceiling'), '佛祖殿彩繪': site(3),
    # 05 特色文化
    '祈願亭': site(11), '三十六官將彩繪': pic('generals'), '祈願燈座': site(12),
}

URLS = {'home': '/art', 'halls': '/art/halls', 'crafts': '/art/crafts', 'paintings': '/art/paintings', 'features': '/art/features'}
TOPICS = [
    ('halls', '02', '殿宇建築', site(4)),
    ('crafts', '03', '傳統工藝', site(6)),
    ('paintings', '04', '宗教藝術', site(9)),
    ('features', '05', '特色文化', site(12)),
]


def photo(key, label=None, hint='', cap='', pos='', eager=False):
    """有照片就輸出圖片，沒有就輸出佔位框。"""
    src, label = PHOTOS[key], label or key
    if not src:
        small = f'<small>{hint}</small>' if hint else ''
        return f'<div class="pa-ph"><b>照片待補</b><span>{label}</span>{small}</div>'
    style = f' style="object-position:{pos}"' if pos else ''
    lazy = '' if eager else ' loading="lazy"'
    return f'<img src="{src}" alt="平安宮{label}" data-cap="{cap or label}"{lazy}{style}>'


ALTS = {
    'art01': '臺南平安宮正殿與彩繪牆面',
    'art02': '臺南平安宮觀音殿金色神龕',
    'art03': '臺南平安宮佛祖殿供奉的佛菩薩與滴水觀音壁畫',
    'art04': '臺南平安宮三川殿入口與石雕龍柱',
    'art05': '臺南平安宮廟前的石雕石獅',
    'art06': '臺南平安宮屋頂的金黃色琉璃瓦裝飾',
    'art08': '臺南平安宮殿宇的猛虎彩繪',
    'art09': '臺南平安宮佛祖殿太極八卦藻井',
    'art10': '臺南平安宮紅底門神彩繪',
    'art11': '臺南平安宮祈願亭的佛字鼓',
    'art12': '臺南平安宮成排的祈願燈座',
    'art13': '臺南平安宮彩繪木雕吊筒與神獸裝飾',
}


def alt_of(url):
    """依檔名（art01…）取裝飾圖的替代文字。"""
    return ALTS.get(url.rsplit('/', 1)[-1].split('.')[0].split('-')[0], '')


def hero(num, title, sub, lead, strips):
    imgs = ''.join(f'<div class="pa-strip"><img src="{s}" alt="{alt_of(s)}"{f""" style="object-position:{p}" """ if p else ""}></div>' for s, p in strips)
    return f'''<header class="pa-hero">
  <div class="pa-hero__text">
    <div class="pa-crumb"><a href="{URLS['home']}">平安宮文化</a><span>{num}</span></div>
    <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(44px, 6.4vw, 104px)" data-color="#fff" data-font-weight="900">{title}</div>
    <p class="pa-hero__sub">{sub}</p>
    <p class="pa-hero__lead">{lead}</p>
  </div>
  <div class="pa-strips">{imgs}</div>
</header>'''


def next_nav(here):
    cur = ' aria-current="page"'
    cards = ''.join(
        f'<a class="pa-next__card{" is-here" if k == here else ""}" href="{URLS[k]}"{cur if k == here else ""}>'
        f'<img src="{img}" alt="{alt_of(img)}" loading="lazy"><span class="pa-next__label"><small>{"目前頁面" if k == here else n}</small>{t}</span></a>'
        for k, n, t, img in TOPICS)
    return f'''<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">繼續認識平安宮文化</h2>
    <div class="pa-next">{cards}</div>
    <a class="pa-back" href="{URLS['home']}">回到平安宮文化</a>
  </div>
</section>'''


# ───────── 01 文化導言（放在 /art 主頁） ─────────
INTRO_CSS = '''
.pa-intro { display:grid; grid-template-columns:minmax(0, 1.15fr) minmax(0, 1fr); gap:clamp(32px, 5vw, 88px); align-items:center; }
.pa-intro__art { position:relative; aspect-ratio:5/4; }
.pa-intro__art div { position:absolute; overflow:hidden; }
.pa-intro__art img { width:100%; height:100%; object-fit:cover; }
.pa-intro__a { left:0; top:0; width:80%; height:76%; }
.pa-intro__b { right:0; bottom:0; width:38%; height:62%; border:8px solid var(--paper); }
.pa-intro__c { left:14%; bottom:0; width:40%; height:34%; border:8px solid var(--paper); }
.pa-intro__text p + p { margin-top:1em; }
.pa-intro__text p { font-size:clamp(16px, 1.25vw, 18.5px); }
.pa-traits { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(20px, 2.4vw, 40px); margin-top:32px; padding-top:28px; border-top:2px solid var(--gold); }
.pa-traits p { font-size:16px !important; color:#4a3b2e; }
@media (max-width: 900px) { .pa-intro { grid-template-columns:minmax(0, 1fr); } }
@media (max-width: 560px) { .pa-traits { grid-template-columns:minmax(0, 1fr); } }
'''


def intro():
    return f'''<section class="pa-sec">
  <div class="pa-wrap pa-intro">
    <div class="pa-intro__art">
      <div class="pa-intro__a"><img src="{site(4)}" alt="平安宮三川殿" data-cap="三川殿"></div>
      <div class="pa-intro__b"><img src="{site(9)}" alt="平安宮藻井" data-cap="藻井藝術"></div>
      <div class="pa-intro__c"><img src="{site(6)}" alt="平安宮屋頂琉璃瓦" data-cap="琉璃瓦" style="object-position:center 62%"></div>
    </div>
    <div class="pa-intro__text">
      <div class="pa-kicker">文化導言</div>
      <h2 class="pa-h2">走進平安宮<br>看見信仰的樣子</h2>
      <p>民國三十五年（1946 年），平安堂正式升格為平安宮，主祀溫府千歲。現今正殿於 1998 年動土、2003 年入火安座，延續地方信仰，也匯集了建築、雕刻與彩繪的手藝。</p>
      <p>從三川殿的石柱、屋脊上的琉璃瓦，到門神、壁畫與藻井，宮廟裡的每一處細節，都是匠師的功夫，也是信眾的心意。</p>
      <div class="pa-traits">
        <div><h3 class="pa-h3">建築特色</h3><p>正殿以黃色系為主，帶有「亭臺樓閣」的層次；金黃屋瓦、起翹屋脊與石雕立柱，構成莊嚴的殿宇輪廓。</p></div>
        <div><h3 class="pa-h3">藝術特色</h3><p>石雕、木雕、剪黏與彩繪分布在門面、樑架、牆面與殿頂，把神佛故事與吉祥寓意化為可以親眼細看的作品。</p></div>
      </div>
    </div>
  </div>
</section>'''


# ───────── 02 殿宇建築：大型建築照片＋介紹 ─────────
HALLS_CSS = '''
.pa-jump { padding:26px 0; background:var(--paper-dk); }
.pa-hall { scroll-margin-top:110px; }
.pa-hall__grid { display:grid; grid-template-columns:minmax(0, 1.75fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pa-hall--flip .pa-hall__grid { grid-template-columns:minmax(0, 1fr) minmax(0, 1.75fr); }
.pa-hall--flip .pa-hall__photo { order:2; }
.pa-hall__photo { position:relative; aspect-ratio:3/2; overflow:hidden; background:var(--paper-dk); box-shadow:0 22px 50px rgba(60,30,10,.22); }
.pa-hall__photo img, .pa-hall__slot img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; transition:transform 1s cubic-bezier(.2,.8,.2,1); }
.pa-hall__photo:hover img { transform:scale(1.03); }
.pa-hall__text p { font-size:clamp(16px, 1.2vw, 18px); }
.pa-hall__text p + p { margin-top:.8em; }
.pa-facts { display:grid; grid-template-columns:auto minmax(0, 1fr); gap:6px 20px; margin:22px 0 0 !important; padding-top:18px; border-top:2px solid var(--gold); font-size:16px; }
.pa-facts dt { color:var(--red); font-weight:600; letter-spacing:.12em; }
.pa-sec--dark .pa-facts dt { color:var(--gold-hi); }
.pa-hall__slots { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:14px; margin-top:24px; }
.pa-hall__slot { position:relative; aspect-ratio:4/3; overflow:hidden; }
.pa-hall__slot .pa-ph span { font-size:16px; }
@media (max-width: 900px) {
  .pa-hall__grid, .pa-hall--flip .pa-hall__grid { grid-template-columns:minmax(0, 1fr); }
  .pa-hall--flip .pa-hall__photo { order:0; }
}
'''

HALLS = [
    ('正殿', '供奉主神的殿堂', ['正殿以黃色系為主，設計帶有「亭臺樓閣」的風格。走進殿內，金色神龕與滿牆彩繪環繞，溫府千歲與溫府夫人端坐其中，氣氛莊嚴。'],
     [('主祀', '溫府千歲、溫府夫人'), ('動土', '1998 年'), ('入火安座', '2003 年')], ['神龕雕刻', '殿內空間']),
    ('三川殿', '入廟的第一道門面', ['三川殿位在宮廟最前方，是信眾入廟參拜的起點。門前石雕龍柱分立兩側，成排燈籠高掛，門神迎接每一位來訪的人。正門門楣繪有猛虎行於山水之間，下方懸掛「平安宮」直匾。', '傳統上參拜多由龍邊（面向廟宇的右側）進、虎邊（左側）出，象徵趨吉納福。'],
     [('位置', '宮廟正面入口')], ['殿宇外觀', '門楣虎圖與匾額']),
    ('觀音殿', '慈悲信仰的後殿', ['觀音殿位於後殿。原本供奉在正殿左右偏殿的地藏王菩薩與觀世音菩薩，於 2025 年遷移至此供奉，讓信眾有更完整的禮佛空間。'],
     [('位置', '後殿'), ('供奉', '觀世音菩薩、地藏王菩薩')], ['神龕近景', '殿內空間']),
    ('佛祖殿', '燈火與壁畫相映', ['殿內以大面觀世音菩薩壁畫為背景，殿頂懸掛成排宮燈，兩側牆面燈座點點，在莊嚴之中帶著溫暖寧靜的氛圍。'],
     [], ['壁畫細部', '佛像與燈牆']),
]


def halls():
    ids = {'正殿': 'main', '三川殿': 'front', '觀音殿': 'guanyin', '佛祖殿': 'buddha'}
    chips = ''.join(f'<a class="pa-chip" href="#pa-{ids[h[0]]}">{h[0]}</a>' for h in HALLS)
    tone = ['', ' pa-sec--alt', '', ' pa-sec--alt']
    body = ''
    for i, (name, tag, paras, facts, slots) in enumerate(HALLS):
        dl = ''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a, b in facts)
        dl = f'<dl class="pa-facts">{dl}</dl>' if dl else ''
        sl = ''.join(f'<div class="pa-hall__slot">{photo(f"{name}-{j + 1}", s, "橫式 4:3")}</div>' for j, s in enumerate(slots))
        body += f'''<section class="pa-sec pa-hall{tone[i]}{' pa-hall--flip' if i % 2 else ''}" id="pa-{ids[name]}">
  <div class="pa-wrap pa-hall__grid">
    <div class="pa-hall__photo pa-reveal">{photo(name, eager=i == 0)}</div>
    <div class="pa-hall__text">
      <div class="pa-kicker">{tag}</div>
      <h2 class="pa-h2">{name}</h2>
      {''.join(f'<p>{p}</p>' for p in paras)}
      {dl}
      <div class="pa-hall__slots">{sl}</div>
    </div>
  </div>
</section>
'''
    return hero('02', '殿宇建築', '正殿・三川殿・觀音殿・佛祖殿', '融合傳統建築工藝與現代設計，四座殿堂各有供奉與風貌，共同構成平安宮的信仰空間。',
                [(site(1), '42% center'), (site(4), '8% center'), (site(2), 'center'), (site(3), '58% center')]) + f'''
<nav class="pa-jump" aria-label="殿宇"><div class="pa-wrap pa-chips">{chips}</div></nav>
{body}'''


# ───────── 03 傳統工藝：細節攝影作品集 ─────────
CRAFTS_CSS = '''
.pa-folio__head { display:flex; flex-wrap:wrap; justify-content:space-between; align-items:flex-end; gap:24px; margin-bottom:32px; }
.pa-folio { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); grid-auto-rows:clamp(220px, 19vw, 340px); grid-auto-flow:dense; gap:14px; }
.pa-tile { position:relative; overflow:hidden; background:var(--paper-dk); }
.pa-tile[hidden] { display:none; }
.pa-tile--tall { grid-row:span 2; } .pa-tile--wide { grid-column:span 2; } .pa-tile--big { grid-row:span 2; grid-column:span 2; }
.pa-tile img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; transition:transform .9s cubic-bezier(.2,.8,.2,1); }
.pa-tile:hover img { transform:scale(1.05); }
.pa-tile .pa-ph { padding-bottom:72px; }
.pa-tile .pa-ph span { display:none; }
.pa-tile figcaption { position:absolute; left:0; right:0; bottom:0; padding:44px 20px 14px; color:#fff; background:linear-gradient(transparent, rgba(18,8,6,.9) 62%); font-size:15px; line-height:1.6; pointer-events:none; }
.pa-tile figcaption b { display:block; font-size:clamp(19px, 1.6vw, 24px); font-weight:900; letter-spacing:.1em; }
.pa-crafts { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:clamp(24px, 3vw, 52px); margin-top:36px; }
.pa-craft { border-top:3px solid var(--red); padding-top:20px; }
.pa-craft p { font-size:16.5px; color:#4a3b2e; }
.pa-craft dl { margin-top:14px; font-size:16px; }
.pa-craft dt { color:var(--red); font-weight:600; letter-spacing:.1em; margin-top:10px; }
.pa-craft dd { color:#4a3b2e; }
@media (max-width: 1100px) { .pa-crafts { grid-template-columns:repeat(2, minmax(0, 1fr)); } }
@media (max-width: 900px) {
  .pa-folio { grid-template-columns:repeat(2, minmax(0, 1fr)); grid-auto-rows:clamp(170px, 40vw, 320px); gap:10px; }
  .pa-tile--last { grid-column:span 2; }
}
@media (max-width: 560px) {
  .pa-crafts { grid-template-columns:minmax(0, 1fr); }
  .pa-tile figcaption { padding:36px 12px 10px; }
  .pa-tile figcaption span { display:none; }
  .pa-tile .pa-ph { padding:8px 8px 48px; }
}
'''

# 名稱, 分類, 尺寸, 一句話, 建議照片
TILES = [
    ('石雕', 'stone', '', '牆堵與柱礎上的浮雕', '橫式 4:3'),
    ('石獅', 'stone', 'tall', '廟門前的守護', ''),
    ('龍柱', 'stone', 'tall', '蟠龍盤繞、祥雲相隨', '直式 1:2'),
    ('木雕', 'wood', 'big', '吊筒垂花，層層鏤刻', ''),
    ('燕尾脊', 'roof', 'wide', '向天際揚起的屋脊曲線', '橫式 2:1'),
    ('琉璃瓦', 'roof', 'tall last', '金黃釉色，映著日光', ''),
    ('剪黏', 'mosaic', '', '瓷片拼貼出的立體色彩', '橫式 4:3'),
    ('屋頂裝飾', 'roof', 'wide', '雙龍護珠，立於浪花之上', ''),
]


def crafts():
    chips = '<button type="button" class="pa-chip is-on" data-kind="all" aria-pressed="true">全部</button>' + ''.join(
        f'<button type="button" class="pa-chip" data-kind="{k}" aria-pressed="false">{t}</button>'
        for k, t in [('stone', '石雕'), ('wood', '木雕'), ('mosaic', '剪黏'), ('roof', '屋頂工藝')])
    tiles = ''
    for name, kind, size, line, hint in TILES:
        cls = ''.join(f' pa-tile--{s}' for s in size.split())
        tiles += f'<figure class="pa-tile{cls} pa-reveal" data-kind="{kind}">{photo(name, hint=hint, cap=f"{name}｜{line}")}<figcaption><b>{name}</b><span>{line}</span></figcaption></figure>\n'
    return hero('03', '傳統工藝', '石雕・木雕・剪黏・屋頂工藝', '靠近一點看。從石獅、龍柱到屋脊上的瑞獸，匠師把時間與手藝，留在宮廟的每一個細節裡。',
                [(site(5), ''), (site(13), ''), (site(6), '')]) + f'''
<section class="pa-sec">
  <div class="pa-wrap">
    <div class="pa-folio__head">
      <h2 class="pa-h2" style="margin-bottom:0 !important">工藝細節作品集</h2>
      <div class="pa-chips" id="pa-filter">{chips}</div>
    </div>
    <div class="pa-folio">
{tiles}    </div>
  </div>
</section>
<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap">
    <h2 class="pa-h2">看懂四種手藝</h2>
    <div class="pa-crafts">
      <article class="pa-craft"><h3 class="pa-h3">石雕</h3><p>石雕多用在柱身、牆堵與臺基，匠師以浮雕、透雕與圓雕，讓堅硬的石材呈現流動的線條。</p>
        <dl><dt>石獅</dt><dd>成對守在廟門兩側，常見雄獅踏球、雌獅撫幼，象徵守護與祥瑞。</dd><dt>龍柱</dt><dd>蟠龍環繞柱身，搭配雲紋與人物，展現殿宇的威儀。</dd></dl></article>
      <article class="pa-craft"><h3 class="pa-h3">木雕</h3><p>木雕常見於樑架、吊筒、門扇與神龕，雕成後再施以彩繪或貼金。</p>
        <dl><dt>吊筒</dt><dd>垂在簷下的短柱，末端雕成花籃或蓮花，兼具結構與裝飾。</dd></dl></article>
      <article class="pa-craft"><h3 class="pa-h3">剪黏</h3><p>將彩色瓷片或玻璃剪成需要的形狀，一片片黏在灰泥塑成的坯體上，拼出人物、龍鳳與花鳥，多裝飾在屋脊與牆面。</p></article>
      <article class="pa-craft"><h3 class="pa-h3">屋頂工藝</h3><p>抬頭看，屋頂是宮廟最醒目的輪廓。</p>
        <dl><dt>燕尾脊</dt><dd>屋脊兩端向上起翹、末端分岔，形如燕尾，是閩南式廟宇的特徵。</dd><dt>琉璃瓦</dt><dd>表面施釉燒製，色澤明亮，也利於排水。</dd><dt>屋頂裝飾</dt><dd>脊上的仙人與瑞獸，寄託避邪、防火與祈福的心願。</dd></dl></article>
    </div>
  </div>
</section>
'''


# ───────── 04 宗教藝術：藝術圖庫＋作品說明 ─────────
PAINT_CSS = '''
.pa-works { display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(36px, 4vw, 72px) clamp(20px, 2.6vw, 44px); margin-top:44px; }
.pa-work { grid-column:span 2; }
.pa-work--feature { grid-column:span 3; display:grid; grid-template-columns:minmax(0, 1.05fr) minmax(0, 1fr); gap:clamp(20px, 2.2vw, 40px); align-items:end; }
.pa-work__frame { position:relative; aspect-ratio:4/3; overflow:hidden; border:10px solid #3b2213; outline:2px solid var(--gold); box-shadow:0 24px 50px rgba(0,0,0,.5); background:#1c0e0b; }
.pa-work--feature .pa-work__frame { aspect-ratio:3/5; }
.pa-work__frame img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; transition:transform .9s cubic-bezier(.2,.8,.2,1); }
.pa-work__frame:hover img { transform:scale(1.04); }
.pa-plate { position:relative; background:#f6f1e7; color:var(--ink); padding:20px 22px; margin-top:26px; border-left:4px solid var(--gold); }
.pa-work--feature .pa-plate { margin-top:0; }
.pa-plate p { font-size:16px; color:#4a3b2e; line-height:1.85; }
.pa .pa-sec--dark .pa-plate .pa-h3 { color:var(--red-dk) !important; }
.pa-look { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 2.4fr); gap:clamp(28px, 5vw, 88px); }
.pa-look dl { display:grid; grid-template-columns:auto minmax(0, 1fr); }
.pa-look dt { font-size:clamp(20px, 1.7vw, 25px); font-weight:900; color:var(--red); letter-spacing:.12em; padding:20px clamp(24px, 3vw, 56px) 20px 0; border-bottom:1px solid rgba(201,162,74,.6); }
.pa-look dd { font-size:17px; padding:22px 0; border-bottom:1px solid rgba(201,162,74,.6); }
@media (max-width: 1280px) { .pa-work--feature { grid-template-columns:minmax(0, 1fr); align-items:start; } .pa-work--feature .pa-work__frame { aspect-ratio:3/4; } }
@media (max-width: 900px) {
  .pa-works { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pa-work { grid-column:span 2; } .pa-work--feature { grid-column:span 1; }
  .pa-look { grid-template-columns:minmax(0, 1fr); gap:12px; }
}
@media (max-width: 560px) {
  .pa-work--feature { grid-column:span 2; }
  .pa-look dl { grid-template-columns:minmax(0, 1fr); }
  .pa-look dt { border-bottom:0; padding:18px 0 0; } .pa-look dd { padding:4px 0 18px; }
}
'''

WORKS = [
    ('門神彩繪', True, '門神守護廟門，也迎接每一位信眾。畫中神將頭戴寶冠、身披戰甲，持劍執龍，衣甲紋樣與飄帶在紅底上層層展開。', '', ''),
    ('藻井藝術', True, '藻井是殿頂向上收攏的斗拱結構，層層出挑、環環相扣，匯聚到中央的太極八卦，寓意天地調和、護佑殿堂。', '', ''),
    ('正殿彩繪', False, '牆面與殿頂以青綠為底，游龍穿梭於祥雲之間，與金色神龕相互映照。', '橫式 4:3', '18% center'),
    ('觀音殿彩繪', False, '殿前頂棚的長形藻井層層疊彩，中央金色瑞鳥展翅，四周青藍與朱紅紋樣環繞，下方便是「觀音殿」匾額。', '橫式 4:3', ''),
    ('佛祖殿彩繪', False, '整面牆繪出觀世音菩薩立於祥雲之間，侍者相隨、白鳥銜珠飛來，畫面開闊寧靜。', '橫式 4:3', 'center 30%'),
]


def paintings():
    items = ''
    for name, big, text, hint, pos in WORKS:
        items += f'''<article class="pa-work{' pa-work--feature' if big else ''} pa-reveal">
  <div class="pa-work__frame">{photo(name, hint=hint, cap=f"{name}｜{text}", pos=pos)}</div>
  <div class="pa-plate"><h3 class="pa-h3">{name}</h3><p>{text}</p></div>
</article>
'''
    return hero('04', '宗教藝術', '門神彩繪・殿宇彩繪・藻井藝術', '以彩繪、壁畫與藻井，呈現佛道文化與神聖意涵。門板、牆面與殿頂，處處都是可以細讀的作品。',
                [(site(10), 'center 20%'), (site(9), ''), (site(8), '82% center')]) + f'''
<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">彩繪與藻井藝術圖庫</h2>
    <p class="pa-lead">點選作品可放大細看，左右鍵切換。</p>
    <div class="pa-works">
{items}    </div>
  </div>
</section>
<section class="pa-sec">
  <div class="pa-wrap pa-look">
    <h2 class="pa-h2">怎麼欣賞<br>宮廟彩繪</h2>
    <dl>
      <dt>看題材</dt><dd>神佛人物、歷史故事、花鳥瑞獸各有寓意。蓮花代表清淨，龍象徵威儀與祥瑞。</dd>
      <dt>看工序</dt><dd>傳統彩繪先打底、起稿，再勾線、敷彩，重點處貼上金箔，讓畫面在殿內光線下仍然明亮。</dd>
      <dt>看落款</dt><dd>不少作品會在邊角留下畫師或敬獻者的姓名，是認識宮廟歷史的線索。</dd>
    </dl>
  </div>
</section>
'''


# ───────── 05 特色文化：主題圖片卡片 ─────────
FEATURE_CSS = '''
.pa-cards { display:flex; gap:16px; margin-top:36px; height:clamp(520px, 44vw, 760px); }
.pa-card { position:relative; flex:1 1 0; min-width:0; overflow:hidden; background:#3a1510; transition:flex-grow .7s cubic-bezier(.2,.8,.2,1) !important; }
.pa-card:hover { flex-grow:1.35; }
.pa-card img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; }
.pa-card .pa-ph { padding-bottom:260px; }
.pa-card .pa-ph span { display:none; }
.pa-card__text { position:absolute; left:0; right:0; bottom:0; padding:110px clamp(20px, 2.2vw, 40px) clamp(22px, 2.2vw, 36px); background:linear-gradient(transparent, rgba(24,9,6,.86) 38%, rgba(24,9,6,.95)); color:#fff; pointer-events:none; }
.pa-card__text p { font-size:clamp(16px, 1.2vw, 18px); color:var(--on-dark); line-height:1.85; }
.pa .pa-card .pa-h3 { color:#fff !important; font-size:clamp(24px, 2.3vw, 36px) !important; }
.pa-visit { display:grid; grid-template-columns:minmax(0, 1.2fr) minmax(0, 2fr); gap:clamp(24px, 5vw, 88px); align-items:center; }
.pa-visit dl { display:grid; grid-template-columns:repeat(3, auto); justify-content:space-between; gap:24px; }
.pa-visit dt { color:var(--red); font-weight:600; letter-spacing:.15em; font-size:15px; }
.pa-visit dd { font-size:clamp(17px, 1.4vw, 21px); font-weight:600; }
@media (max-width: 900px) {
  .pa-cards { flex-direction:column; height:auto; }
  .pa-card { flex:none; height:clamp(420px, 110vw, 560px); }
  .pa-visit, .pa-visit dl { grid-template-columns:minmax(0, 1fr); }
  .pa-visit dl { gap:14px; }
}
'''

CARDS = [
    ('祈願亭', '亭中懸掛「祈願亭」匾額，金底紅字的「佛」字居中，木聯與銅鐘相伴。在這裡靜下心，把願望說給神明聽。', 'center 30%'),
    ('三十六官將彩繪', '三十六官將是民間信仰中護衛宮廟、驅邪鎮境的神將。太歲燈上方的兩面壁畫各繪十八位，或騎猛獸、或乘飛禽，身旁題寫名號。', ''),
    ('祈願燈座', '一格一格的暖黃燈座排滿整面牆，每一盞燈，都寄託著一份平安的心願。', ''),
]


def features():
    cards = ''.join(f'''<article class="pa-card">{photo(n, hint="直式 3:4", cap=f"{n}｜{t}", pos=p)}<div class="pa-card__text"><h3 class="pa-h3">{n}</h3><p>{t}</p></div></article>
''' for n, t, p in CARDS)
    return hero('05', '特色文化', '祈願亭・三十六官將・祈願燈座', '平安宮獨具的祈願角落與神將彩繪，讓護佑與祈福，成為看得見、走得進的日常。',
                [(site(11), ''), (site(12), '')]) + f'''
<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">值得停下腳步的地方</h2>
    <div class="pa-cards">
{cards}    </div>
  </div>
</section>
<section class="pa-sec pa-sec--alt" style="padding-top:56px;padding-bottom:56px">
  <div class="pa-wrap pa-visit">
    <h2 class="pa-h2" style="margin-bottom:0 !important">親自走一趟</h2>
    <dl>
      <div><dt>開放時間</dt><dd>06:00 – 19:30</dd></div>
      <div><dt>地址</dt><dd>臺南市北區文賢三街 320 巷 66 號</dd></div>
      <div><dt>電話</dt><dd>(06) 358-3052</dd></div>
    </dl>
  </div>
</section>
'''


HEAD = '''<script src="https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@v0.4.0/dist/effects.js" defer></script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;600;900&display=swap">
'''
TAIL = '''<div class="pa-lb" id="pa-lb"><button type="button" class="pa-lb__prev" aria-label="上一張">‹</button><img alt=""><p></p><button type="button" class="pa-lb__next" aria-label="下一張">›</button></div>
'''


def page(css, body, nav=None):
    base = (HERE / 'culture.css').read_text(encoding='utf-8')
    style = base.rstrip() + '\n\n' + css.strip() + '\n'
    bad = re.search(r'[<>&]', style)
    assert not bad, f'CSS 不可以出現 {bad.group()}：{style[max(0, bad.start() - 40):bad.start() + 20]!r}'
    fade = '<div data-rb="FadeIn" data-target=".pa-reveal" data-distance="30" data-threshold="0.08"></div>\n' if 'pa-reveal' in body else ''
    html = (f'{HEAD}\n<style>\n{style}</style>\n\n<div class="pa">\n{body}\n{next_nav(nav) if nav else ""}\n{fade}{TAIL}</div>\n\n'
            f'<script>\n{(HERE / "culture.js").read_text(encoding="utf-8")}</script>\n')
    assert '<!--' not in html, 'DUDA 會把 HTML 註解顯示成文字'
    return html


if __name__ == '__main__':
    for name, html in {
        'intro': page(INTRO_CSS, intro()),
        'halls': page(HALLS_CSS, halls(), 'halls'),
        'crafts': page(CRAFTS_CSS, crafts(), 'crafts'),
        'paintings': page(PAINT_CSS, paintings(), 'paintings'),
        'features': page(FEATURE_CSS, features(), 'features'),
    }.items():
        f = OUT / f'pinan-culture-{name}.html'
        f.write_text(html, encoding='utf-8', newline='\n')
        print(f.name, len(html), '字元，待補照片', html.count('class="pa-ph"'))
