"""產生「開基溫府千歲」「開基溫府夫人」兩頁優化版，沿用平安宮文化的樣式與燈箱。

內容來源：現有兩頁文字、宮內「台南市平安宮沿革」碑文（HB6_4743）、神尊實拍照。傳說一律寫「相傳」。
執行：python -X utf8 pages/pinan-culture-src/build_wen.py [--local]
"""
import sys

import build as b

LOCAL = '--local' in sys.argv
BASE = '/assets/pinan/wen/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-wen-1/assets/pinan/wen/'
QS, FR, ALL = '/wenfu-qiansui', '/wenfu-furen', '/deities'

CSS = '''
.pw-hero { background:linear-gradient(115deg, #24100c 0%, #4a1812 58%, #6e1d17 100%); color:#fff; padding:clamp(40px, 5vw, 80px) 0; overflow:hidden; }
.pw-hero__grid { display:grid; grid-template-columns:minmax(0, 1.1fr) minmax(0, 1fr); gap:clamp(32px, 5vw, 96px); align-items:center; }
.pw-hero .pa-hero__title { font-size:clamp(38px, 5vw, 86px); }
.pw-pics { display:grid; grid-template-columns:minmax(0, 1.55fr) minmax(0, 1fr); gap:clamp(10px, 1.4vw, 22px); align-items:end; max-width:720px; }
.pw-pics figure { border:clamp(5px, .6vw, 9px) solid #b98a35; outline:1px solid #6b4a17; box-shadow:0 26px 60px rgba(0,0,0,.5); background:#fff; overflow:hidden; }
.pw-pics img { width:100%; height:auto; aspect-ratio:4/5; object-fit:cover; }
.pw-pics figure:nth-child(2) img { aspect-ratio:2/3; }

.pw-facts { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); border-bottom:1px solid rgba(156,43,34,.25); }
.pw-facts div { padding:clamp(22px, 2.6vw, 40px) clamp(12px, 1.6vw, 28px); border-left:1px solid rgba(156,43,34,.25); }
.pw-facts div:first-child { border-left:0; padding-left:0; }
.pw-facts dt { font-size:15px; color:var(--red); font-weight:600; letter-spacing:.16em; }
.pw-facts dd { font-size:clamp(20px, 1.9vw, 30px); font-weight:900; line-height:1.5; letter-spacing:.06em; }

.pw-duo { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pw-duo--wide { grid-template-columns:minmax(0, 1.35fr) minmax(0, 1fr); }
.pw-pic { position:relative; overflow:hidden; background:var(--paper-dk); }
.pw-pic img { width:100%; height:100%; object-fit:cover; }
.pw-note { font-size:14px; color:var(--muted); margin-top:10px !important; }
.pa-sec--dark .pw-note { color:var(--on-dark-2); }
.pw-text p { font-size:clamp(16px, 1.2vw, 18px); }
.pw-text p + p { margin-top:.8em; }

.pw-tale { list-style:none; margin:0; padding:0; }
.pw-tale li { padding:18px 0; border-top:1px solid rgba(156,43,34,.28); }
.pw-tale li:first-child { border-top:0; padding-top:0; }
.pw-tale p { font-size:clamp(16px, 1.2vw, 18px); }

.pw-line { list-style:none; margin:clamp(32px, 4vw, 56px) 0 0; padding:0; display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); }
.pw-line li { position:relative; padding:28px clamp(12px, 1.6vw, 30px) 0 0; border-top:2px solid var(--gold); }
.pw-line li::before { content:""; position:absolute; top:-8px; left:0; width:14px; height:14px; border-radius:50%; background:var(--gold-hi); box-shadow:0 0 0 5px rgba(244,215,127,.2); }
.pw-line b { display:block; color:var(--gold-hi); font-size:clamp(18px, 1.5vw, 24px); letter-spacing:.06em; line-height:1.4; }
.pw-line small { display:block; color:var(--on-dark-2); font-size:14px; }
.pw-line p { margin-top:10px; color:var(--on-dark); font-size:16px; }

.pw-look { display:grid; grid-template-columns:minmax(0, 1.5fr) minmax(0, 1fr); gap:clamp(20px, 3vw, 52px); margin-top:36px; align-items:start; }
.pw-look .pw-pic { aspect-ratio:3/2; margin-bottom:18px; }
.pw-look article:nth-child(2) .pw-pic { aspect-ratio:1/1; }
.pw-look--even { grid-template-columns:repeat(2, minmax(0, 1fr)); }
.pw-look--even article:nth-child(2) .pw-pic { aspect-ratio:3/2; }
.pw-look p { font-size:clamp(16px, 1.2vw, 18px); }

.pw-wish { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:clamp(12px, 1.6vw, 26px); margin:32px 0 0; padding:0; list-style:none; }
.pw-wish li { padding:26px 12px; text-align:center; border:1.5px solid var(--gold); background:#fffaf0; color:var(--red-dk); font-size:clamp(19px, 1.7vw, 26px); font-weight:900; letter-spacing:.12em; }

.pw-day { font-size:clamp(34px, 4.4vw, 72px) !important; font-weight:900; color:var(--gold-hi); line-height:1.3; letter-spacing:.06em; margin-bottom:14px !important; }
.pw-go { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:18px; }
.pw-go .pa-next__card { aspect-ratio:2.2/1; }

@media (max-width: 1000px) {
  .pw-line { grid-template-columns:minmax(0, 1fr); margin-left:8px; }
  .pw-line li { border-top:0; border-left:2px solid var(--gold); padding:0 0 28px 28px; }
  .pw-line li:last-child { padding-bottom:0; }
  .pw-line li::before { top:6px; left:-8px; }
}
@media (max-width: 820px) {
  .pw-hero__grid, .pw-duo, .pw-duo--wide, .pw-look, .pw-look--even { grid-template-columns:minmax(0, 1fr); }
  .pw-facts, .pw-wish { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pw-facts div:nth-child(odd) { border-left:0; padding-left:0; }
  .pw-facts div:nth-child(n+3) { border-top:1px solid rgba(156,43,34,.25); }
  .pw-look article:nth-child(2) .pw-pic { aspect-ratio:3/2; }
}
@media (max-width: 480px) { .pw-go { grid-template-columns:minmax(0, 1fr); } .pw-wish li { padding:18px 8px; } }
'''


