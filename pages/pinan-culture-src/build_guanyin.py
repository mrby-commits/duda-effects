"""產生「觀音殿」主題頁，沿用平安宮文化與千歲、夫人頁的樣式。

內容來源：宮方書面資料「書面/3」十三頁；對聯、門額與羅漢名號取自現場照片。
書面寫「九華山城寺」為漏字，依十六年求法頁寫作「化城寺」。
執行：python -X utf8 pages/pinan-culture-src/build_guanyin.py [--local]
"""
import build as b
import build_wen as w

LOCAL = w.LOCAL
BASE = '/assets/pinan/guanyin/' if LOCAL else 'https://cdn.jsdelivr.net/gh/mrby-commits/duda-effects@pinan-guanyin-1/assets/pinan/guanyin/'

CSS = w.CSS + '''
.gy-hero { background:linear-gradient(115deg, #24100c 0%, #4a1812 58%, #6e1d17 100%); color:#fff; padding:clamp(36px, 4.4vw, 72px) 0; overflow:hidden; }
.gy-hero__grid { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.25fr); gap:clamp(28px, 4vw, 76px); align-items:center; }
.gy-gate { display:grid; grid-template-columns:auto minmax(0, 1fr) auto; gap:clamp(8px, 1vw, 16px); align-items:stretch; }
.gy-gate figure { border:clamp(4px, .5vw, 8px) solid #b98a35; box-shadow:0 26px 60px rgba(0,0,0,.5); overflow:hidden; }
.gy-gate img { width:100%; height:100%; object-fit:cover; aspect-ratio:4/3; }
.pa .gy-couplet { writing-mode:vertical-rl; display:flex; align-items:center; justify-content:center; padding:14px clamp(6px, .7vw, 12px); border:1px solid var(--gold); background:#1c0e0b; color:var(--gold-hi); font-size:clamp(17px, 1.75vw, 30px); font-weight:900; letter-spacing:.14em; line-height:1.3; white-space:nowrap; }
.gy-couplet b { color:#fff; font-weight:900; }

.pa-jump { padding:22px 0; background:var(--paper-dk); }
.gy-line { grid-template-columns:repeat(3, minmax(0, 1fr)); }

.gy-halls { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.25fr) minmax(0, 1fr); gap:clamp(20px, 2.6vw, 48px); align-items:start; margin-top:clamp(28px, 3vw, 48px); }
.gy-halls .pw-pic { margin-bottom:20px; border:clamp(4px, .4vw, 7px) solid #b98a35; }
.gy-halls article:nth-child(odd) { margin-top:clamp(0px, 5vw, 96px); }
.gy-place { display:block; font-size:16px !important; font-weight:700; letter-spacing:.2em; color:var(--red); }
.gy-halls p + p { margin-top:.7em; }
.gy-wide { margin-top:28px; }

.gy-luohan { list-style:none; margin:clamp(28px, 3vw, 48px) 0 0; padding:0; display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(12px, 1.4vw, 26px); }
.gy-luohan img { width:100%; height:auto; aspect-ratio:3/4; object-fit:cover; border:1px solid var(--gold); }
.gy-luohan figcaption { padding-top:8px; text-align:center; font-size:clamp(16px, 1.2vw, 20px); font-weight:700; letter-spacing:.06em; color:var(--gold-hi); }

.gy-craft { display:grid; grid-template-columns:repeat(6, minmax(0, 1fr)); gap:clamp(24px, 2.6vw, 48px) clamp(16px, 2vw, 36px); margin-top:clamp(28px, 3vw, 48px); }
.gy-craft article { grid-column:span 2; }
.gy-craft .pw-pic { aspect-ratio:3/2; margin-bottom:16px; }
.gy-craft article:nth-child(-n+2) { grid-column:span 3; }

.gy-kings { display:grid; grid-template-columns:minmax(0, 1.15fr) minmax(0, 1fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.gy-kings__row { display:grid; grid-template-columns:repeat(4, minmax(0, 1fr)); gap:clamp(6px, .9vw, 16px); }
.gy-kings__row img { width:100%; height:auto; aspect-ratio:22/70; object-fit:cover; }
.gy-doors { display:grid; grid-template-columns:repeat(2, minmax(0, 1fr)); gap:clamp(12px, 1.4vw, 24px); margin-top:28px; }
.gy-doors .pw-pic { aspect-ratio:4/5; }
.gy-doors figcaption { padding-top:12px; font-size:16px; color:var(--on-dark); line-height:1.7; }
.gy-doors figcaption b { display:block; font-size:clamp(20px, 1.7vw, 26px); font-weight:900; letter-spacing:.14em; color:var(--gold-hi); }

.gy-mural { position:relative; }
.gy-mural img { width:100%; height:auto; aspect-ratio:1500/1000; object-fit:cover; }
.gy-mural__text { display:grid; grid-template-columns:minmax(0, 1fr) minmax(0, 1.6fr); gap:clamp(20px, 4vw, 72px); margin-top:clamp(24px, 3vw, 44px); }
.gy-mural__text p { font-size:clamp(16px, 1.2vw, 18px); }
.gy-mural__text p + p { margin-top:.8em; }

.gy-pray { display:grid; grid-template-columns:minmax(0, 1.05fr) minmax(0, 1.2fr); gap:clamp(28px, 4vw, 72px); align-items:center; }
.gy-pray__pics { display:grid; grid-template-columns:minmax(0, 1.5fr) minmax(0, 1fr); gap:clamp(8px, 1vw, 18px); align-items:end; }
.gy-pray__pics .pw-pic { aspect-ratio:2/3; }
.gy-more { grid-template-columns:repeat(3, minmax(0, 1fr)); }
.gy-more .pa-next__card { aspect-ratio:1.7/1; }

@media (max-width: 1000px) {
  .gy-hero__grid, .gy-kings, .gy-pray { grid-template-columns:minmax(0, 1fr); }
  .gy-line { grid-template-columns:minmax(0, 1fr); }
  .gy-couplet { font-size:clamp(14px, 3.3vw, 28px) !important; }
  .gy-halls { grid-template-columns:minmax(0, 1fr); gap:44px; }
  .gy-halls article:nth-child(odd) { margin-top:0; }
  .gy-halls article:nth-child(2) { order:-1; }
  .gy-craft { grid-template-columns:repeat(2, minmax(0, 1fr)); }
  .gy-craft article, .gy-craft article:nth-child(-n+2) { grid-column:span 1; }
}
@media (max-width: 700px) {
  .gy-luohan { grid-template-columns:repeat(3, minmax(0, 1fr)); gap:18px 10px; }
  .gy-luohan figcaption { letter-spacing:0; }
  .gy-craft, .gy-mural__text, .gy-more { grid-template-columns:minmax(0, 1fr); }
  .gy-gate { gap:6px; }
  .pa .gy-couplet { padding:6px 4px; letter-spacing:.06em; }
}
'''

