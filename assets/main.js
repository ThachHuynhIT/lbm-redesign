const btn = document.querySelector('.menu-btn');
const nav = document.getElementById('nav');
if (btn && nav) {
  btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });
  nav.addEventListener('click', (e) => {
    if (e.target.tagName === 'A') {
      nav.classList.remove('open');
      btn.setAttribute('aria-expanded', false);
    }
  });
}

// Scroll reveal: blocks fade up as they enter; siblings in a grid follow one another.
const REVEAL = [
  '.head', '.two > *', '.pillars article', '.prod', '.why-grid figure', '.rows li',
  '.proj figure', '.call .wrap > *', '.record', '.photo', '.cols', '.units-list',
  '.logo-meaning > *', '.timeline li', '.line-head', '.item', '.pcard', '.partners',
  '.stock div', '.doc', '.hq > *', '.unit', '.strata', '.jump',
].join(',');
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.documentElement.classList.add('js');
  const all = [...document.querySelectorAll(REVEAL)].filter((el) => !el.closest('.hero'));
  // skip anything already inside a revealing block, so nothing animates twice
  const els = all.filter((el) => !all.some((o) => o !== el && o.contains(el)));
  els.forEach((el) => {
    const sibs = [...el.parentElement.children].filter((c) => els.includes(c));
    const i = sibs.indexOf(el);
    if (i > 0) el.style.setProperty('--d', `${Math.min(i % 4, 3) * 0.1}s`);
    el.classList.add('rv');
  });
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  els.forEach((el) => io.observe(el));
}
