"""產生「認識平安宮」頁，沿用平安宮文化、千歲與觀音殿頁的樣式。

內容來源：宮內「台南市平安宮沿革」碑文（HB6_4743）、「畫說台南平安宮一百年歷史迴廊」
木牌與展板（HB6_4768、4774、4781、4784、4788–4791）、原草稿的宮訓與忠孝節義。
入火年份依碑文與展板寫民國九十二年（原草稿誤作九十年）。
執行：python -X utf8 pages/pinan-culture-src/build_about.py [--local]
"""
import build as b
import build_wen as w

LOCAL = w.LOCAL
BASE = '/assets/pinan/about/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-about-1/assets/pinan/about/'

CSS = w.CSS + '''
.pa [id^="ab-"] { scroll-margin-top:64px; }
.ab-hero { background:linear-gradient(115deg, #24100c 0%, #4a1812 58%, #6e1d17 100%); color:#fff; padding:clamp(36px, 4.4vw, 72px) 0; overflow:hidden; }
.ab-hero__grid { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.3fr); gap:clamp(28px, 4vw, 76px); align-items:center; }
.ab-hero figure { border:clamp(5px, .6vw, 9px) solid #b98a35; outline:1px solid #6b4a17; box-shadow:0 26px 60px rgba(0,0,0,.5); overflow:hidden; }
.ab-hero figure img { width:100%; height:auto; aspect-ratio:4/3; object-fit:cover; }
.pa-jump { padding:22px 0; background:var(--paper-dk); }

.ab-story { display:grid; grid-template-columns:minmax(0, 1.55fr) minmax(0, 1fr); gap:clamp(32px, 5vw, 96px); align-items:center; }
.ab-story figure { max-width:370px; margin:0 auto; border:clamp(5px, .5vw, 8px) solid #b98a35; box-shadow:0 20px 44px rgba(42,29,20,.28); }
.ab-story figure img { width:100%; height:auto; }
.ab-story figcaption { padding:10px 14px; background:#1c0e0b; color:var(--gold-hi); font-size:15px; text-align:center; letter-spacing:.08em; }

.ab-draw { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(36px, 4vw, 72px) clamp(24px, 3vw, 56px); margin-top:clamp(28px, 3vw, 48px); }
.ab-draw .pw-pic { aspect-ratio:1.8/1; border:clamp(5px, .5vw, 8px) solid #3b2213; outline:1px solid var(--gold); margin-bottom:20px; background:#f7f3ea; padding:clamp(8px, .9vw, 16px); box-sizing:border-box; }
.ab-draw .pw-pic img { object-fit:contain; }
.ab-year { display:block; font-size:clamp(17px, 1.4vw, 21px) !important; font-weight:700; letter-spacing:.12em; color:var(--gold-hi); }
.ab-draw .pa-h3 { font-size:clamp(23px, 2.1vw, 34px) !important; }
.ab-draw p { font-size:clamp(16px, 1.2vw, 18px); }

.ab-build { display:grid; grid-template-columns:minmax(0, 1.2fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 76px); align-items:center; }
.ab-build .pw-pic { aspect-ratio:3/2; }
.ab-steps { list-style:none; margin:26px 0 0; padding:0; }
.ab-steps li { display:grid; grid-template-columns:clamp(116px, 10vw, 168px) minmax(0, 1fr); gap:18px; padding:16px 0; border-top:1px solid rgba(156,43,34,.28); font-size:clamp(16px, 1.2vw, 18px); }
.ab-steps b { color:var(--red); font-size:clamp(17px, 1.35vw, 21px); font-weight:900; line-height:1.6; }

.ab-motto { text-align:center; }
.pa .ab-motto .pa-h2 { text-align:center !important; justify-content:center; }
.pa-sec--alt .pa-lead { color:var(--ink); }
.ab-motto blockquote { margin:clamp(20px, 2.4vw, 36px) 0 0; padding:0; border:0; font-size:clamp(23px, 3.3vw, 54px); font-weight:900; line-height:1.75; letter-spacing:.08em; color:var(--gold-hi); }
.ab-motto blockquote span { display:block; }
.ab-four { list-style:none; margin:clamp(32px, 4vw, 60px) 0 0; padding:0; display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); border-top:1px solid var(--gold); border-bottom:1px solid var(--gold); }
.ab-four li { padding:clamp(20px, 2.2vw, 36px) 10px; border-left:1px solid rgba(201,162,74,.4); }
.ab-four li:first-child { border-left:0; }
.ab-four b { display:block; font-size:clamp(20px, 1.8vw, 28px); font-weight:900; letter-spacing:.1em; color:#fff; line-height:1.5; }
.ab-four span { font-size:clamp(16px, 1.2vw, 18px); color:var(--on-dark-2); }

.ab-virtue { list-style:none; margin:clamp(28px, 3vw, 48px) 0 0; padding:0; display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:clamp(12px, 1.6vw, 28px); }
.ab-virtue li { padding:clamp(20px, 2.2vw, 38px) 12px clamp(22px, 2.2vw, 36px); text-align:center; background:#fffaf0; border:1.5px solid var(--gold); }
.ab-virtue b { display:block; font-size:clamp(56px, 6.4vw, 112px); font-weight:900; line-height:1.25; color:var(--red); }
.ab-virtue span { font-size:clamp(17px, 1.4vw, 22px); font-weight:700; letter-spacing:.1em; color:var(--ink); }

.ab-visit { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.2fr); gap:clamp(28px, 4vw, 76px); align-items:center; }
.ab-visit .pw-pic { aspect-ratio:3/2; }
.ab-visit dl { margin:20px 0 28px; }
.ab-visit dl div { display:grid; grid-template-columns:96px minmax(0, 1fr); gap:14px; padding:14px 0; border-top:1px solid rgba(156,43,34,.28); }
.ab-visit dt { color:var(--red); font-weight:700; letter-spacing:.1em; }
.ab-visit dd { font-size:clamp(17px, 1.3vw, 20px); font-weight:700; }
.ab-visit dd a { color:var(--red-dk); border-bottom:1px solid var(--gold); }
.ab-go { grid-template-columns:repeat(4, minmax(0, 1fr)); }
.ab-go .pa-next__card { aspect-ratio:1.35/1; }

@media (max-width: 1000px) {
  .ab-hero__grid, .ab-build, .ab-visit { grid-template-columns:minmax(0, 1fr); }
  .ab-go { grid-template-columns:repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 700px) {
  .ab-story, .ab-draw { grid-template-columns:minmax(0, 1fr); }
  .ab-four, .ab-virtue { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .ab-four li:nth-child(odd) { border-left:0; }
  .ab-four li:nth-child(n+3) { border-top:1px solid rgba(201,162,74,.4); }
  .ab-go { gap:10px; }
  .ab-go .pa-next__label { font-size:16px; letter-spacing:0; }
  .ab-motto blockquote { font-size:clamp(18px, 5.6vw, 34px); letter-spacing:.02em; }
}
'''

