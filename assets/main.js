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

// Contact form: validate in place, then send to FORM_ENDPOINT or open the visitor's email app.
const form = document.getElementById('form');
if (form) {
  const sp = new URLSearchParams(location.search).get('sp');
  if (sp && form.product.querySelector(`option[value="${CSS.escape(sp)}"]`)) form.product.value = sp;
  const status = form.querySelector('.form-status');

  const check = (el) => {
    const field = el.closest('.field');
    field.querySelector('.err')?.remove();
    const ok = el.checkValidity() && !(el.required && !el.value.trim());
    field.classList.toggle('bad', !ok);
    el.setAttribute('aria-invalid', String(!ok));
    if (!ok) {
      const p = document.createElement('span');
      p.className = 'err'; p.id = `${el.id}-err`; p.textContent = el.dataset.msg;
      el.setAttribute('aria-describedby', p.id);
      field.append(p);
    }
    return ok;
  };
  form.querySelectorAll('[data-msg]').forEach((el) => el.addEventListener('blur', () => el.value && check(el)));

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const fields = [...form.querySelectorAll('[data-msg]')];
    const bad = fields.filter((el) => !check(el));
    if (bad.length) { bad[0].focus(); return; }

    const d = Object.fromEntries(new FormData(form));
    const productLabel = form.product.selectedOptions[0]?.value ? form.product.selectedOptions[0].text : '';
    const btn = form.querySelector('button');
    status.className = 'form-status'; status.textContent = '';

    if (form.dataset.endpoint) {
      btn.disabled = true;
      try {
        const r = await fetch(form.dataset.endpoint, {
          method: 'POST', headers: { Accept: 'application/json', 'Content-Type': 'application/json' },
          body: JSON.stringify({ ...d, product: productLabel, page: location.href }),
        });
        if (!r.ok) throw new Error(r.status);
        form.reset();
        status.classList.add('ok'); status.textContent = form.dataset.ok;
      } catch {
        status.classList.add('fail'); status.textContent = form.dataset.fail;
      } finally { btn.disabled = false; }
      return;
    }

    const label = (id) => form.querySelector(`label[for=${id}]`).textContent.replace(' *', '');
    const lines = [`${label('f-name')}: ${d.name}`, `${label('f-phone')}: ${d.phone}`];
    if (d.email) lines.push(`Email: ${d.email}`);
    if (productLabel) lines.push(`${label('f-product')}: ${productLabel}`);
    lines.push('', d.message);
    const subject = `${form.dataset.subject}${productLabel ? ` – ${productLabel}` : ''}`;
    location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(lines.join('\n'))}`;
    status.classList.add('ok'); status.textContent = form.dataset.mail;
  });
}