LUOHAN = ('目蓮尊者', '布袋尊者', '優婆尊者', '進香尊者', '志公尊者', '進花尊者', '哆囉尊者', '金獅尊者', '降龍尊者',
          '開心尊者', '飛鉢尊者', '長眉尊者', '看經尊者', '梁武帝君', '進菓尊者', '不求尊者', '力風尊者', '伏虎尊者')

JUMP = (('origin', '啟建緣起'), ('halls', '三殿供奉'), ('putuo', '普陀山法緣'), ('luohan', '十八羅漢'), ('craft', '建築工藝'), ('paint', '彩繪門神'), ('mural', '講經圖'), ('pray', '祈願亭'))


def pic(name, alt, cap=None, **k):
    return w.pic(name, alt, cap, url=BASE + name + '.jpg', **k)


def craft(name, title, text, **k):
    return f'<article>{pic(name, "觀音殿" + title, "觀音殿" + title, **k)}<h3 class="pa-h3">{title}</h3><p>{text}</p></article>'


def body():
    chips = ''.join(f'<a class="pa-chip" href="#gy-{k}">{t}</a>' for k, t in JUMP)
    luohan = ''.join(f'<li><figure><img src="{BASE}luohan-{i:02d}.jpg" alt="{n}" data-cap="十八羅漢｜{n}" loading="lazy"><figcaption>{n}</figcaption></figure></li>' for i, n in enumerate(LUOHAN, 1))
    kings = ''.join(f'<img src="{BASE}king-{i}.jpg" alt="觀音殿四大天王門神彩繪之{n}" data-cap="四大天王門神彩繪" loading="lazy">' for i, n in enumerate('一二三四', 1))
    return f'''<header class="gy-hero">
  <div class="pa-wrap gy-hero__grid">
    <div>
      <div class="pa-crumb"><a href="/信仰文化">信仰文化</a><span>觀音殿</span></div>
      <div class="pa-hero__title" data-rb="SplitText" data-tag="h1" data-delay="120" data-duration="900" data-distance="50" data-font-size="clamp(48px, 6.4vw, 108px)" data-color="#fff" data-font-weight="900" style="font-size:clamp(48px, 6.4vw, 108px)">觀音殿</div>
      <p class="pa-hero__sub">尋聲救苦・有感皆通</p>
      <p class="pa-hero__lead">觀音殿位在平安宮正殿後方，中央供奉觀音佛祖，左殿供奉地藏王菩薩，右殿供奉準提觀音、普賢菩薩與文殊菩薩，是信眾禮佛祈福的殿堂。</p>
    </div>
    <div class="gy-gate">
      <p class="gy-couplet"><span><b>音</b>宣圓妙現身說法有感皆通</span></p>
      <figure><img src="{BASE}front.jpg" alt="平安宮觀音殿正門" data-cap="觀音殿正門"></figure>
      <p class="gy-couplet"><span><b>觀</b>徹宏微尋聲救苦無求不應</span></p>
    </div>
  </div>
</header>

<nav class="pa-jump" aria-label="本頁內容"><div class="pa-wrap pa-chips">{chips}</div></nav>

<section class="pa-sec" id="gy-origin">
  <div class="pa-wrap pw-duo pw-duo--wide">
    {pic('roof', '觀音殿外觀', '觀音殿｜重簷歇山頂與金黃色琉璃瓦', ratio='4/3')}
    <div class="pw-text">
      <h2 class="pa-h2">啟建緣起</h2>
      <p>平安宮是百年老廟，主祀溫府千歲與溫府夫人。為了讓信眾有更圓滿的禮佛與祈福空間，奉溫府千歲指示，由管理委員會與地方善信共同發心，在正殿後方籌建獨立的觀音殿。</p>
      <p>平安宮走過近二十年的大陸求法歷程。這座殿堂，也承接了一路求法的願心：弘法利生，安頓信眾的身心。</p>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">從籌建到慶成</h2>
    <ol class="pw-line gy-line">
      <li><b>發心籌建</b><small>奉溫府千歲指示</small><p>管理委員會與地方善信籌資興建，於正殿後方闢建觀音殿。</p></li>
      <li><b>入火安座</b><small>民國 113 年 12 月 22 日</small><p>舉行竣工入火安座儀式，迎請觀音佛祖及諸佛菩薩入殿供奉。</p></li>
      <li><b>慶成謝土</b><small>民國 115 年農曆四月十七日至二十三日</small><p>歲次丙午，舉辦「觀音殿慶成謝土五朝祈安清醮大典」，邀請全臺友宮共襄盛舉。</p></li>
    </ol>
  </div>
</section>

<section class="pa-sec" id="gy-halls">
  <div class="pa-wrap">
    <h2 class="pa-h2">三殿供奉</h2>
    <p class="pa-lead">走進內殿，主龕以安金木雕層層鋪展，神桌前是金雕桌圍。地板中央鑲嵌圓形紅蓮花圖騰，引導信眾步步生蓮、清淨禮佛。</p>
    <div class="gy-wide">{pic('inside', '觀音殿內殿', '觀音殿內殿｜安金木雕主龕與紅蓮花地板', ratio='2/1', pos='center 60%')}</div>
    <div class="gy-halls">
      <article>{pic('left', '觀音殿左殿地藏王菩薩', '左殿｜地藏王菩薩', ratio='4/3', pos='62% center')}<p class="gy-place">左殿</p><h3 class="pa-h3">地藏王菩薩</h3><p>中央是鎮殿地藏王菩薩，與天界、人界金地藏王菩薩，共同呈現天、地、人三界的殊勝因緣。</p></article>
      <article>{pic('main', '觀音殿中央觀音佛祖', '中央｜觀音佛祖', ratio='4/3')}<p class="gy-place">中央</p><h3 class="pa-h3">觀音佛祖</h3><p>觀音佛祖端坐蓮臺，背後是滿牆蓮花彩繪。殿中同時供奉南、北普陀山觀世音菩薩。</p></article>
      <article>{pic('right', '觀音殿右殿普賢菩薩、準提觀音、文殊菩薩', '右殿｜由左至右：普賢菩薩、準提觀音、文殊菩薩', ratio='4/3')}<p class="gy-place">右殿</p><h3 class="pa-h3">準提・普賢・文殊</h3><p>三尊皆以原木雕刻。平安宮是臺南少數供奉這三尊佛教菩薩的王爺廟之一。</p></article>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap pw-duo">
    {pic('zhendian', '鎮殿地藏王菩薩', '左殿中央｜鎮殿地藏王菩薩（後）', ratio='4/5', pos='center 30%')}
    <div>
      <div class="pa-kicker">左殿</div>
      <h2 class="pa-h2">九華山迎回的地藏王</h2>
      <ol class="pw-tale">
        <li><h3 class="pa-h3">鎮殿地藏王菩薩</h3><p>黑面法相，剛正威嚴。頭戴象徵圓滿智慧的五佛冠，右手執金色錫杖，左手捧摩尼寶珠，協助溫府千歲普渡眾生。</p></li>
        <li><h3 class="pa-h3">五尊聖像，各有因緣</h3><p>溫府千歲曾數度前往九華山化城寺，虔心請法取經，先後迎請五尊地藏王菩薩回到平安宮，安奉於殿內左右兩側。</p></li>
        <li><h3 class="pa-h3">天界金地藏王菩薩</h3><p>聖像以青銅鑄造。依溫府千歲降駕神諭，這一尊是九華山地藏王菩薩修行千年的大弟子，特來平安宮鎮殿結緣。</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="pa-sec">
  <div class="pa-wrap pw-duo">
    <div>
      <div class="pa-kicker">右殿</div>
      <h2 class="pa-h2">大智・大行・願力</h2>
      <ol class="pw-tale">
        <li><h3 class="pa-h3">準提觀音</h3><p>居中而坐，展開十八臂，象徵廣大願力。</p></li>
        <li><h3 class="pa-h3">普賢菩薩</h3><p>乘六牙白象，象徵大行。</p></li>
        <li><h3 class="pa-h3">文殊菩薩</h3><p>手持寶劍、騎青獅，象徵大智。</p></li>
      </ol>
      <p style="margin-top:14px">溫府千歲與溫府夫人率領委員，多次參拜大陸四大佛山，向當地高僧求法取經。返臺後因緣具足，奉旨雕刻三尊聖像供奉。</p>
    </div>
    {pic('right', '普賢菩薩、準提觀音、文殊菩薩原木雕像', '由左至右：普賢菩薩、準提觀音、文殊菩薩', ratio='5/3')}
  </div>
</section>

<section class="pa-sec pa-sec--dark" id="gy-putuo">
  <div class="pa-wrap pw-duo">
    {pic('ruyi', '如意觀世音菩薩', '如意觀世音菩薩', ratio='4/5')}
    <div class="pw-text">
      <h2 class="pa-h2">普陀山法雨寺的法緣</h2>
      <p>民國 101 年起，平安宮與普陀山法雨寺結下法緣。</p>
      <p>民國 103 年，奉溫府千歲指示，由金龍太子與南普陀、北普陀開光的觀世音菩薩，率領平安宮委員一行前往法雨寺大悲殿，恭請長老清淨老和尚主持<b>如意觀世音菩薩</b>開光儀式，並舉行皈依三寶儀式。</p>
      <p>一行人也在大悲殿、九龍殿與天王殿過爐祈願，祈求平安宮三朝建醮圓滿順利。</p>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt">
  <div class="pa-wrap pw-duo pw-duo--wide">
    {pic('sansheng', '平安宮供奉的娑婆三聖', '娑婆三聖｜釋迦牟尼佛、觀世音菩薩、地藏王菩薩', ratio='3/2')}
    <div class="pw-text">
      <h2 class="pa-h2">娑婆三聖</h2>
      <p>釋迦牟尼佛、觀世音菩薩與地藏王菩薩，與娑婆世界眾生的因緣最為深厚，合稱娑婆三聖。</p>
      <p>釋迦牟尼佛在世間成佛說法。佛陀涅槃後、彌勒佛降生前的「無佛時期」，由觀世音菩薩與地藏王菩薩承繼慈悲願力，引導眾生、救苦救難。</p>
      <p>平安宮供奉的三尊聖像皆由白玉雕成，法相莊嚴，雕工細緻。</p>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark" id="gy-luohan">
  <div class="pa-wrap">
    <h2 class="pa-h2">十八羅漢</h2>
    <p class="pa-lead">內殿兩側的玻璃櫃中，配祀護法十八羅漢，神態各異。每一尊的名號，都刻在底座上。</p>
    <ol class="gy-luohan">{luohan}</ol>
  </div>
</section>

<section class="pa-sec" id="gy-craft">
  <div class="pa-wrap">
    <h2 class="pa-h2">建築與工藝</h2>
    <p class="pa-lead">觀音殿融合傳統建築工藝與現代設計。金黃色琉璃瓦搭配重簷歇山式屋頂與燕尾脊，在周圍的現代建築中格外醒目。</p>
    <div class="gy-craft">
      {craft('ceiling', '橢圓形長藻井', '前廊頂棚是少見的橢圓形藻井，以金色孔雀與百鳥朝鳳為核心，層層內縮，如一座金色宮殿。')}
      {craft('hang', '垂花吊筒', '簷下橫樑雕著垂花吊筒，配上飛天、樂伎與神仙木雕，再加花鳥彩繪，把承重的結構化為立體藝術。', pos='center 30%')}
      {craft('ridge', '雙龍火珠', '正脊以剪黏工藝點綴雙龍與火珠，在天際線上展開。')}
      {craft('beasts', '仙人走獸', '垂脊上依序排列小巧的仙人走獸，屋頂側邊的山牆則飾有太極與祥雲懸魚。')}
      {craft('column', '青斗石蟠龍柱', '大門兩側的龍柱採鏤空雕法，龍身盤旋，搭配鳳凰牡丹，寓意「龍鳳呈祥」。', pos='center 32%')}
      {craft('rail', '御路石欄杆', '階梯兩側刻有啣珠祥龍與紅火珠，搭配萬字紋，寓意避邪與福壽綿長。', pos='center 42%')}
      {craft('dome', '內殿藻井', '抬頭看，圓形藻井層層向上收攏，中央懸掛宮燈，四周繪有飄帶與祥雲。')}
      {craft('front', '石雕門面', '正門以青斗石壁雕鋪陳，上方懸掛燈籠與「觀音殿」匾額。', pos='center 30%')}
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark" id="gy-paint">
  <div class="pa-wrap gy-kings">
    <div class="gy-kings__row pa-reveal">{kings}</div>
    <div class="pw-text">
      <h2 class="pa-h2">四大天王門神</h2>
      <p>正門彩繪四大天王，各持法器，象徵「風調雨順」。樑棟上方有金色天王托木與飛騰的金龍彩繪，並高懸金色宮燈，照亮殿堂。</p>
      <p>殿內兩側的側門彼此相對，門額題著「放下」與「捨得」，提醒信眾破除執著，步入清淨。</p>
      <div class="gy-doors">
        <figure>{pic('door-fang', '題有放下的側門', '側門｜放下', pos='center 22%')}<figcaption><b>放下</b>四大輕安・六時吉祥</figcaption></figure>
        <figure>{pic('door-she', '題有捨得的側門', '側門｜捨得', pos='center 22%')}<figcaption><b>捨得</b>大千世界・不二法門</figcaption></figure>
      </div>
    </div>
  </div>
</section>

<section class="pa-sec" id="gy-mural">
  <div class="pa-wrap gy-mural">
    <img class="pa-reveal" src="{BASE}mural.jpg" alt="觀世音菩薩於紫竹林講經圖石雕" data-cap="觀世音菩薩於紫竹林〈講經圖〉" loading="lazy">
    <div class="gy-mural__text">
      <h2 class="pa-h2">紫竹林〈講經圖〉</h2>
      <div>
        <p>石雕刻畫觀世音菩薩在紫竹林中修行、為眾生講經說法，神韻生動細膩，與普陀山普濟禪寺的「大士海會」石雕相似。</p>
        <p>前方的雙魚噴泉，象徵修行者能如魚游水，自由無畏地穿梭於娑婆世界，不受生死輪迴束縛。</p>
      </div>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--alt" id="gy-pray">
  <div class="pa-wrap gy-pray">
    <div class="gy-pray__pics">{pic('pavilion', '觀音殿祈願亭', '祈願亭')}{pic('bell', '祈願亭銅鐘', '祈願亭｜銅鐘', pos='30% center')}</div>
    <div>
      <h2 class="pa-h2">祈願亭</h2>
      <p>由竹山「寶騰神轎」大師親手設計，融合日本和風與臺灣神轎風格。亭身由信徒集資製作，經溫府千歲開光加持。</p>
      <p style="margin:.8em 0 26px">正面是醒目的金色「佛」字與祈願對聯，側邊懸掛古樸銅鐘。</p>
      <ol class="pw-tale">
        <li><h3 class="pa-h3">寫下祈願卡</h3><p>把心中的願望寫在卡片上。</p></li>
        <li><h3 class="pa-h3">掛在亭後</h3><p>將祈願卡懸掛於祈願亭背面。</p></li>
        <li><h3 class="pa-h3">敲響銅鐘</h3><p>藉由鐘聲，將心願誠摯傳達給神佛。</p></li>
      </ol>
    </div>
  </div>
</section>

<section class="pa-sec pa-sec--dark">
  <div class="pa-wrap">
    <h2 class="pa-h2">繼續認識平安宮</h2>
    <div class="pw-go gy-more">
      <a class="pa-next__card" href="/faith"><img src="{b.site(3)}" alt="平安宮佛祖殿" loading="lazy"><span class="pa-next__label"><small>佛祖殿與道教信仰</small>佛道信仰文化</span></a>
      <a class="pa-next__card" href="{w.ALL}"><img src="{b.site(1)}" alt="平安宮正殿" loading="lazy"><span class="pa-next__label"><small>天公壇與正殿</small>平安宮眾神信仰</span></a>
      <a class="pa-next__card" href="/art/halls"><img src="{b.pic('front-view')}" alt="平安宮外觀" loading="lazy"><span class="pa-next__label"><small>平安宮文化</small>殿宇建築</span></a>
    </div>
    <a class="pa-back" href="/信仰文化">回到信仰文化</a>
  </div>
</section>'''


if __name__ == '__main__':
    f = b.OUT / f'pinan-guanyin{"-local" if LOCAL else ""}.html'
    html = b.page(CSS, body())
    f.write_text(html, encoding='utf-8', newline='\n')
    print(f.name, len(html), '字元')
