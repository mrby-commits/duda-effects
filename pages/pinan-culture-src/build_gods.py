"""產生「平安宮眾神信仰」優化版，沿用平安宮文化的樣式與千歲、夫人頁的版型。

內容來源：書面資料（書面\\2）、現有眾神信仰頁文字、殿內實拍照。
執行：python -X utf8 pages/pinan-culture-src/build_gods.py [--local]
"""
import build as b
import build_wen as w

LOCAL = w.LOCAL
BASE = '/assets/pinan/gods/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-gods-1/assets/pinan/gods/'
CAMP = b.CDN + 'god01-1920w.jpg'

CSS = w.CSS + '''
.pg-map { margin-top:clamp(28px, 3vw, 44px); }
.pg-map + .pg-map { margin-top:clamp(36px, 4vw, 60px); }
.pg-map__name { display:flex; flex-wrap:wrap; align-items:baseline; gap:6px 18px; }
.pg-map__name small { font-size:15px; color:var(--muted); letter-spacing:.08em; }
.pg-seats { display:grid; grid-template-columns:1fr 1fr 1.7fr 1fr 1fr; gap:clamp(8px, 1vw, 16px); margin-top:14px; }
.pg-seats--3 { grid-template-columns:1fr 1.7fr 1fr; }
.pa .pg-seat { position:relative; display:block; overflow:hidden; height:clamp(220px, 22vw, 380px); background:#3a1510; color:#fff; }
.pg-seat img { width:100%; height:100%; object-fit:cover; transition:transform .8s cubic-bezier(.2,.8,.2,1); }
.pg-seat:hover img { transform:scale(1.05); }
.pg-seat::after { content:""; position:absolute; inset:0; background:linear-gradient(180deg, transparent 45%, rgba(18,8,6,.9)); }
.pg-seat span { position:absolute; z-index:1; left:12px; right:12px; bottom:14px; text-align:center; font-size:clamp(17px, 1.5vw, 24px); font-weight:900; letter-spacing:.08em; line-height:1.45; }

.pg-gods { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(32px, 4vw, 64px) clamp(24px, 4vw, 72px); margin-top:clamp(32px, 4vw, 56px); }
.pg-god { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.15fr); gap:clamp(18px, 2vw, 34px); align-items:start; scroll-margin-top:110px; }
.pg-god .pw-pic { aspect-ratio:4/5; }
.pg-date { display:inline-block; font-size:15px; font-weight:700; letter-spacing:.1em; color:var(--gold-hi); border-bottom:1px solid var(--gold); padding-bottom:2px; margin-bottom:10px !important; }
.pa-sec:not(.pa-sec--dark) .pg-date { color:var(--red); }
.pg-god p { font-size:clamp(16px, 1.1vw, 18px); }
.pg-god p + p { margin-top:.7em; }
.pg-top { scroll-margin-top:110px; }

.pg-year { list-style:none; margin:clamp(28px, 3vw, 44px) 0 0; padding:0; display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); column-gap:clamp(24px, 4vw, 72px); }
.pg-year li { padding:22px 0; border-top:1px solid rgba(156,43,34,.35); }
.pg-year b { display:block; font-size:clamp(24px, 2.2vw, 36px); font-weight:900; color:var(--red-dk); line-height:1.4; letter-spacing:.06em; }
.pg-year span { font-size:clamp(17px, 1.2vw, 19px); }

.pg-camps { list-style:none; margin:24px 0 0; padding:0; display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:10px; }
.pg-camps li { text-align:center; font-weight:900; font-size:clamp(17px, 1.3vw, 21px); letter-spacing:.06em; line-height:1.5; }
.pg-camps li::before { content:""; display:block; height:64px; margin-bottom:8px; background:var(--f); clip-path:polygon(0 0, 100% 0, 100% 72%, 50% 100%, 0 72%); }
.pg-camps li:nth-child(3)::before { background:linear-gradient(#cdbd9f, #cdbd9f) top/100% 4px no-repeat, var(--f); }
.pg-camps small { display:block; font-size:14px; font-weight:600; color:var(--muted); }

@media (max-width: 1100px) { .pg-gods { grid-template-columns:minmax(0, 1fr); } }
@media (max-width: 820px) {
  .pg-seats { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pg-seats .is-main { grid-column:1 / -1; order:-1; }
  .pa .pg-seat { height:200px; }
  .pg-year { grid-template-columns:repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 480px) {
  .pg-god { grid-template-columns:minmax(0, 1fr); }
  .pg-god .pw-pic { aspect-ratio:1/1; }
  .pg-camps { gap:6px; }
  .pg-camps li::before { height:48px; }
}
'''


