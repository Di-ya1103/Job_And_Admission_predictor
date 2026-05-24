/**
 * AJPS — main.js
 * Global JS utilities loaded on every authenticated page.
 */

/* ── Auto-dismiss toasts ──────────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.toast').forEach(el => {
    setTimeout(() => {
      el.classList.remove('show');
      el.style.opacity = '0';
    }, 4500);
  });
});

/* ── Sidebar toggle (mobile) ─────────────────────────────────────────────── */
function toggleSidebar() {
  const sidebar = document.getElementById('sidebar');
  if (sidebar) sidebar.classList.toggle('show');
}

/* ── Active nav link highlight (fallback) ────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  const currentPath = window.location.pathname;
  document.querySelectorAll('.sidebar-nav .nav-link').forEach(link => {
    if (link.getAttribute('href') && currentPath.startsWith(link.getAttribute('href'))) {
      link.classList.add('active');
    }
  });
});

/* ── Confirm delete dialogs ──────────────────────────────────────────────── */
document.querySelectorAll('[data-confirm]').forEach(el => {
  el.addEventListener('click', function(e) {
    if (!confirm(this.dataset.confirm || 'Are you sure?')) {
      e.preventDefault();
    }
  });
});

/* ── Number counter animation ────────────────────────────────────────────── */
function animateCounter(el, target, duration = 1000) {
  const start = 0;
  const startTime = performance.now();
  function update(currentTime) {
    const elapsed = currentTime - startTime;
    const progress = Math.min(elapsed / duration, 1);
    el.textContent = Math.floor(progress * target);
    if (progress < 1) requestAnimationFrame(update);
  }
  requestAnimationFrame(update);
}

document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-counter]').forEach(el => {
    const target = parseInt(el.dataset.counter, 10);
    if (!isNaN(target)) animateCounter(el, target);
  });
});

/* ── Chart.js global theme ───────────────────────────────────────────────── */
if (typeof Chart !== 'undefined') {
  Chart.defaults.color = '#7b7fa8';
  Chart.defaults.borderColor = 'rgba(99,102,241,0.08)';
  Chart.defaults.font.family = "'Space Grotesk', sans-serif";
  Chart.defaults.font.size = 12;
}