def pic(name, alt, cap=None, pos='', ratio='', url=None):
    st = f' style="object-position:{pos}"' if pos else ''
    ra = f' style="aspect-ratio:{ratio}"' if ratio else ''
    return f'<div class="pw-pic pa-reveal"{ra}><img src="{url or BASE + name + ".jpg"}" alt="{alt}" data-cap="{cap or alt}" loading="lazy"{st}></div>'


def hero(title, sub, lead, a, c):
    figs = ''.join(f'<figure><img src="{BASE}{n}.jpg" alt="{t}" data-cap="{t}"></figure>' for n, t in (a, c))
    return f'''<header class="pw-hero">
  <div class="pa-wrap pw-hero__grid">
    <div>
      <div class="pa-crumb"><a href="/belief">信仰文化</a><span>{title}</span></div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(38px, 5vw, 86px)" data-color="#fff" data-font-weight="900">{title}</div>
      <p class="pa-hero__sub">{sub}</p>
      <p class="pa-hero__lead">{lead}</p>
    </div>
    <div class="pw-pics">{figs}</div>
  </div>
</header>'''


def facts(rows):
    return '<div class="pa-wrap"><dl class="pw-facts">' + ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in rows) + '</dl></div>'


def festival(lead, extra):
    return f'''<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap pw-duo">
    {pic('pair', '平安宮供奉的溫府夫人與溫府千歲', '溫府夫人（左）與溫府千歲（右）', ratio='5/4')}
    <div class="pw-text">
      <h2 class="pa-h2">聖誕與祭典</h2>
      <p class="pw-day">農曆四月廿五</p>
      <p>{lead}</p>
      <p>{extra}</p>
    </div>
  </div>
</section>'''


