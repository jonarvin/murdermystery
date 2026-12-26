// Ljuset på sidan. Det brinner ned lite för varje låst del som öppnas. Bara utseende, läser inget annat än vad som är upplåst.
(() => {
const LS = window.FALL.slug + ':', rot = document.documentElement;
const DELAR = ['mobil', 'kuvert-b', 'anteckning', 'kuvert-c', 'studio'];
const har = k => { try { return !!localStorage.getItem(LS + k); } catch { return false; } };
const matt = () => { rot.dataset.oppet = DELAR.filter(har).length; rot.toggleAttribute('data-gryning', har('atal')); };
matt();
// Upplåst på den här sidan, i en annan flik eller på väg tillbaka från mobilen
document.querySelectorAll('.env.locked').forEach(e => new MutationObserver(() => setTimeout(matt, 50)).observe(e, { attributes: true, attributeFilter: ['class'] }));
addEventListener('storage', matt); addEventListener('pageshow', matt);
document.addEventListener('visibilitychange', () => document.hidden || matt());
})();
