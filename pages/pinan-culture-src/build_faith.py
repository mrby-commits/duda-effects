"""產生「信仰文化 › 佛道信仰文化」單頁（pages/pinan-faith.html），沿用平安宮文化的樣式與燈箱。

內容來源：宮方書面資料「書面/1」九頁（佛祖殿）；道教段落取自既有的「平安宮眾神信仰」頁與現場匾額。
執行：python -X utf8 pages/pinan-culture-src/build_faith.py          正式（jsDelivr 圖片）
      python -X utf8 pages/pinan-culture-src/build_faith.py --local  本機預覽，輸出 pages/pinan-faith-local.html
"""
import sys

import build as b

LOCAL = '--local' in sys.argv
BASE = '/assets/pinan/faith/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-faith-1/assets/pinan/faith/'

CSS = '''
/* 橫幅：左文字、右「佛」「道」兩幅墨寶 */
.pa-fhero { background:linear-gradient(115deg, #24100c 0%, #4a1812 58%, #6e1d17 100%); color:#fff; padding:clamp(48px, 6vw, 96px) 0; overflow:hidden; }
.pa-fhero__grid { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.05fr); gap:clamp(32px, 5vw, 88px); align-items:center; }
.pa-fhero .pa-hero__title { font-size:clamp(38px, 4.6vw, 80px); }
.pa-ink { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(14px, 2vw, 32px); align-items:start; }
.pa-ink figure { border:clamp(6px, .8vw, 12px) solid #b98a35; outline:1px solid #6b4a17; box-shadow:0 26px 60px rgba(0,0,0,.5); background:#fff; }
.pa-ink figure:nth-child(2) { margin-top:clamp(20px, 3.6vw, 60px); }
.pa-ink img { width:100%; height:auto; aspect-ratio:4/5; object-fit:cover; }

/* 佛祖殿 */
.pa-duo { display:grid; grid-template-columns:minmax(0, 1.6fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pa-pic { position:relative; overflow:hidden; background:var(--paper-dk); }
.pa-pic img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; transition:transform 1s cubic-bezier(.2,.8,.2,1); }
.pa-pic:hover img { transform:scale(1.03); }
.pa-text p { font-size:clamp(16px, 1.2vw, 18px); }
.pa-text p + p { margin-top:.8em; }
.pa-facts { display:grid; grid-template-columns:auto minmax(0, 1fr); gap:6px 20px; margin:22px 0 0 !important; padding-top:18px; border-top:2px solid var(--gold); font-size:16px; }
.pa-facts dt { color:var(--red); font-weight:600; letter-spacing:.12em; }

/* 殿內供奉、供養 */
.pa-trio { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.9fr) minmax(0, 1fr); gap:clamp(20px, 2.6vw, 44px); margin-top:36px; }
.pa-trio .pa-pic { height:clamp(300px, 29vw, 520px); margin-bottom:20px; }
.pa-trio p { font-size:16.5px; color:#4a3b2e; }
.pa-guard { margin-top:clamp(28px, 3vw, 48px) !important; padding-top:22px; border-top:2px solid var(--gold); font-size:clamp(16px, 1.2vw, 18px); }

/* 藻井與彩繪 */
.pa-dome { display:grid; grid-template-columns:minmax(0, 1.45fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pa-dome .pa-pic, .pa-walls .pa-pic { border:10px solid #3b2213; outline:2px solid var(--gold); background:#1c0e0b; }
.pa-walls { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(24px, 3vw, 52px); margin-top:clamp(48px, 5vw, 84px); }
.pa-walls .pa-pic { aspect-ratio:3/2; margin-bottom:22px; }
.pa-walls p { color:var(--on-dark-2); font-size:16.5px; }

/* 藥師佛 */
.pa-yao { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.75fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.pa-yao__row { display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:clamp(8px, 1.2vw, 18px); }
.pa-yao__row .pa-pic { aspect-ratio:3/4; }
.pa-yao__row figcaption { text-align:center; margin-top:12px; font-weight:900; letter-spacing:.1em; font-size:clamp(15px, 1.4vw, 21px); }

/* 十二藥叉大將 */
.pa-gen { display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(12px, 1.4vw, 22px); margin-top:40px; }
.pa-gen .pa-pic { aspect-ratio:4/5; }
.pa-gen figcaption { display:flex; align-items:center; gap:10px; padding:12px 0 0; color:#fff; font-weight:600; letter-spacing:.06em; font-size:clamp(15px, 1.15vw, 18px); line-height:1.4; }
.pa-gen figcaption i { flex:none; width:34px; height:34px; border-radius:50%; background:var(--red); border:1.5px solid var(--gold); color:var(--gold-hi); display:grid; place-items:center; font-style:normal; font-size:17px; font-weight:900; letter-spacing:0; }
.pa-notes { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(24px, 4vw, 72px); margin-top:40px; padding-top:28px; border-top:1px solid rgba(201,162,74,.6); }
.pa-notes p { color:var(--on-dark); font-size:clamp(16px, 1.2vw, 18px); }

/* 供養：數字 */
.pa-offer { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(20px, 3vw, 52px); margin-top:36px; }
.pa-offer article { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1fr); gap:clamp(16px, 2vw, 34px); align-items:end; }
.pa-offer .pa-pic { aspect-ratio:3/4; }
.pa-num { font-size:clamp(40px, 5vw, 84px) !important; font-weight:900; color:var(--red); line-height:1.1; letter-spacing:.02em; }
.pa-num small { font-size:.36em; margin-left:.2em; letter-spacing:.1em; }
.pa-offer p { font-size:16.5px; }
.pa-lamps { margin-top:clamp(28px, 3.4vw, 56px); }
.pa-lamps .pa-pic { aspect-ratio:7/1; }
.pa-lamps__text { display:flex; flex-wrap:wrap; align-items:baseline; gap:6px 28px; margin-top:18px; }

/* 道教信仰 */
.pa-dao { display:grid; grid-template-columns:minmax(0, 1.9fr) minmax(0, 1fr); gap:16px; margin-top:36px; }
.pa-dao__side { display:grid; gap:16px; }
.pa-dao .pa-pic { min-height:260px; }
.pa-dao figcaption { position:absolute; left:0; right:0; bottom:0; padding:64px clamp(18px, 2vw, 34px) 20px; background:linear-gradient(transparent, rgba(18,8,6,.92) 60%); color:var(--on-dark); font-size:16px; line-height:1.8; pointer-events:none; }
.pa-dao figcaption b { display:block; color:#fff; font-size:clamp(20px, 1.8vw, 28px); letter-spacing:.1em; }

@media (max-width: 1100px) {
  .pa-gen { grid-template-columns:repeat(4, minmax(0, 1fr)); }
  .pa-offer article { grid-template-columns:minmax(0, 1fr); align-items:start; }
  .pa-yao { grid-template-columns:minmax(0, 1fr); }
}
@media (max-width: 900px) {
  .pa-fhero__grid, .pa-duo, .pa-dome, .pa-dao { grid-template-columns:minmax(0, 1fr); }
  .pa-trio { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pa-trio article:nth-child(2) { grid-column:span 2; order:-1; }
  .pa-trio .pa-pic { height:clamp(230px, 52vw, 460px); }
  .pa-dao .pa-pic { aspect-ratio:3/2; }
}
@media (max-width: 560px) {
  .pa-trio article:nth-child(2) { grid-column:auto; }
  .pa-trio article:nth-child(n) .pa-pic { height:auto; aspect-ratio:4/5; }
  .pa-trio article:nth-child(2) .pa-pic { aspect-ratio:1.7/1; }
  .pa-lamps .pa-pic { aspect-ratio:3/1; }
  .pa-offer { grid-template-columns:minmax(0, 1fr); }
  .pa-offer article { grid-template-columns:repeat(2, minmax(0, 1fr)); align-items:end; }
  .pa-trio, .pa-walls, .pa-notes { grid-template-columns:minmax(0, 1fr); }
  .pa-gen { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .pa-dao .pa-pic { aspect-ratio:4/5; }
  .pa-yao__row figcaption { letter-spacing:.02em; }
}
'''

