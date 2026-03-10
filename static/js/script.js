/**
 * script.js – Pizzaria Sabor da Itália
 * Funções globais usadas em todas as páginas
 */

// ── Navbar: muda aparência ao rolar ──────────────────────────────
const navbar  = document.getElementById('navbar');
const btnTopo = document.getElementById('btnTopo');

window.addEventListener('scroll', () => {
  const y = window.scrollY;
  // Adiciona classe "scrolled" para mudar cor da navbar
  navbar.classList.toggle('scrolled', y > 60);
  // Exibe botão "voltar ao topo" após 400px de scroll
  btnTopo.classList.toggle('visivel', y > 400);
});

// ── Menu mobile (hamburger) ───────────────────────────────────────
const hamburger = document.getElementById('hamburger');
const navLinks  = document.getElementById('navLinks');

if (hamburger) {
  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('aberto');
    navLinks.classList.toggle('aberto');
  });

  // Fecha o menu ao clicar em um link
  navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('aberto');
      navLinks.classList.remove('aberto');
    });
  });
}

// ── Toast de notificação ──────────────────────────────────────────
let toastTimer = null;

/**
 * Exibe uma mensagem temporária na parte inferior da tela.
 * @param {string} mensagem - Texto a ser exibido
 * @param {number} duracao  - Duração em ms (padrão: 3000)
 */
function mostrarToast(mensagem, duracao = 3000) {
  const toast = document.getElementById('toast');
  if (!toast) return;
  toast.textContent = mensagem;
  toast.classList.add('visivel');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove('visivel'), duracao);
}

// ── Smooth scroll para âncoras ────────────────────────────────────
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener('click', e => {
    const alvo = document.querySelector(link.getAttribute('href'));
    if (alvo) {
      e.preventDefault();
      alvo.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
});

// ── Animações de entrada ao rolar (IntersectionObserver) ──────────
const observador = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visivel');
      observador.unobserve(entry.target); // Para de observar após animar
    }
  });
}, { threshold: 0.10 });

// Aplica animação nos cards e seções
document.querySelectorAll(
  '.pizza-card, .dif-card, .valor-card, .numero-item, .info-item'
).forEach((el, i) => {
  el.style.opacity   = '0';
  el.style.transform = 'translateY(24px)';
  el.style.transition = `opacity .5s ease ${(i % 4) * 80}ms, transform .5s ease ${(i % 4) * 80}ms`;
  observador.observe(el);
});

// Classe que ativa a animação
document.addEventListener('DOMContentLoaded', () => {
  // Adiciona classe 'visivel' aos elementos quando entram na tela
  document.querySelectorAll(
    '.pizza-card, .dif-card, .valor-card, .numero-item, .info-item'
  ).forEach(el => {
    el.classList.add('_animavel');
  });
});

// Callback do observer que adiciona estilo direto
const ativarAnimacao = (entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity   = '1';
      entry.target.style.transform = 'translateY(0)';
    }
  });
};

const obs2 = new IntersectionObserver(ativarAnimacao, { threshold: 0.08 });
document.querySelectorAll(
  '.pizza-card, .dif-card, .valor-card, .numero-item, .info-item'
).forEach(el => obs2.observe(el));
