// Lecteur YouTube chargé seulement au clic (pas de cookie avant).
document.querySelectorAll('button.yt').forEach(function (b) {
  b.addEventListener('click', function () {
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.yt + '?autoplay=1&rel=0';
    f.title = b.getAttribute('aria-label').replace('Lire la vidéo ', '');
    f.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    var w = document.createElement('div'); w.className = 'yt-frame'; w.appendChild(f);
    b.replaceWith(w);
  });
});
// Tracé de la carte : se dessine une fois, quand la carte arrive à l'écran.
var maps = document.querySelectorAll('.map');
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('drawn'); io.unobserve(e.target); } });
  }, { threshold: 0.35 });
  maps.forEach(function (m) { m.classList.add('will-draw'); io.observe(m); });
}

// Accueil : fondu lent entre les illustrations (images suivantes chargées après la première).
(function () {
  var sl = document.querySelectorAll('.hero2 .slide');
  if (sl.length < 2 || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  window.addEventListener('load', function () {
    sl.forEach(function (s) { var i = s.querySelector('img[data-src]'); if (i) { i.src = i.dataset.src; } });
    var k = 0;
    setInterval(function () { sl[k].classList.remove('on'); k = (k + 1) % sl.length; sl[k].classList.add('on'); }, 7000);
  });
})();
