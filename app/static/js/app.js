async function postJSON(url, data) {
  const res = await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data) });
  return res.json?.() || {};
}

// Progress circle (simple SVG)
function renderProgressCircle(el, totalMl, goalL) {
  const goalMl = Math.round(goalL * 1000);
  const pct = Math.min(100, Math.round((totalMl / goalMl) * 100));
  const size = 120, stroke = 10, r = (size - stroke) / 2, c = 2 * Math.PI * r;
  el.innerHTML = `
    <svg width="${size}" height="${size}" viewBox="0 0 ${size} ${size}">
      <circle cx="${size/2}" cy="${size/2}" r="${r}" stroke="#EAF7FF" stroke-width="${stroke}" fill="none"/>
      <circle cx="${size/2}" cy="${size/2}" r="${r}" stroke="#0077B6" stroke-width="${stroke}" fill="none"
        stroke-dasharray="${c}" stroke-dashoffset="${c * (1 - pct/100)}" stroke-linecap="round" transform="rotate(-90 ${size/2} ${size/2})"/>
      <text x="50%" y="50%" dominant-baseline="middle" text-anchor="middle" font-size="20" fill="#0b2b40">${pct}%</text>
    </svg>`;
}

async function refreshProgress() {
  const res = await fetch('/api/progress');
  const data = await res.json();
  const circle = document.querySelector('.progress-circle');
  const consumed = document.getElementById('consumed');
  if (circle && data) {
    renderProgressCircle(circle, data.total_ml, data.goal_l);
    if (consumed) consumed.textContent = data.total_ml;
    // motivational
    const pct = Math.min(100, Math.round((data.total_ml / (data.goal_l*1000)) * 100));
    const msg = pct < 30 ? 'Começo excelente! 💪' : pct < 60 ? 'Ótimo ritmo, continue! 🚰' : pct < 90 ? 'Quase lá! ✨' : 'Meta quase completa! 🙌';
    const mot = document.getElementById('motivation');
    if (mot) mot.textContent = `Você está a ${pct}% da sua meta. ${msg}`;
  }
}

function initQuickActions() {
  document.querySelectorAll('[data-add]')?.forEach(btn => {
    btn.addEventListener('click', async () => {
      const qty = btn.getAttribute('data-add');
      await postJSON('/intake', { quantity_ml: qty });
      refreshProgress();
    });
  });
}

async function requestNotificationPermission() {
  if (!('Notification' in window)) return;
  if (Notification.permission === 'default') {
    await Notification.requestPermission();
  }
}

async function scheduleAlerts() {
  if (!('Notification' in window) || Notification.permission !== 'granted') return;
  const res = await fetch('/api/alerts');
  const { alerts } = await res.json();
  const now = new Date();
  alerts.forEach(a => {
    const [h, m] = a.at_time.split(':').map(Number);
    const target = new Date(); target.setHours(h, m, 0, 0);
    let delay = target - now; if (delay < 0) delay += 24*60*60*1000; // next day
    setTimeout(() => new Notification(a.message || 'Hora de beber água! 💧'), delay);
  });
}

window.addEventListener('load', () => {
  const circle = document.querySelector('.progress-circle');
  if (circle) {
    const total = Number(circle.dataset.total || 0);
    const goal = Number(circle.dataset.goal || window.HYDROLIFE_GOAL || 2.0);
    renderProgressCircle(circle, total, goal);
    initQuickActions();
    refreshProgress();
    requestNotificationPermission().then(scheduleAlerts);
  }
});