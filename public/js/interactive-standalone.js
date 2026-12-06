/* Match the blog theme without reloading the iframe or resetting its controls. */
(() => {
  const root = document.documentElement;
  const system = matchMedia('(prefers-color-scheme: dark)');
  let parentTheme;
  try {
    if (parent !== window) parentTheme = parent.document.documentElement;
  } catch (_) { /* A standalone page may be embedded by another site. */ }
  function apply() {
    let saved;
    try { saved = localStorage.getItem('theme'); } catch (_) {}
    root.dataset.theme = parentTheme?.dataset.theme || saved || (system.matches ? 'dark' : 'light');
  }
  if (parentTheme) new MutationObserver(apply).observe(parentTheme, {attributes:true, attributeFilter:['data-theme']});
  addEventListener('storage', apply);
  system.addEventListener('change', apply);
  apply();
})();
