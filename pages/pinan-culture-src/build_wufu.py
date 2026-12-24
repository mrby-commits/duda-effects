"""產生「五府千歲信仰」頁，沿用平安宮文化與千歲、夫人頁的樣式。

平安宮的部分：書面資料、沿革碑、天公壇實拍照。
五府千歲的部分：南鯤鯓代天府沿革頁（神佛聖誕）、文化部登錄資料與新聞報導；傳說一律寫「相傳」。
執行：python -X utf8 pages/pinan-culture-src/build_wufu.py [--local]
"""
import build as b
import build_gods as g
import build_wen as w

LOCAL = w.LOCAL
BASE = '/assets/pinan/wufu/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-wufu-1/assets/pinan/wufu/'

CSS = w.CSS + '''
.pf-five { list-style:none; margin:clamp(32px, 4vw, 56px) 0 0; padding:0; display:grid; grid-template-columns:repeat(5, minmax(0, 1fr)); gap:clamp(12px, 1.4vw, 24px); }
.pf-five li { display:flex; flex-direction:column; border:1px solid rgba(244,215,127,.45); background:rgba(20,8,6,.35); text-align:center; }
.pf-five__name { padding:clamp(20px, 2vw, 34px) 8px clamp(14px, 1.4vw, 22px); background:linear-gradient(180deg, #9c2b22, #7a1f18); border-bottom:1px solid var(--gold); }
.pf-five__name b { display:block; font-size:clamp(60px, 6.4vw, 116px); line-height:1.15; font-weight:900; color:var(--gold-hi); }
.pf-five__name span { display:block; font-size:clamp(16px, 1.2vw, 20px); font-weight:700; letter-spacing:.14em; color:#fff; }
.pf-five__text { padding:20px clamp(10px, 1.2vw, 22px) 26px; }
.pa .pf-five h3 { margin:0 0 4px !important; font-size:clamp(20px, 1.6vw, 26px) !important; font-weight:900 !important; letter-spacing:.08em; color:#fff !important; line-height:1.5 !important; }
.pf-five__day { font-size:16px; font-weight:700; color:var(--gold-hi); letter-spacing:.04em; margin-bottom:10px !important; }
.pf-five__day span { white-space:nowrap; }
.pf-five__text p { font-size:16px; color:var(--on-dark); }
.pf-line { grid-template-columns:repeat(4, minmax(0, 1fr)); }
.pw-hero .pf-pics { grid-template-columns:minmax(0, 1fr); max-width:760px; justify-self:end; width:100%; }
.pw-hero .pf-pics img { aspect-ratio:9/5; object-position:left center; }

@media (max-width: 1000px) {
  .pf-line { grid-template-columns:minmax(0, 1fr); }
  .pf-five { grid-template-columns:minmax(0, 1fr); }
  .pf-five li { flex-direction:row; text-align:left; align-items:stretch; }
  .pf-five__name { flex:0 0 clamp(112px, 28vw, 180px); border-bottom:0; border-right:1px solid var(--gold); text-align:center; display:flex; flex-direction:column; justify-content:center; }
  .pf-five__text { padding:20px 20px 22px; }
}
@media (max-width: 480px) { .pf-five__name { flex-basis:88px; } .pf-five__text { padding:18px 14px 20px; } }
@media (max-width: 820px) { .pw-hero .pf-pics { justify-self:start; } }
'''

KINGS = (
    ('李', '大王', '李大亮', '四月廿六', '相傳為唐初名將，《舊唐書》與《新唐書》都有他的傳記。民間相傳擅長擇日。'),
    ('池', '二王', '池夢彪', '六月十八', '民間相傳喜好水路，庇佑出海討生活的人。'),
    ('吳', '三王', '吳孝寬', '九月十五', '民間相傳精通地理，能看風水、觀星象。'),
    ('朱', '四王', '朱叔裕', '八月十五', '民間相傳留守代天府，以籤詩為信眾指點迷津。'),
    ('范', '五王', '范承業', '四月廿七', '民間相傳精通醫理，信眾常為病痛前來祈求。'),
)


def pic(name, alt, cap=None, **k):
    return w.pic(name, alt, cap, url=BASE + name + '.jpg', **k)


def king(sur, rank, name, day, text):
    return f'<li><div class="pf-five__name"><b>{sur}</b><span>{rank}</span></div><div class="pf-five__text"><h3>{name}</h3><p class="pf-five__day">聖誕　<span>農曆{day}</span></p><p>{text}</p></div></li>'


