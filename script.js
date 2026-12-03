const button = document.querySelector('.menu-toggle');
const menu = document.querySelector('.mobile-nav');
button?.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  button.setAttribute('aria-expanded', String(open));
  button.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
});
menu?.querySelectorAll('a').forEach((link) => link.addEventListener('click', () => {
  menu.classList.remove('open');
  button.setAttribute('aria-expanded', 'false');
}));

const modal = document.getElementById('request-modal');
const modalPanel = modal?.querySelector('.modal-panel');
const closeButton = modal?.querySelector('.modal-close');
let previousFocus = null;

function closeModal() {
  if (!modal || modal.hidden) return;
  modal.hidden = true;
  document.body.classList.remove('modal-open');
  previousFocus?.focus();
}

document.querySelectorAll('[data-open-form]').forEach((trigger) => {
  trigger.addEventListener('click', (event) => {
    event.preventDefault();
    if (!modal) return;
    previousFocus = trigger;
    modal.hidden = false;
    document.body.classList.add('modal-open');
    modal.querySelector('#modal-title').textContent = trigger.textContent.replace('↗', '').trim();
    closeButton.focus();
  });
});

closeButton?.addEventListener('click', closeModal);
modal?.addEventListener('click', (event) => {
  if (event.target === modal) closeModal();
});
document.addEventListener('keydown', (event) => {
  if (!modal || modal.hidden) return;
  if (event.key === 'Escape') closeModal();
  if (event.key !== 'Tab') return;
  const focusable = [...modalPanel.querySelectorAll('a[href], button:not([disabled]), input, textarea')];
  const first = focusable[0];
  const last = focusable.at(-1);
  if (event.shiftKey && document.activeElement === first) {
    event.preventDefault();
    last.focus();
  } else if (!event.shiftKey && document.activeElement === last) {
    event.preventDefault();
    first.focus();
  }
});

document.querySelectorAll('.lead-form').forEach((form) => {
  form.addEventListener('submit', (event) => event.preventDefault());
});
