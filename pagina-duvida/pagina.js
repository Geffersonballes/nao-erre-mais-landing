/* Medição igual à da página atual (mesmos eventos do Meta, Google e Clarity). Nada do conteúdo muda por script. */
const CHECKOUT_URL = "{{LINK}}", PRECO = {{PRECO}};
const marca = ev => { try { if (window.clarity) clarity('event', ev); } catch (e) {} };
const track = (ev, data) => { try { if (window.fbq) fbq('track', ev, data || {}); } catch (e) {} };
try { if (window.clarity) { clarity('set', 'cidade', window.NEM_CIDADE || 'geral'); clarity('set', 'pagina', 'cara-de-duvida'); } } catch (e) {}

/* leva UTMs, sck e identificadores do clique para a Hotmart */
function checkoutComUtm() {
  const u = new URL(CHECKOUT_URL), q = new URLSearchParams(location.search);
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'sck', 'gclid', 'gbraid', 'wbraid', 'fbclid'].forEach(k => { if (q.get(k) && !u.searchParams.has(k)) u.searchParams.set(k, q.get(k)); });
  if (!u.searchParams.has('sck') && q.get('utm_content')) u.searchParams.set('sck', q.get('utm_content'));
  return u.toString();
}
document.querySelectorAll('a[data-ev]').forEach(a => a.addEventListener('click', () => marca(a.dataset.ev)));
document.querySelectorAll('a.wa').forEach(a => a.addEventListener('click', () => { marca('whatsapp_duvida'); track('Contact'); }));
document.querySelectorAll('a.pede').forEach(a => a.addEventListener('click', () => track('Contact')));
document.querySelectorAll('a.cta').forEach(a => {
  a.href = checkoutComUtm();
  a.addEventListener('click', ev => {
    if (window.__nemIC) return; window.__nemIC = true;   /* início de checkout: 1 vez por visita */
    marca('checkout_clique'); track('InitiateCheckout', { content_name: 'Método Não Erre Mais!' });
    const novaAba = ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.button === 1;
    let foi = false; const ir = () => { if (!foi) { foi = true; location.href = a.href; } };
    try {
      if (window.gtag && !novaAba) { ev.preventDefault(); gtag('event', 'conversion', { send_to: 'AW-18645302783/i-3TCMuop9AdEP_74rpF', event_callback: ir }); setTimeout(ir, 400); }
      else if (window.gtag) gtag('event', 'conversion', { send_to: 'AW-18645302783/i-3TCMuop9AdEP_74rpF' });
    } catch (e) { ir(); }
  });
});
document.querySelectorAll('.faq details').forEach(d => d.addEventListener('toggle', () => { if (d.open) marca('duvida_' + d.id); }));

/* vídeo do professor: só carrega quando a pessoa toca; mede até onde ela assiste */
document.getElementById('tourV').addEventListener('click', ev => {
  const b = ev.currentTarget, v = document.createElement('video'), d = document.createElement('div');
  v.controls = true; v.playsInline = true; v.poster = b.querySelector('img').src; v.title = 'O professor fala do curso';
  v.src = '/video/curso2-' + (innerWidth < 900 ? '720' : '1080') + '.mp4';
  d.className = 'tour-v'; d.style.cursor = 'default'; d.appendChild(v); b.replaceWith(d); v.focus();
  const p = v.play(); if (p && p.catch) p.catch(() => {});
  const marcos = [[.25, 'video_25'], [.5, 'video_50'], [.75, 'video_75'], [.95, 'video_fim']];
  v.addEventListener('timeupdate', () => { while (marcos.length && v.duration && v.currentTime / v.duration >= marcos[0][0]) marca(marcos.shift()[1]); });
  marca('tour_play');
});
/* fotos do material: dedo, setas da tela ou do teclado; mede se a pessoa passou as fotos */
(() => {
  const f = document.getElementById('fotos'), fig = [...f.children], bs = document.querySelectorAll('.passa button'), conta = document.getElementById('conta');
  let i = 0, medido = false;
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const mostra = () => { conta.textContent = (i + 1) + ' de ' + fig.length; bs[0].disabled = i === 0; bs[1].disabled = i === fig.length - 1; };
  f.addEventListener('scroll', () => {
    const fim = f.scrollLeft + f.clientWidth >= f.scrollWidth - 4;
    i = fim ? fig.length - 1 : Math.min(fig.length - 1, Math.round(f.scrollLeft / (fig[1].offsetLeft - fig[0].offsetLeft)));
    mostra();
    if (i && !medido) { medido = true; marca('fotos_passou'); }
  }, { passive: true });
  bs.forEach(b => b.addEventListener('click', () => { const n = i + Number(b.dataset.p); if (fig[n]) f.scrollTo({ left: fig[n].offsetLeft - fig[0].offsetLeft, behavior: calmo ? 'auto' : 'smooth' }); }));
  mostra();
})();

if ('IntersectionObserver' in window) {
  /* as fotos seguintes já chegam prontas quando a pessoa está perto delas */
  const fo = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { fo.disconnect(); document.querySelectorAll('#fotos img').forEach(i => i.loading = 'eager'); } }, { rootMargin: '300px' });
  fo.observe(document.getElementById('fotos'));
  /* ViewContent: o preço do fechamento apareceu, uma vez por visita */
  const v = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { v.disconnect(); track('ViewContent', { content_name: 'Oferta Método Não Erre Mais!', currency: 'BRL', value: PRECO }); } }, { threshold: .35 });
  v.observe(document.getElementById('preco'));
  /* barra fixa: só quando nenhum outro botão de compra está na tela, e nunca antes do primeiro */
  const barra = document.getElementById('sticky'), na = new Set(), topo = document.querySelector('.topo');
  const b = new IntersectionObserver(es => {
    es.forEach(e => e.isIntersecting ? na.add(e.target) : na.delete(e.target));
    const on = !na.size && topo.getBoundingClientRect().bottom < innerHeight;
    barra.classList.toggle('show', on); document.body.classList.toggle('com-barra', on);
  });
  document.querySelectorAll('main a.cta').forEach(a => b.observe(a));
}
/* dias até a prova, pelo relógio do aparelho */
document.querySelectorAll('[data-prova]').forEach(el => {
  const [y, m, d] = el.dataset.prova.split('-').map(Number), h = new Date();
  const n = Math.round((Date.UTC(y, m - 1, d) - Date.UTC(h.getFullYear(), h.getMonth(), h.getDate())) / 864e5);
  if (n >= 0) el.textContent = n === 0 ? 'é hoje' : n === 1 ? 'falta 1 dia' : 'faltam ' + n + ' dias';
});