# 名號與生肖皆刻在神像底座
GENERALS = [('毗羯羅', '鼠'), ('招杜羅', '牛'), ('真達羅', '虎'), ('摩虎羅', '兔'), ('波夷羅', '龍'), ('因達羅', '蛇'),
            ('珊底羅', '馬'), ('頞儞羅', '羊'), ('安底羅', '猴'), ('迷企羅', '雞'), ('伐折羅', '狗'), ('宮毗羅', '豬')]


def pic(name, alt, cap=None, pos='', ratio='', tag='div', extra='', site=None, url=None):
    src = url or b.site(site) if site or url else f'{BASE}{name}.jpg'
    st = f' style="object-position:{pos}"' if pos else ''
    ra = f' style="aspect-ratio:{ratio}"' if ratio else ''
    return f'<{tag} class="pa-pic pa-reveal"{ra}><img src="{src}" alt="{alt}" data-cap="{cap or alt}" loading="lazy"{st}>{extra}</{tag}>'


TH = '<span style="font-weight:400">儞</span>'  # 字型沒有這個字，避免被系統硬加粗


def body():
    gens = ''.join(f'<figure>{pic(f"yaocha-{i:02d}", f"{n}大將", f"{n}大將｜對應生肖：{z}")}<figcaption><i>{z}</i><span>{n.replace("儞", TH)}大將</span></figcaption></figure>\n'
                   for i, (n, z) in enumerate(GENERALS, 1))
    yao = ''.join(f'<figure>{pic(k, n)}<figcaption>{n}</figcaption></figure>' for k, n in [('yaoshang', '藥上菩薩'), ('yaoshi', '藥師佛'), ('yaowang', '藥王菩薩')])
    return f'''<header class="pa-fhero">
  <div class="pa-wrap pa-fhero__grid">
    <div>
      <div class="pa-crumb"><a href="/belief">信仰文化</a><span>佛道信仰文化</span></div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(38px, 4.6vw, 80px)" data-color="#fff" data-font-weight="900">佛道信仰文化</div>
      <p class="pa-hero__sub">慈悲喜捨・道法自然</p>
      <p class="pa-hero__lead">平安宮以溫府千歲為主祀，也融合佛教與道教信仰。宮內掛著兩幅墨寶：「佛」字題「慈悲喜捨」，「道」字題「道法自然」，兩種信仰在同一座宮廟裡相伴。</p>
    </div>
    <div class="pa-ink">
      <figure><img src="{BASE}char-fo.jpg" alt="平安宮墨寶「佛」，題慈悲喜捨" data-cap="墨寶「佛」｜慈悲喜捨"></figure>
      <figure><img src="{BASE}char-dao.jpg" alt="平安宮墨寶「道」，題道法自然" data-cap="墨寶「道」｜道法自然"></figure>
    </div>
  </div>
</header>

<section class="pa-sec">
  <div class="pa-wrap pa-duo">
    {pic('', '佛祖殿', site=3, ratio='3/2')}
    <div class="pa-text">
      <div class="pa-kicker">禮佛的殿堂</div>
      <h2 class="pa-h2">佛祖殿</h2>
      <p>佛祖殿位在平安宮右側，民國 101 年建成。走進殿內，映入眼簾的是清淨莊嚴的佛堂，千手千眼觀世音菩薩與諸佛聖像相互輝映。</p>
      <p>殿中供奉的佛菩薩聖像逾千尊，規模宏大，堪稱臺南北區的千佛殿。</p>
      <dl class="pa-facts"><dt>建成</dt><dd>民國 101 年（2012 年）</dd><dt>位置</dt><dd>平安宮右側</dd><dt>供奉</dt><dd>三寶佛、西方三聖、千手千眼觀世音菩薩、藥師佛、韋陀與伽藍尊者</dd></dl>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap">
    <h2 class="pa-h2">殿內供奉的佛菩薩</h2>
    <div class="pa-trio">
      <article>{pic('sanbao', '釋迦牟尼佛', '三寶佛之一｜釋迦牟尼佛', pos='72% center')}<h3 class="pa-h3">三寶佛</h3><p>釋迦牟尼佛、阿彌陀佛與藥師佛，供奉於佛桌之上。</p></article>
      <article>{pic('xifang', '西方三聖')}<h3 class="pa-h3">西方三聖</h3><p>中間為阿彌陀佛，左側為觀世音菩薩，右側為大勢至菩薩。</p></article>
      <article>{pic('qianshou', '千手千眼觀世音菩薩')}<h3 class="pa-h3">千手千眼觀世音菩薩</h3><p>以無限行動救度眾生，以廣大智慧洞察世間疾苦。</p></article>
    </div>
    <p class="pa-guard">佛菩薩身旁，另有護法神韋陀與伽藍尊者守護殿堂。</p>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <div class="pa-dome">
      {pic('', '佛祖殿藻井', ratio='1232/906', url='https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-faith-2/assets/pinan/faith/zaojing-straight.jpg')}
      <div class="pa-text">
        <div class="pa-kicker">佛殿之上，太極八卦</div>
        <h2 class="pa-h2">佛祖殿藻井</h2>
        <p>抬頭看，殿頂的藻井以太極八卦為核心，數百個斗栱層層向外放射疊組，宛如金色祥雲。</p>
        <p>四周環繞金龍、雙鳳等吉祥神獸，兩側是清雅的荷花壁畫。紅、藍、金三色擂金彩繪，展現閩南式建築的對稱之美。佛殿的頂上安著太極八卦，佛與道就在這裡相遇。</p>
      </div>
    </div>
    <div class="pa-walls">
      <article>{pic('', '滴水觀音彩繪', url=b.pic('buddha-mural'))}<h3 class="pa-h3">後牆：滴水觀音</h3><p>觀世音菩薩頭頂圓光，手持淨瓶與楊柳，立於祥雲之間；一旁白鶴展翅，侍者隨行。左右兩側牆面，另繪有阿彌陀佛、藥師佛與釋迦牟尼佛。</p></article>
      <article>{pic('waiqiang', '佛祖殿外牆彩繪')}<h3 class="pa-h3">外牆：顯聖與護法</h3><p>外牆上方彩繪描寫滴水觀音菩薩顯聖救度，以及神將護法的典故。</p></article>
    </div>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap pa-yao">
    <div class="pa-text">
      <div class="pa-kicker">守護身心健康</div>
      <h2 class="pa-h2">藥師佛</h2>
      <p>佛祖殿左側供奉藥師佛，兩旁為藥王菩薩與藥上菩薩，展現慈悲拔苦、守護眾生身心健康的願力。</p>
      <p>藥王與藥上是佛教中專修醫藥、救度病苦的兩位兄弟菩薩。藥王菩薩以法藥醫治眾生身心的痛苦；藥上菩薩以最上等的法藥，斷除眾生的煩惱與罪障。</p>
    </div>
    <div class="pa-yao__row">{yao}</div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <div class="pa-kicker">藥師佛的十二位護法</div>
    <h2 class="pa-h2">十二藥叉大將</h2>
    <p class="pa-lead">十二位神將依生肖順序排列。找一找，守護你生肖的是哪一位？</p>
    <div class="pa-gen">
{gens}    </div>
    <div class="pa-notes">
      <p>十二藥叉大將守護藥師佛與《藥師經》，每位大將各率領七千眷屬，共同守護修持藥師法門的眾生。</p>
      <p>唐宋以後廟宇雕塑發展，在唐密與東密文化中，匠師開始在大將的頭盔上雕刻所守護的生肖，例如毗羯羅大將頭戴鼠冠，「神將即生肖守護神」的形象逐漸確立。</p>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap">
    <h2 class="pa-h2">一尊佛、一盞燈，都是心意</h2>
    <div class="pa-offer">
      <article>{pic('dizang', '地藏王菩薩')}<div><p class="pa-num">600<small>多尊</small></p><h3 class="pa-h3">地藏王菩薩</h3><p>三吋高的地藏王菩薩，由眾弟子供奉。</p></div></article>
      <article>{pic('amituo', '阿彌陀佛')}<div><p class="pa-num">427<small>尊</small></p><h3 class="pa-h3">阿彌陀佛</h3><p>一格一尊，在燈光中排滿整面牆。</p></div></article>
    </div>
    <div class="pa-lamps">
      {pic('dengdeng', '財利燈', pos='center top')}
      <div class="pa-lamps__text"><p class="pa-num">36<small>盞</small></p><h3 class="pa-h3">財利燈</h3><p>懸掛於大殿上方，由信徒敬獻，公司行號每年點燈。殿內左側另刻有供養佛菩薩的名冊。</p></div>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <div class="pa-kicker">道法自然</div>
    <h2 class="pa-h2">同一座宮廟裡的道教信仰</h2>
    <p class="pa-lead">禮佛之外，平安宮也奉祀道教神明與王爺。</p>
    <div class="pa-dao">
      {pic('tiangong', '天公壇', '天公壇｜正中供奉玉皇上帝、三官大帝及五府千歲', tag='figure', extra='<figcaption><b>天公壇</b>正中供奉玉皇上帝、三官大帝及五府千歲；兩側為北斗星君、南斗星君、湄洲天上聖母與關聖帝君。</figcaption>')}
      <div class="pa-dao__side">
        {pic('', '正殿', '正殿｜主祀溫府千歲、溫府夫人', site=1, pos='20% center', tag='figure', extra='<figcaption><b>正殿</b>主祀溫府千歲、溫府夫人。</figcaption>')}
        {pic('taisui', '太歲燈', '太歲燈', tag='figure', extra='<figcaption><b>太歲燈</b>上方壁畫繪有三十六官將。</figcaption>')}
      </div>
    </div>
    <a class="pa-back" href="/belief">回到信仰文化</a>
  </div>
</section>'''


if __name__ == '__main__':
    f = b.OUT / ('pinan-faith-local.html' if LOCAL else 'pinan-faith.html')
    html = b.page(CSS, body())
    f.write_text(html, encoding='utf-8', newline='\n')
    print(f.name, len(html), '字元')
