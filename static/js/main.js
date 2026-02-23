document.addEventListener('DOMContentLoaded', () => {

  // Auto-dismiss alerts
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      alert.style.opacity = '0';
      alert.style.transition = 'opacity 0.4s';
      setTimeout(() => alert.remove(), 400);
    }, 4000);
  });

  // Clamp number inputs 0–100
  document.querySelectorAll('input[type="number"]').forEach(input => {
    input.addEventListener('input', () => {
      if (input.value < 0) input.value = 0;
      if (input.value > 100) input.value = 100;
    });
  });

  // Animate score bars on page load
  document.querySelectorAll('.score-bar, .match-bar').forEach(bar => {
    const target = bar.style.width;
    bar.style.width = '0';
    setTimeout(() => { bar.style.transition = 'width 1.2s ease'; bar.style.width = target; }, 200);
  });

  // Smooth scroll for hero anchor
  document.querySelectorAll('a[href^="#"]').forEach(a => {
    a.addEventListener('click', e => {
      const target = document.querySelector(a.getAttribute('href'));
      if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth' }); }
    });
  });

  // Highlight active nav link
  const path = window.location.pathname;
  document.querySelectorAll('.nav-menu a').forEach(a => {
    if (a.getAttribute('href') === path) {
      a.style.color = 'var(--primary)';
      a.style.background = 'var(--primary-light)';
    }
  });

});