def body():
    return f'''<header class="pw-hero">
  <div class="pa-wrap pw-hero__grid">
    <div>
      <div class="pa-crumb"><a href="/belief">信仰文化</a><span>五府千歲信仰</span></div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(36px, 4.6vw, 80px)" data-color="#fff" data-font-weight="900" style="font-size:clamp(36px, 4.6vw, 80px)">五府千歲</div>
      <p class="pa-hero__sub">李・池・吳・朱・范</p>
      <p class="pa-hero__lead">五府千歲是臺灣最廣為人知的王爺信仰之一。平安宮的香火與南鯤鯓代天府相連，二樓天公壇正中央，至今供奉著五府千歲。</p>
    </div>
    <div class="pw-pics pf-pics"><figure><img src="{BASE}five.jpg" alt="平安宮天公壇主神龕" data-cap="天公壇主神龕"></figure></div>
  </div>
</header>

<section class="pa-sec">
  <div class="pa-wrap pw-duo pw-duo--wide">
    {pic('shrine', '天公壇主神龕供奉的神尊', '天公壇主神龕｜供奉玉皇上帝、三官大帝與五府千歲', ratio='3/2')}
    <div>
      <div class="pa-kicker">與平安宮的淵源</div>
      <h2 class="pa-h2">從南鯤鯓迎來的香火</h2>
      <ol class="pw-tale">
        <li><h3 class="pa-h3">迎請香火</h3><p>日治末期，信眾依溫府千歲指示，前往南鯤鯓代天府迎請五府千歲、五府十三兄弟、溫府千歲與溫府夫人的香火，奉祀在王加再家中，名為「平安堂」。</p></li>
        <li><h3 class="pa-h3">供奉在天公壇</h3><p>平安宮遵照溫府千歲的指示，在二樓天公壇供奉五府千歲，彰顯溫府千歲與五府十三千歲的結拜兄弟情誼。</p></li>
        <li><h3 class="pa-h3">年年延續</h3><p>每年農曆過年前夕，平安宮前往南鯤鯓代天府焚香祈請，恭請五營兵將派駐宮中，護衛地方。</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">五位王爺</h2>
    <p class="pa-lead">五府千歲各有姓氏，依序尊稱大王到五王。相傳五位是隋末唐初的結義兄弟，隨唐高祖開國有功，後來奉玉旨代天巡狩。</p>
    <ol class="pf-five">{''.join(king(*k) for k in KINGS)}</ol>
    <p class="pw-note" style="margin-top:22px !important">名諱與事蹟依民間流傳整理，各地說法略有不同。聖誕日期依南鯤鯓代天府所列，平安宮的祭祀安排請以宮內公告為準。</p>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap pw-duo">
    <div class="pw-text">
      <h2 class="pa-h2">千歲，就是王爺</h2>
      <p>「千歲」是信眾對王爺的尊稱。民間相信，王爺奉玉皇上帝之命代天巡狩，巡行人間、察看善惡，也為地方驅除瘟疫、保護平安。</p>
      <p>早年醫藥不便，沿海居民又靠海維生，王爺成了人們生病、出海時最常祈求的神明。臺南沿海的王爺廟，也因此特別興盛。</p>
      <p>平安宮主祀的溫府千歲，同樣是代天巡狩的王爺。宮內的匾額，就寫著「代天巡狩」四個字。</p>
    </div>
    {w.pic('plaque', '平安宮代天巡狩匾額', '「代天巡狩　溫府千歲　溫府夫人」匾額', ratio='3/2')}
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">南鯤鯓代天府</h2>
    <p class="pa-lead">位於臺南北門，是臺灣歷史悠久的王爺廟，分靈廟宇遍布各地，有「臺灣王爺總廟」之稱。</p>
    <ol class="pw-line pf-line">
      <li><b>明朝末年</b><small>相傳</small><p>一艘王船漂到南鯤鯓沙汕，船上奉有五王神像與中軍府神像。漁民迎上岸，搭建草寮供奉。</p></li>
      <li><b>1662 年</b><small>明永曆十六年</small><p>信眾在南鯤鯓沙洲建廟。後來沙洲受海水侵蝕，廟地逐漸崩毀。</p></li>
      <li><b>1817 年</b><small>清嘉慶二十二年</small><p>決定遷往槺榔山，也就是現在的廟址。新廟在道光二年（1822 年）完工。</p></li>
      <li><b>2013 年</b><small>民國一〇二年</small><p>「南鯤鯓代天府五府千歲進香期」由文化部指定為國家重要民俗。廟宇本身也是國定古蹟。</p></li>
    </ol>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap">
    <h2 class="pa-h2">繼續認識平安宮神尊</h2>
    <div class="pw-go">
      <a class="pa-next__card" href="{w.QS}"><img src="{w.BASE}qs-portrait.jpg" alt="開基溫府千歲" loading="lazy" style="object-position:center 58%"><span class="pa-next__label"><small>平安宮開基主神</small>開基溫府千歲</span></a>
      <a class="pa-next__card" href="{w.ALL}"><img src="{g.BASE}tiangong.jpg" alt="平安宮天公壇" loading="lazy"><span class="pa-next__label"><small>天公壇與正殿</small>平安宮眾神信仰</span></a>
    </div>
    <a class="pa-back" href="/belief">回到信仰文化</a>
  </div>
</section>'''


if __name__ == '__main__':
    f = b.OUT / f'pinan-wufu{"-local" if LOCAL else ""}.html'
    html = b.page(CSS, body())
    f.write_text(html, encoding='utf-8', newline='\n')
    print(f.name, len(html), '字元')
