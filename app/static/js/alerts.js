// Extra behavior for alerts page
window.addEventListener('load', async () => {
  if ('Notification' in window) {
    const perm = Notification.permission;
    const p = document.createElement('p');
    p.className = 'muted';
    p.textContent = perm === 'granted' ? 'Notificações do navegador ativas.' : 'Ative as notificações do navegador para receber lembretes.';
    document.querySelector('.card').appendChild(p);
  }
});