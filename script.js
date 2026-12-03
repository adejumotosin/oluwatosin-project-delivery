(() => {
  const trigger = document.querySelector('.menu-trigger');
  const nav = document.querySelector('.nav-links');
  if (trigger && nav) {
    trigger.addEventListener('click', () => {
      const expanded = trigger.getAttribute('aria-expanded') !== 'true';
      trigger.setAttribute('aria-expanded', String(expanded));
      trigger.setAttribute('aria-label', expanded ? 'Close navigation' : 'Open navigation');
      nav.classList.toggle('open', expanded);
    });
    nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
      trigger.setAttribute('aria-expanded', 'false'); nav.classList.remove('open');
    }));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape') { trigger.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); }
    });
  }
  document.querySelectorAll('[data-year]').forEach(el => el.textContent = String(new Date().getFullYear()));
})();
