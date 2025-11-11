async function loadHistory() {
  const res = await fetch('/api/history');
  const { daily, monthly } = await res.json();
  const dctx = document.getElementById('dailyChart').getContext('2d');
  const mctx = document.getElementById('monthlyChart').getContext('2d');
  const dlabels = daily.map(d => new Date(d.day).toLocaleDateString());
  const ddata = daily.map(d => d.total_ml);
  const mlabels = monthly.map(m => new Date(m.month).toLocaleDateString());
  const mdata = monthly.map(m => m.total_ml);

  new Chart(dctx, {
    type: 'bar',
    data: { labels: dlabels, datasets: [{ label: 'ml/dia', data: ddata, backgroundColor: '#90E0EF' }] },
    options: { scales: { y: { beginAtZero: true } } }
  });

  new Chart(mctx, {
    type: 'line',
    data: { labels: mlabels, datasets: [{ label: 'ml/mês', data: mdata, borderColor: '#0077B6', backgroundColor: 'rgba(0,119,182,0.15)' }] },
    options: { scales: { y: { beginAtZero: true } } }
  });
}

window.addEventListener('load', loadHistory);