def more(url, img, title, small):
    return f'''<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">繼續認識平安宮神尊</h2>
    <div class="pw-go">
      <a class="pa-next__card" href="{url}"><img src="{BASE}{img}.jpg" alt="{title}" loading="lazy" style="object-position:center 58%"><span class="pa-next__label"><small>{small}</small>{title}</span></a>
      <a class="pa-next__card" href="{ALL}"><img src="{b.site(1)}" alt="平安宮正殿" loading="lazy"><span class="pa-next__label"><small>天公壇與正殿</small>平安宮眾神信仰</span></a>
    </div>
    <a class="pa-back" href="/belief">回到信仰文化</a>
  </div>
</section>'''


def qiansui():
    return hero('開基溫府千歲', '平安宮開基主神', '溫府千歲又稱溫王爺，相傳奉玉旨代天巡狩，驅邪除瘟、護境安民。自民國三十五年開光以來，始終是平安宮的信仰核心。',
                ('qs-portrait', '開基溫府千歲'), ('qs-full', '開基溫府千歲神尊與龍椅')) + facts([
                    ('尊稱', '溫王爺、溫千歲'), ('神尊', '七寸'), ('開光', '民國 35 年'), ('神格', '代天巡狩')]) + f'''
<section class="pa-sec">
  <div class="pa-wrap pw-duo pw-duo--wide">
    <div>{pic('', '溫鴻救駕情境示意圖', '溫鴻與結義兄弟救駕｜情境示意圖', ratio='16/10', url=b.CDN + 'HB6_3487-4-1920w.jpg')}<p class="pw-note">情境示意圖</p></div>
    <div>
      <div class="pa-kicker">相傳的生平</div>
      <h2 class="pa-h2">從溫鴻到溫府千歲</h2>
      <ol class="pw-tale">
        <li><h3 class="pa-h3">山東人溫鴻</h3><p>相傳千歲本名溫鴻，字德修，隋大業五年（609 年）生，祖籍山東濟南府歷城縣，一說青州。</p></li>
        <li><h3 class="pa-h3">三十六人救駕</h3><p>唐貞觀年間，太宗微服出巡遇險，溫鴻與結義兄弟共三十六人捨身相救，獲賜進士出身。</p></li>
        <li><h3 class="pa-h3">平亂封王爺</h3><p>溫鴻出任山西知府，率軍平定盜寇，因功受封「王爺」。</p></li>
        <li><h3 class="pa-h3">海上罹難，代天巡狩</h3><p>三十六人奉旨巡行天下，不幸在海上遇難。太宗悲痛，追封「代天巡狩」，下令建廟奉祀。</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <div class="pa-kicker">依宮內沿革碑文</div>
    <h2 class="pa-h2">千歲來到平安宮</h2>
    <ol class="pw-line">
      <li><b>約民國 25 年</b><small>約 1936 年</small><p>千歲由北門蚵寮蔡家迎請至臺南市區，並往南鯤鯓代天府迎請香火，於王加再家中奉祀，定名「平安堂」。</p></li>
      <li><b>二戰期間</b><small>疏開避難</small><p>遷至勝利路，繼續濟世。</p></li>
      <li><b>民國 35 年</b><small>1946 年</small><p>千歲指示雕塑金身，於臺灣首府天壇開光，奉玉旨升格為「平安宮」。</p></li>
      <li><b>民國 87 年</b><small>1998 年</small><p>信眾同心建廟，於文元里現址動土興工。</p></li>
      <li><b>民國 92 年</b><small>2003 年</small><p>新廟完工，農曆二月十七日夜子時入火安座。</p></li>
    </ol>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap">
    <h2 class="pa-h2">細看開基神尊</h2>
    <div class="pw-look pw-look--even">
      <article>{pic('qs-throne', '開基溫府千歲的金雕龍椅', '龍椅金雕｜兩側刻「國泰民安」「風調雨順」')}<h3 class="pa-h3">金龍盤踞的神椅</h3><p>椅前金雕是一條正面盤踞的龍，兩側刻著「國泰民安」「風調雨順」，正是信眾對千歲的祈願。</p></article>
      <article>{pic('plaque', '正殿匾額，題代天巡狩溫府千歲溫府夫人', '正殿匾額｜代天巡狩　溫府千歲　溫府夫人')}<h3 class="pa-h3">正殿的「代天巡狩」匾</h3><p>正殿神龕上方的藍底金字匾，並列溫府千歲與溫府夫人的尊號。</p></article>
    </div>
  </div>
</section>

''' + festival('依平安宮祭典紀錄，這天是溫府千歲與溫府夫人的聖誕紀念日。信眾齊聚宮中祝壽、獻供、上香祈福。',
               '臺灣也有部分奉祀溫府千歲的宮廟，以農曆十一月初一為聖誕。王爺信仰的祭典還包括進香謁祖、遶境巡安與建醮祈安，祈求合境平安、風調雨順。') + '\n\n' + more(FR, 'fr-portrait', '開基溫府夫人', '與千歲同尊')