JUMP = (('story', '平安宮沿革'), ('draw', '畫說百年'), ('build', '文元里建廟'), ('motto', '宮訓'), ('virtue', '忠孝節義'), ('visit', '參拜資訊'))
ADDR = '台南市北區文元里文賢三街320巷66號'


def pic(name, alt, cap=None, **k):
    return w.pic(name, alt, cap, url=BASE + name + '.jpg', **k)


def draw(name, year, title, text):
    return f'<article>{pic(name, "林晉大師水墨畫：" + title, year + "｜" + title)}<p class="ab-year">{year}</p><h3 class="pa-h3">{title}</h3><p>{text}</p></article>'


def card(url, img, small, title, pos='center'):
    return f'<a class="pa-next__card" href="{url}"><img src="{img}" alt="{title}" loading="lazy" style="object-position:{pos}"><span class="pa-next__label"><small>{small}</small>{title}</span></a>'


def body():
    chips = ''.join(f'<a class="pa-chip" href="#ab-{k}">{t}</a>' for k, t in JUMP)
    return f'''<header class="ab-hero">
  <div class="pa-wrap ab-hero__grid">
    <div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(42px, 5.2vw, 92px)" data-color="#fff" data-font-weight="900" style="font-size:clamp(42px, 5.2vw, 92px)">認識平安宮</div>
      <p class="pa-hero__sub">百年信仰・護佑地方・傳承文化</p>
      <p class="pa-hero__lead">平安宮主祀開基溫府千歲與溫府夫人。從日治時期民宅裡的「平安堂」，歷經戰火與數次遷移，到今日文元里的殿堂，香火始終不斷。</p>
    </div>
    <figure><img src="{BASE}hero.jpg" alt="空中俯瞰臺南平安宮金色屋頂" data-cap="臺南平安宮"></figure>
  </div>
</header>

<nav class="pa-jump" aria-label="本頁段落"><div class="pa-wrap pa-chips">{chips}</div></nav>

{w.facts((('降駕濟世', '民國十三年'), ('設立平安堂', '民國二十五年'), ('敕封平安宮', '民國三十五年'), ('現址入火安座', '民國九十二年')))}

<section class="pa-sec" id="ab-story">
  <div class="pa-wrap ab-story">
    <div class="pw-text">
      <h2 class="pa-h2">平安宮沿革</h2>
      <p>平安宮的信仰，源於民國十三年溫府王爺降駕濟世。溫府千歲由北門鄉蚵寮蔡家迎請至臺南市行醫濟世，因緣際會指示王加再擔任乩子，並至南鯤鯓代天府迎請五府千歲、五府十三兄弟與溫府千歲夫人的香火。</p>
      <p>當時正值日治時期，官方全面搜查民間信仰。相傳溫府千歲神通廣大，通過八個派出所的關卡，順利迎至本町二丁目六十二番地（今民權路）的民宅中供奉，定名為「平安堂」，繼續救世，信眾日增。</p>
      <p>戰後，平安堂奉玉旨升格為「平安宮」，神蹟不勝枚舉，香火更加鼎盛，信徒遍佈全省。其後增祀關聖帝君、福德正神與金龍太子，並由廖美英接續擔任乩子。信眾感念神恩，合力出錢出力，終於在文元里建成今日的廟宇。</p>
    </div>
    <figure class="pa-reveal"><img src="{BASE}stele.jpg" alt="宮內台南市平安宮沿革碑文" data-cap="宮內〈台南市平安宮沿革〉碑文" loading="lazy"><figcaption>宮內沿革碑文，點圖可放大</figcaption></figure>
  </div>
</section>

<section class="pa-sec pa-sec--dark" id="ab-draw">
  <div class="pa-wrap">
    <h2 class="pa-h2">畫說平安宮百年</h2>
    <p class="pa-lead">正殿旁的「百年歷史迴廊」，展出林晉大師捐贈的水墨畫，畫出平安宮早年走過的地方。</p>
    <div class="ab-draw">
      {draw('p1936', '民國二十五年（1936）', '民宅中的平安堂', '神示至南鯤鯓迎請五府千歲與五府十三兄弟，溫王排行第十三。香火先供奉於乩子王加再家中，正式設壇為平安堂濟世。')}
      {draw('p1944', '民國三十三年（1944）', '戰火中的本町', '空襲期間，神示信眾躲進竹林防空洞，協助眾人逃過劫難。相傳炸彈落在本町平安堂卻未爆裂，信眾都認為是溫府千歲大展神威。')}
      {draw('p1945', '民國三十四年（1945）', '疏散至勝利路', '繁盛的本町地區成為盟軍轟炸目標，平安堂被迫疏散，遷移至勝利路的民宅，位置在今日成功大學南校舍。')}
      {draw('p1946', '民國三十五年（1946）', '升格為平安宮', '溫府千歲與夫人指示雕刻金身，於忠義路天壇開光，並接領玉旨，正式升格為平安宮。')}
    </div>
  </div>
</section>

<section class="pa-sec" id="ab-build">
  <div class="pa-wrap ab-build">
    {pic('aerial', '空中俯瞰平安宮各殿屋頂', '空中俯瞰平安宮')}
    <div>
      <h2 class="pa-h2">文元里建廟</h2>
      <p>信徒與日俱增，眾人倡議為溫府千歲與夫人建廟，擇定文元里現址，一步步築起今日的殿宇。</p>
      <ol class="ab-steps">
        <li><b>民國74年</b><span>由勝利路遷移至新興路。</span></li>
        <li><b>民國87年</b><span>四月二十二日，文元里現址動土興工。</span></li>
        <li><b>民國92年</b><span>年初完工，三月十九日（農曆二月十七）舉行入火安座大典。</span></li>
        <li><b>民國103年</b><span>五月，奉旨舉行甲午年三朝清醮大典。</span></li>
        <li><b>民國113年</b><span>溫府千歲與夫人百週年聖誕；十二月二十二日，觀音殿入火安座。</span></li>
        <li><b>民國114年</b><span>觀音殿圓滿落成，百年歷史迴廊完成。</span></li>
      </ol>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark" id="ab-motto">
  <div class="pa-wrap ab-motto">
    <h2 class="pa-h2">平安宮宮訓</h2>
    <blockquote><span>向外學習，向內求道；</span><span>觀其行，觀其心，入於大道。</span><span>宣揚忠孝節義。</span></blockquote>
    <ul class="ab-four">
      <li><b>向外學習</b><span>取法世間典範</span></li>
      <li><b>向內求道</b><span>涵養本心</span></li>
      <li><b>觀其言行</b><span>明辨是非</span></li>
      <li><b>觀其心念</b><span>恪守初衷</span></li>
    </ul>
  </div>
</section>

<section class="pa-sec pa-sec--alt" id="ab-virtue">
  <div class="pa-wrap">
    <h2 class="pa-h2">日常實踐忠孝節義</h2>
    <p class="pa-lead">美德體現於行住坐臥之間，方能內外兼修、理事圓融，真正入於大道。</p>
    <ul class="ab-virtue">
      <li><b>忠</b><span>對國盡忠</span></li>
      <li><b>孝</b><span>對親盡孝</span></li>
      <li><b>節</b><span>處事有節</span></li>
      <li><b>義</b><span>待人講義</span></li>
    </ul>
  </div>
</section>

<section class="pa-sec" id="ab-visit">
  <div class="pa-wrap ab-visit">
    <div>
      <h2 class="pa-h2">歡迎來平安宮參拜</h2>
      <dl>
        <div><dt>開放時間</dt><dd>06:00–19:30</dd></div>
        <div><dt>地址</dt><dd>{ADDR}</dd></div>
        <div><dt>電話</dt><dd><a href="tel:+88663583052">(06) 358-3052</a></dd></div>
      </dl>
      <a class="pa-back" style="margin-top:0" href="https://www.google.com/maps?q=台南平安宮+{ADDR}" target="_blank" rel="noopener">開啟地圖導航</a>
    </div>
    {pic('corridor', '平安宮百年歷史迴廊', '百年歷史迴廊')}
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">繼續認識平安宮</h2>
    <div class="pw-go ab-go">
      {card(w.QS, 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-wen-1/assets/pinan/wen/qs-portrait.jpg', '開基主神', '開基溫府千歲', 'center 22%')}
      {card(w.FR, 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-wen-1/assets/pinan/wen/fr-portrait.jpg', '開基主神', '開基溫府夫人', 'center 22%')}
      {card(w.ALL, b.site(1), '天公壇與正殿', '平安宮眾神信仰')}
      {card('/art', b.pic('front-view'), '殿宇與工藝', '平安宮文化')}
    </div>
  </div>
</section>'''


if __name__ == '__main__':
    f = b.OUT / f'pinan-about{"-local" if LOCAL else ""}.html'
    html = b.page(CSS, body())
    f.write_text(html, encoding='utf-8', newline='\n')
    print(f.name, len(html), '字元')
