(() => {
  const sb = document.getElementById('searchBox');
  const searchableSelector = [
    '.sec-h', '.qs-card', '.vs-grid', '.seq-box', '.tl-box', '.dtree',
    '.myths-grid', '.dialogue-wrap', '.code-box', '.lbl-box', '.table-scroll',
    '.traps-grid', '.hub-wrap', '.quiz-grid', '.gloss-grid', '.dx-sr',
    '.rule-pill', '.checkpoint-box', 'details.disclosure', '.ext-box'
  ].join(', ');

  if (sb) {
    sb.addEventListener('input', () => {
      const q = sb.value.trim().toLowerCase();
      document.querySelectorAll(searchableSelector).forEach((el) => {
        const match = !q || el.textContent.toLowerCase().includes(q);
        el.classList.toggle('search-dim', !match);
      });
    });
  }

  const meta = document.querySelector('meta[name="color-scheme"]');
  const btn = document.getElementById('darkBtn');
  if (!meta || !btn) return;

  const osPrefersDark = () => window.matchMedia('(prefers-color-scheme: dark)').matches;
  const currentRenderedScheme = () => {
    if (meta.content === 'dark' || meta.content === 'light') return meta.content;
    return osPrefersDark() ? 'dark' : 'light';
  };

  const syncLabel = () => {
    const isDark = currentRenderedScheme() === 'dark';
    btn.textContent = isDark ? '☀️ وضع نهاري' : '🌙 وضع ليلي';
    btn.setAttribute('aria-pressed', String(isDark));
  };

  syncLabel();

  btn.addEventListener('click', () => {
    const target = currentRenderedScheme() === 'dark' ? 'light' : 'dark';
    const matchesSystem = (target === 'dark') === osPrefersDark();
    try {
      if (matchesSystem) {
        localStorage.removeItem('color-scheme');
      } else {
        localStorage.setItem('color-scheme', target);
      }
    } catch (_) {
      // Storage unavailable (e.g. restricted local file origin); apply in-memory only.
    }
    meta.content = matchesSystem ? 'light dark' : target;
    syncLabel();
  });

  window.addEventListener('storage', (e) => {
    if (e.key === 'color-scheme') {
      meta.content = e.newValue === 'dark' || e.newValue === 'light' ? e.newValue : 'light dark';
      syncLabel();
    }
  });

  window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', syncLabel);
})();