def furen():
    return hero('開基溫府夫人', '慈德護佑・闔家平安', '溫府夫人又稱夫人媽，與溫府千歲同為平安宮的開基神尊。千歲威嚴，夫人慈和，庇佑信眾家庭和樂、福壽雙全。',
                ('fr-portrait', '開基溫府夫人'), ('fr-full', '開基溫府夫人神尊與鳳椅')) + facts([
                    ('尊稱', '夫人媽'), ('神尊', '七寸'), ('開光', '民國 35 年'), ('護佑', '家庭圓滿')]) + f'''
<section class="pa-sec">
  <div class="pa-wrap pw-duo pw-duo--wide">
    <div>{pic('', '早年在家中奉祀的情境示意圖', '早年在家中奉祀｜情境示意圖', ratio='16/10', url=b.CDN + 'HB6_1-1920w.jpg')}<p class="pw-note">情境示意圖</p></div>
    <div class="pw-text">
      <div class="pa-kicker">信仰淵源</div>
      <h2 class="pa-h2">從家中的平安堂開始</h2>
      <p>日治末期，信眾依溫府千歲指示，前往南鯤鯓代天府迎請五府千歲、五府十三兄弟、溫府千歲與溫府夫人的香火，奉祀在王加再家中，名為「平安堂」。</p>
      <p>民國三十五年（1946 年），平安堂雕塑千歲與夫人金身，在忠義路的臺灣首府天壇開光，並奉玉旨升格為「平安宮」。夫人奉領旨令，護持溫府王爺，從此與千歲一同守護信眾。</p>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap">
    <div class="pa-kicker">家庭與眷屬的守護者</div>
    <h2 class="pa-h2">信眾向夫人祈求什麼</h2>
    <p class="pa-lead">王爺夫人不只是陪祀神尊。在民間信仰中，祂統領王爺宮殿的內眷，也照看每個家庭的日常。</p>
    <ul class="pw-wish"><li>夫妻和睦</li><li>家庭圓滿</li><li>子女平安</li><li>福壽綿長</li></ul>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">細看開基神尊</h2>
    <div class="pw-look">
      <article>{pic('fr-throne', '開基溫府夫人的金雕鳳椅', '鳳椅金雕｜雙鳳與花卉')}<h3 class="pa-h3">雙鳳相對的神椅</h3><p>千歲坐龍椅，夫人坐鳳椅。椅前金雕一對鳳鳥，中間是盛開的花卉，兩側同樣刻著「國泰民安」「風調雨順」。</p></article>
      <article>{pic('fr-side', '開基溫府夫人側面', '開基溫府夫人｜鳳冠與繡袍', pos='32% center')}<h3 class="pa-h3">鳳冠與繡袍</h3><p>頭戴綴滿紅絨球的鳳冠，身披紅底繡袍，神情端莊祥和。</p></article>
    </div>
  </div>
</section>

''' + festival('依平安宮祭典紀錄，這天是溫府千歲與溫府夫人的聖誕紀念日。信眾齊聚宮中祝壽、獻供、上香祈福。',
               '大家在這天祈求家庭和樂、身體健康、福壽雙全，也把敬神惜福的心意一代代傳下去。') + '\n\n' + more(QS, 'qs-portrait', '開基溫府千歲', '平安宮開基主神')


if __name__ == '__main__':
    for name, fn in (('qiansui', qiansui), ('furen', furen)):
        f = b.OUT / f'pinan-wen-{name}{"-local" if LOCAL else ""}.html'
        html = b.page(CSS, fn())
        f.write_text(html, encoding='utf-8', newline='\n')
        print(f.name, len(html), '字元')
