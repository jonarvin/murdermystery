// Räknaren längst ned
(() => { const nu = document.getElementById('nu'); let s = 0;
  const t = setInterval(() => { if (document.hidden || ++s < 75) return; nu.textContent = '2'; clearInterval(t); }, 1000); })();
