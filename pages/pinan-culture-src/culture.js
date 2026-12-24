(function () {
  /* 燈箱：點選帶 data-cap 的照片放大 */
  function initLightbox() {
    var lb = document.getElementById('pa-lb'); if (!lb || lb.dataset.ready) return; lb.dataset.ready = '1';
    document.body.appendChild(lb);
    var imgs = [], idx = 0, big = lb.querySelector('img'), cap = lb.querySelector('p');
    function collect() {
      imgs = [];
      document.querySelectorAll('.pa img[data-cap]').forEach(function (im) { if (im.offsetParent) imgs.push({ src: im.src, cap: im.getAttribute('data-cap'), el: im }); });
    }
    function show(i) { idx = (i + imgs.length) % imgs.length; big.src = imgs[idx].src; cap.textContent = imgs[idx].cap; }
    function close() { lb.classList.remove('is-open'); }
    document.addEventListener('click', function (e) {
      var im = e.target.closest && e.target.closest('.pa img[data-cap]');
      if (!im) return;
      collect();
      show(Math.max(0, imgs.findIndex(function (x) { return x.el === im; })));
      lb.classList.add('is-open');
    });
    lb.addEventListener('click', function (e) { if (e.target.tagName !== 'BUTTON') close(); });
    lb.querySelector('.pa-lb__prev').addEventListener('click', function () { show(idx - 1); });
    lb.querySelector('.pa-lb__next').addEventListener('click', function () { show(idx + 1); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  /* 作品集分類篩選 */
  function initFilter() {
    var bar = document.getElementById('pa-filter'); if (!bar || bar.dataset.ready) return; bar.dataset.ready = '1';
    bar.addEventListener('click', function (e) {
      var btn = e.target.closest('button'); if (!btn) return;
      var kind = btn.getAttribute('data-kind');
      bar.querySelectorAll('button').forEach(function (b) { b.classList.toggle('is-on', b === btn); b.setAttribute('aria-pressed', b === btn); });
      document.querySelectorAll('.pa-tile').forEach(function (t) { t.hidden = kind !== 'all' && t.getAttribute('data-kind') !== kind; });
    });
  }

  /* 頁內跳轉：DUDA 會攔截 # 連結，改由這裡捲動 */
  function initJump() {
    if (window.paJump) return; window.paJump = true;
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('.pa a[href^="#"]'); if (!a) return;
      var to = document.getElementById(a.getAttribute('href').slice(1)); if (!to) return;
      e.preventDefault(); e.stopPropagation();
      to.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
    }, true);
  }

  function boot() { initLightbox(); initFilter(); initJump(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  window.addEventListener('load', boot);
})();
