/* Pagine Abra Fleet Control e Humanoid Studio (scripts/genera_fleet.py, scripts/genera_hs.py):
   schede con immagini e registrazioni, selettore dei robot, copia del codice e calcolo del canone.
   Le registrazioni delle schede si scaricano e partono solo quando la scheda è aperta e visibile;
   con «riduci movimento» restano ferme, con i comandi del lettore. */
(function () {
  var calmo = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function video(root) {
    [].forEach.call(root.querySelectorAll('video[data-src]'), function (v) {
      var on = root.psVis && !v.closest('[hidden]');
      if (!on) { if (!v.paused) v.pause(); return; }
      if (!v.getAttribute('src')) v.setAttribute('src', v.getAttribute('data-src'));
      if (calmo) { v.controls = true; return; }
      var p = v.play();
      if (p && p.catch) p.catch(function () {});
    });
  }

  [].forEach.call(document.querySelectorAll('[data-ps-tabs]'), function (root) {
    var tabs = [].slice.call(root.querySelectorAll('[role="tab"]'));
    function sel(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t, p = document.getElementById(x.getAttribute('aria-controls'));
        x.setAttribute('aria-selected', on ? 'true' : 'false');
        x.tabIndex = on ? 0 : -1;
        if (p) p.hidden = !on;
      });
      if (focus) t.focus();
      video(root);
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, d = (k === 'ArrowRight' || k === 'ArrowDown') ? 1 : (k === 'ArrowLeft' || k === 'ArrowUp') ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        sel(tabs[(i + d + tabs.length) % tabs.length], true);
      });
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { root.psVis = e.isIntersecting; video(root); });
      }, { threshold: 0.2 }).observe(root);
    } else { root.psVis = true; video(root); }
  });

  [].forEach.call(document.querySelectorAll('[data-ps-copy]'), function (b) {
    var testo = b.textContent;
    b.addEventListener('click', function () {
      var el = document.getElementById(b.getAttribute('data-ps-copy'));
      if (!el) return;
      var fatto = function () {
        b.textContent = b.getAttribute('data-ok') || testo;
        setTimeout(function () { b.textContent = testo; }, 1800);
      };
      var vecchio = function () {   // senza Clipboard API (o se la rifiuta): selezione e copia
        var r = document.createRange(), s = window.getSelection();
        r.selectNodeContents(el); s.removeAllRanges(); s.addRange(r);
        try { if (document.execCommand('copy')) fatto(); } catch (e) {}
      };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(el.textContent).then(fatto, vecchio);
      else vecchio();
    });
  });

  [].forEach.call(document.querySelectorAll('[data-ps-calc]'), function (c) {
    var r = c.querySelector('input'), n = c.querySelector('[data-n]'), m = c.querySelector('[data-m]'), y = c.querySelector('[data-y]');
    var pm = +c.getAttribute('data-ps-calc'), pre = c.getAttribute('data-pre') || '', sep = c.getAttribute('data-sep') || '', post = c.getAttribute('data-post') || '';
    function euro(x) { return pre + String(Math.round(x)).replace(/\B(?=(\d{3})+(?!\d))/g, sep) + post; }
    function su() { var k = +r.value; n.textContent = k; m.textContent = euro(k * pm); y.textContent = euro(k * pm * 12); }
    r.addEventListener('input', su);
    su();
  });
})();
