(() => {
  const panel = document.getElementById('staff-notifications');
  const list = document.getElementById('staff-notification-list');
  const count = document.getElementById('staff-notification-count');
  if (!panel || !list || !count) return;
  let activeFilter = 'all';
  let known = new Set(Array.from(list.querySelectorAll('[data-notification-id]')).map(el => el.dataset.notificationId));
  const safe = value => String(value ?? '');
  const filters = Array.from(panel.querySelectorAll('[data-filter]'));
  function render(rows) {
    const visible = rows.filter(row => activeFilter === 'all' || (activeFilter === 'unread' ? !row.read_at : !!row.read_at));
    list.replaceChildren();
    if (!visible.length) {
      const empty = document.createElement('p'); empty.className = 'muted';
      empty.textContent = activeFilter === 'unread' ? 'No unread notifications.' : activeFilter === 'read' ? 'No read notifications yet.' : 'No notifications yet. New orders will appear here automatically.';
      list.append(empty); return;
    }
    visible.forEach(row => {
      const link = document.createElement('a');
      link.className = `staff-notification-item ${row.read_at ? 'is-read' : 'is-unread'}`;
      link.href = `/staff/notifications/${encodeURIComponent(row.id)}/open`;
      link.dataset.notificationId = safe(row.id); link.dataset.read = row.read_at ? 'true' : 'false';
      const icon = document.createElement('span'); icon.className = 'staff-notification-icon'; icon.textContent = '●';
      const body = document.createElement('span');
      const title = document.createElement('b'); title.textContent = safe(row.title);
      body.append(title);
      if (row.stall_name) { const stall = document.createElement('small'); stall.className = 'notification-stall'; stall.textContent = safe(row.stall_name); body.append(stall); }
      const message = document.createElement('small'); message.textContent = safe(row.message);
      const time = document.createElement('small'); time.className = 'notification-time'; time.textContent = safe(row.created_at);
      body.append(message, time);
      const state = document.createElement('span'); state.className = 'notification-state'; state.textContent = row.read_at ? 'READ' : 'NEW';
      if (!known.has(safe(row.id)) && !row.read_at) link.classList.add('notification-arrived');
      link.append(icon, body, state); list.append(link);
    });
    known = new Set(rows.map(row => safe(row.id)));
  }
  filters.forEach(button => button.addEventListener('click', () => {
    activeFilter = button.dataset.filter;
    filters.forEach(item => { const selected = item === button; item.classList.toggle('active', selected); item.setAttribute('aria-pressed', selected ? 'true' : 'false'); });
    refresh();
  }));
  async function refresh() {
    try {
      const response = await fetch(panel.dataset.feedUrl, { credentials: 'same-origin', cache: 'no-store' });
      if (!response.ok) return;
      const data = await response.json();
      count.textContent = `${Number(data.unread_count || 0)} unread`;
      render(data.notifications || []);
    } catch (_) { /* Keep the last visible notification history if polling is temporarily unavailable. */ }
  }
  refresh();
  window.setInterval(refresh, 10000);
})();