def pic(name, alt, cap=None, **k):
    return w.pic(name, alt, cap, url=k.pop('url', BASE + name + '.jpg'), **k)


SEAT_ALT = {
    'mazu': '天公壇天上聖母',
    'beidou': '天公壇北斗星君',
    'altar': '天公壇玉皇上帝、三官大帝與五府千歲神龕',
    'nandou': '天公壇南斗星君',
    'guan': '天公壇關聖帝君',
    'fude': '正殿福德正神',
    'zhendian': '正殿溫府千歲與溫府夫人',
    'zhusheng': '正殿註生娘娘',
}


def seat(to, img, name, main=False, pos='center'):
    return f'<a class="pg-seat{" is-main" if main else ""}" href="#{to}"><img src="{BASE}{img}.jpg" alt="{SEAT_ALT[img]}" loading="lazy" style="object-position:{pos}"><span>{name}</span></a>'


def god(gid, img, name, date, *ps, cap=None):
    d = f'<p class="pg-date">{date}</p>' if date else ''
    return f'<article class="pg-god" id="{gid}">{pic(img, name, cap or name)}<div><h3 class="pa-h3">{name}</h3>{d}' + ''.join(f'<p>{p}</p>' for p in ps) + '</div></article>'


def body():
    figs = ''.join(f'<figure><img src="{BASE}{n}.jpg" alt="{t}" data-cap="{t}"></figure>' for n, t in (('yuhuang', '天公壇主神龕'), ('seat', '正殿主神龕')))
    return f'''<header class="pw-hero">
  <div class="pa-wrap pw-hero__grid">
    <div>
      <div class="pa-crumb"><a href="/belief">信仰文化</a><span>平安宮眾神信仰</span></div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(36px, 4.6vw, 80px)" data-color="#fff" data-font-weight="900" style="font-size:clamp(36px, 4.6vw, 80px)">眾神信仰</div>
      <p class="pa-hero__sub">一樓正殿・二樓天公壇</p>
      <p class="pa-hero__lead">一樓正殿奉祀溫府千歲與溫府夫人，二樓天公壇供奉玉皇上帝。從千歲、星君到媽祖與關聖帝君，一次認識平安宮的神尊。</p>
    </div>
    <div class="pw-pics">{figs}</div>
  </div>
</header>

<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">神尊在哪裡</h2>
    <p class="pa-lead">依照面向神龕時由左到右的位置排列，點選神尊可以直接看介紹。</p>
    <div class="pg-map">
      <div class="pg-map__name"><h3 class="pa-h3">二樓　天公壇</h3></div>
      <div class="pg-seats">
        {seat('g-mazu', 'mazu', '天上聖母')}{seat('g-beidou', 'beidou', '北斗星君', pos='center 80%')}{seat('g-yuhuang', 'altar', '玉皇上帝<br>三官大帝・五府千歲', True)}{seat('g-nandou', 'nandou', '南斗星君', pos='center 80%')}{seat('g-guan', 'guan', '關聖帝君')}
      </div>
    </div>
    <div class="pg-map">
      <div class="pg-map__name"><h3 class="pa-h3">一樓　正殿</h3></div>
      <div class="pg-seats pg-seats--3">
        {seat('g-fude', 'fude', '福德正神', pos='center 70%')}{seat('g-wen', 'zhendian', '溫府千歲・溫府夫人', True, 'center 40%')}{seat('g-zhusheng', 'zhusheng', '註生娘娘', pos='center 70%')}
      </div>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <div class="pw-duo pw-duo--wide pg-top" id="g-yuhuang">
      {pic('tiangong', '平安宮天公壇', '天公壇｜正中供奉玉皇上帝、三官大帝與五府千歲', ratio='3/2')}
      <div class="pw-text">
        <div class="pa-kicker">二樓</div>
        <h2 class="pa-h2">天公壇</h2>
        <p class="pg-date">玉皇上帝祭拜大典　農曆正月初九</p>
        <p>正中央供奉玉皇上帝、三官大帝與五府千歲。供奉五府千歲，是遵照溫府千歲的指示，彰顯溫府千歲與五府十三千歲的結拜兄弟情誼。</p>
        <p>殿內設有建醮祈福斗燈，內殿供奉平安燈、財利燈與藥師燈。宮中新雕的神像，也在這裡奉旨開光。</p>
      </div>
    </div>
    <div class="pg-gods">
      {god('g-beidou', 'beidou', '北斗星君', '聖誕　農曆八月初三', '又稱北斗七元星君、北斗九皇大帝，統御北方。', '主掌解厄、消災、註死與本命元辰，考核世人功過。')}
      {god('g-nandou', 'nandou', '南斗星君', '聖誕　農曆九月初一', '又稱南斗六司星君，統御南方。', '主掌註生、延壽、賜福與度厄。相傳與北斗星君同為斗姆元君之子。')}
      {god('g-mazu', 'mazu', '開基湄洲分靈天上聖母', '聖誕　農曆三月廿三', '由湄洲祖廟直屬分靈，平安宮曾多次護送聖母返回湄洲謁祖進香。', '奉溫府千歲指示，謁祖時再迎請二媽、三媽，以及千里眼、順風耳將軍回宮。', cap='開基湄洲分靈天上聖母神龕')}
      {god('g-guan', 'guan', '鎮殿關聖帝君', '聖誕　農曆六月廿四', '驅邪除癘、主持公道，以忠義為世人所敬。', '關平太子與周倉將軍隨祀在側。', cap='鎮殿關聖帝君神龕')}
    </div>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap">
    <div class="pw-duo pw-duo--wide pg-top" id="g-wen">
      {pic('zhendian', '鎮殿溫府夫人、溫府二千歲與溫府千歲', '後排左起：溫府夫人、溫府二千歲、溫府千歲｜前排：劍將軍與印將軍', ratio='3/2')}
      <div class="pw-text">
        <div class="pa-kicker">一樓</div>
        <h2 class="pa-h2">正殿</h2>
        <p>正殿以黃色系為主，採「亭臺樓閣」的設計，民國八十七年（1998 年）動土，民國九十二年（2003 年）入火安座。</p>
        <p>鎮殿溫府千歲與溫府夫人的神像，出自臺南府城雕刻師林秋銘之手；頭上的銀帽與紙帽，是神明帽飾師傅春福師的早期作品。</p>
        <p>溫府二千歲與劍將軍、印將軍，是平安宮出巡遶境時的主要神尊。</p>
      </div>
    </div>
    <div class="pg-gods">
      {god('g-fude', 'fude', '福德正神', '', '守護金銀財寶與地方安寧，也維繫陰陽平衡。', '范謝將軍與文武判官一同奉祀在此。', cap='福德正神神龕')}
      {god('g-zhusheng', 'zhusheng', '註生娘娘', '', '與十二婆姐一同護佑生育，守護幼兒平安長大。', cap='註生娘娘與十二婆姐')}
      {god('g-huye', 'huye', '虎爺將軍', '', '奉祀在神龕底座，鎮邪驅魔。', '守護廟境，也守護文元校區的孩子。')}
      {god('g-jinlong', 'jinlong', '金龍太子', '', '五營之中統領中營，率領兵馬鎮守平安宮。')}
    </div>
    <p class="pw-note" style="margin-top:32px !important">觀世音菩薩與地藏王菩薩原奉祀於正殿左右偏殿，已於 2025 年遷至後方的觀音殿。</p>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap pw-duo">
    {pic('', '平安宮五營', '南鯤府兵將營', ratio='4/3', url=CAMP)}
    <div class="pw-text">
      <h2 class="pa-h2">南鯤府兵將營</h2>
      <p>每年農曆過年前夕，平安宮前往南鯤鯓代天府焚香祈請，恭請五營兵將派駐宮中，奉溫府千歲旨意護衛地方、驅邪鎮煞。</p>
      <ul class="pg-camps"><li style="--f:#2f6b4f">東營<small>青旗</small></li><li style="--f:#b3261e">南營<small>紅旗</small></li><li style="--f:#fffdf8">西營<small>白旗</small></li><li style="--f:#1d1a18">北營<small>黑旗</small></li><li style="--f:#e0a92b">中營<small>黃旗</small></li></ul>
      <h3 class="pa-h3" style="margin-top:28px !important">犒軍</h3>
      <p>每逢特定節日，宮中備妥飯菜與茶酒祭拜兵將，感謝護佑之勞，稱為「犒軍」或「賞軍」。</p>
    </div>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">神尊聖誕與祭典</h2>
    <ol class="pg-year">
      <li><b>正月初九</b><span>玉皇上帝祭拜大典</span></li>
      <li><b>三月廿三</b><span>天上聖母聖誕</span></li>
      <li><b>四月廿五</b><span>溫府千歲、溫府夫人聖誕</span></li>
      <li><b>六月廿四</b><span>關聖帝君聖誕</span></li>
      <li><b>八月初三</b><span>北斗星君聖誕</span></li>
      <li><b>九月初一</b><span>南斗星君聖誕</span></li>
    </ol>
    <p class="pw-note">以上皆為農曆日期。</p>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">參拜時，也看看這裡</h2>
    <div class="pw-look pw-look--even">
      <article>{pic('mural', '三十六官將彩繪', '三十六官將彩繪壁畫')}<h3 class="pa-h3">三十六官將彩繪與祈願燈</h3><p>天公壇兩側的壁畫，描繪三十六官將「仙界大會師」。兩側另設四座祈願燈座，信眾每年可點太歲燈、光明燈與財利燈。</p></article>
      <article>{pic('corridor', '百年歷史迴廊', '百年歷史迴廊｜正殿右側通道')}<h3 class="pa-h3">百年歷史迴廊</h3><p>位於正殿右側通道，民國一一四年完成，展示平安宮的珍貴史料，包括水墨畫家林晉大師致贈的歷史水墨畫。左側通道則刻有平安宮沿革。</p></article>
    </div>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">認識開基主神</h2>
    <div class="pw-go">
      <a class="pa-next__card" href="{w.QS}"><img src="{w.BASE}qs-portrait.jpg" alt="開基溫府千歲" loading="lazy" style="object-position:center 58%"><span class="pa-next__label"><small>平安宮開基主神</small>開基溫府千歲</span></a>
      <a class="pa-next__card" href="{w.FR}"><img src="{w.BASE}fr-portrait.jpg" alt="開基溫府夫人" loading="lazy" style="object-position:center 58%"><span class="pa-next__label"><small>與千歲同尊</small>開基溫府夫人</span></a>
    </div>
    <a class="pa-back" href="/belief">回到信仰文化</a>
  </div>
</section>'''


if __name__ == '__main__':
    f = b.OUT / f'pinan-gods{"-local" if LOCAL else ""}.html'
    html = b.page(CSS, body())
    f.write_text(html, encoding='utf-8', newline='\n')
    print(f.name, len(html), '字元')
