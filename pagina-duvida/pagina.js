/* Medição igual à da página atual (mesmos eventos do Meta, Google e Clarity). Nada do conteúdo muda por script. */
const CHECKOUT_URL = "{{LINK}}", PRECO = {{PRECO}};
const marca = ev => { try { if (window.clarity) clarity('event', ev); } catch (e) {} };
const track = (ev, data) => { try { if (window.fbq) fbq('track', ev, data || {}); } catch (e) {} };
try { if (window.clarity) { clarity('set', 'cidade', window.NEM_CIDADE || 'geral'); clarity('set', 'pagina', 'edital'); } } catch (e) {}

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

/* fotos do material: passam sozinhas (a página vira) enquanto estão na tela e param de vez quando a pessoa mexe (dedo, seta, toque ou teclado) */
(() => {
  const f = document.getElementById('fotos'), fig = [...f.children], n = fig.length, passa = document.querySelector('.passa'), tr = [...passa.querySelectorAll('.tr i')], conta = document.getElementById('conta');
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let i = 0, solto = !calmo, visto = false, pausa = false, x0 = null, dx = 0, medido = false;
  const anda = () => passa.classList.toggle('parado', !visto || pausa || document.hidden);
  const mostra = () => {
    fig.forEach((g, k) => {
      const d = (k - i + n) % n, novo = d === n - 1 ? -1 : d;
      g.classList.toggle('volta', Math.abs(novo - Number(g.dataset.d)) > 1);   /* a que dá a volta na pilha não cruza a tela */
      g.dataset.d = novo;
    });
    tr.forEach((t, k) => { t.className = k < i || (k === i && !solto) ? 'ja' : k === i ? 'anda' : ''; t.style.setProperty('--t', fig[k].dataset.t + 's'); });
    conta.textContent = (i + 1) + ' de ' + n;
  };
  const vai = p => { i = (i + p + n) % n; mostra(); };
  const mexeu = p => { solto = false; if (!medido) { medido = true; marca('fotos_passou'); } conta.setAttribute('aria-live', 'polite'); vai(p); };
  passa.addEventListener('animationend', () => { if (solto) vai(1); });
  passa.querySelectorAll('button').forEach(b => b.addEventListener('click', () => mexeu(Number(b.dataset.p))));
  f.addEventListener('keydown', e => { if (!e.altKey && !e.ctrlKey && !e.metaKey && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) { e.preventDefault(); mexeu(e.key === 'ArrowRight' ? 1 : -1); } });
  f.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') { pausa = true; anda(); } });
  f.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && x0 === null) { pausa = false; anda(); } });
  document.addEventListener('visibilitychange', anda);
  f.addEventListener('dragstart', e => e.preventDefault());
  f.addEventListener('pointerdown', e => { if (e.button || !e.isPrimary) return; x0 = e.clientX; dx = 0; pausa = true; anda(); });
  addEventListener('pointermove', e => {
    if (x0 === null || !e.isPrimary) return;
    dx = e.clientX - x0; f.classList.add('dedo'); f.style.setProperty('--x', dx * .5 + 'px'); f.style.setProperty('--g', Math.max(-80, Math.min(0, dx * .3)) + 'deg');
  });
  const larga = ok => e => {
    if (x0 === null || !e.isPrimary) return;
    x0 = null; f.classList.remove('dedo'); f.style.removeProperty('--x'); f.style.removeProperty('--g');
    pausa = e.pointerType === 'mouse' && f.matches(':hover'); anda();
    if (!ok) return;
    if (Math.abs(dx) > 40) return mexeu(dx < 0 ? 1 : -1);
    if (Math.abs(dx) >= 8) { solto = false; return mostra(); }
    const g = e.target.closest && e.target.closest('#fotos figure');
    if (g) { if (g.dataset.d !== '0') mexeu(g.dataset.d === '-1' ? -1 : 1); else { solto = false; mostra(); } }
  };
  addEventListener('pointerup', larga(true)); addEventListener('pointercancel', larga(false));
  if ('IntersectionObserver' in window) new IntersectionObserver(es => { visto = es[es.length - 1].isIntersecting; anda(); }, { threshold: .6 }).observe(passa);
  anda(); mostra();
})();

if ('IntersectionObserver' in window) {
  /* as fotos seguintes já chegam prontas quando a pessoa está perto delas */
  const fo = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { fo.disconnect(); document.querySelectorAll('#fotos img').forEach(i => i.loading = 'eager'); } }, { rootMargin: '300px' });
  fo.observe(document.getElementById('fotos'));
  /* ViewContent: o preço do fechamento apareceu, uma vez por visita */
  const v = new IntersectionObserver(es => { if (es.some(e => e.isIntersecting)) { v.disconnect(); track('ViewContent', { content_name: 'Oferta Método Não Erre Mais!', currency: 'BRL', value: PRECO }); } }, { threshold: .35 });
  v.observe(document.getElementById('preco'));
  /* barra fixa: só entre o primeiro botão e o preço, quando nenhum botão de compra está na tela */
  const barra = document.getElementById('sticky'), na = new Set(), topo = document.querySelector('.topo'), preco = document.getElementById('preco');
  const b = new IntersectionObserver(es => {
    es.forEach(e => e.isIntersecting ? na.add(e.target) : na.delete(e.target));
    const on = !na.size && topo.getBoundingClientRect().bottom < innerHeight && preco.getBoundingClientRect().top > 0;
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
