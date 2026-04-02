// ── Navbar scroll shadow ─────────────────────────────────────────────────────
const nav = document.getElementById('mainNav');
if (nav) {
  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 20);
  });
}

// ── Mobile drawer ────────────────────────────────────────────────────────────
const hamburger     = document.getElementById('hamburger');
const navDrawer     = document.getElementById('navDrawer');
const drawerClose   = document.getElementById('drawerClose');
const drawerBackdrop = document.getElementById('drawerBackdrop');

function openDrawer()  { navDrawer.classList.add('open'); drawerBackdrop.classList.add('show'); document.body.style.overflow='hidden'; }
function closeDrawer() { navDrawer.classList.remove('open'); drawerBackdrop.classList.remove('show'); document.body.style.overflow=''; }

if (hamburger)     hamburger.addEventListener('click', openDrawer);
if (drawerClose)   drawerClose.addEventListener('click', closeDrawer);
if (drawerBackdrop) drawerBackdrop.addEventListener('click', closeDrawer);

// ── Skill bar animation on scroll ───────────────────────────────────────────
function animateBars() {
  document.querySelectorAll('.skill-bar[data-pct]').forEach(bar => {
    bar.style.width = bar.getAttribute('data-pct') + '%';
  });
}
const skillSection = document.querySelector('.skills-wrap');
if (skillSection) {
  new IntersectionObserver((entries) => {
    if (entries[0].isIntersecting) { setTimeout(animateBars, 150); }
  }, { threshold: 0.1 }).observe(skillSection);
} else {
  setTimeout(animateBars, 300);
}

// ── Auto-dismiss flash messages ──────────────────────────────────────────────
document.querySelectorAll('.flash').forEach(f => {
  setTimeout(() => { f.style.transition = 'opacity .5s'; f.style.opacity = '0'; setTimeout(() => f.remove(), 500); }, 5000);
});
