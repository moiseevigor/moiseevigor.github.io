(() => {
  function revealPassage() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = document.getElementById(id);
    const section = target?.closest('details');
    if (!section || section.open) return;
    section.open = true;
    requestAnimationFrame(() => target.scrollIntoView());
  }
  window.addEventListener('hashchange', revealPassage);
  revealPassage();
})();
