'use strict';

(() => {
  const menuButton = document.querySelector('[data-menu-toggle]');
  const mobileNav = document.querySelector('[data-mobile-nav]');
  const closeMenu = () => {
    if (!menuButton || !mobileNav) return;
    menuButton.setAttribute('aria-expanded', 'false');
    menuButton.setAttribute('aria-label', 'Open navigation');
    mobileNav.hidden = true;
  };
  menuButton?.addEventListener('click', () => {
    const open = menuButton.getAttribute('aria-expanded') !== 'true';
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    mobileNav.hidden = !open;
  });
  mobileNav?.querySelectorAll('a').forEach(link => link.addEventListener('click', closeMenu));
  document.addEventListener('keydown', event => { if (event.key === 'Escape') closeMenu(); });
  matchMedia('(min-width: 901px)').addEventListener('change', event => { if (event.matches) closeMenu(); });

  const catalogue = document.querySelector('[data-catalogue]');
  if (catalogue) {
    const cards = Array.from(catalogue.querySelectorAll('[data-game-card]'));
    const filters = Array.from(document.querySelectorAll('[data-filter]'));
    const search = document.querySelector('[data-game-search]');
    const status = document.querySelector('[data-result-count]');
    const empty = document.querySelector('[data-empty-state]');
    const params = new URLSearchParams(location.search);
    let genre = filters.some(button => button.dataset.filter === params.get('genre')) ? params.get('genre') : 'All';
    if (search) search.value = params.get('q') || '';
    function applyFilters(updateAddress = false) {
      const query = (search?.value || '').trim().toLowerCase();
      let count = 0;
      cards.forEach(card => {
        const visible = (genre === 'All' || card.dataset.genre === genre) && card.dataset.search.toLowerCase().includes(query);
        card.hidden = !visible;
        if (visible) count++;
      });
      filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === genre)));
      if (status) status.textContent = query || genre !== 'All' ? `${count} ${count === 1 ? 'game' : 'games'} found` : `All ${cards.length} games · Find your next favorite`;
      if (empty) empty.hidden = count > 0;
      if (updateAddress) {
        const next = new URL(location.href);
        genre === 'All' ? next.searchParams.delete('genre') : next.searchParams.set('genre', genre);
        query ? next.searchParams.set('q', search.value.trim()) : next.searchParams.delete('q');
        history.replaceState(null, '', next);
      }
    }
    filters.forEach(button => button.addEventListener('click', () => { genre = button.dataset.filter; applyFilters(true); }));
    search?.addEventListener('input', () => applyFilters(true));
    document.querySelector('[data-reset-filters]')?.addEventListener('click', () => {
      genre = 'All';
      if (search) search.value = '';
      applyFilters(true);
      search?.focus();
    });
    applyFilters();
    window.addEventListener('pageshow', () => applyFilters());
  }

  document.querySelectorAll('[data-gallery]').forEach(gallery => {
    const section = gallery.closest('section');
    section?.querySelector('[data-gallery-previous]')?.addEventListener('click', () => gallery.scrollBy({ left: -gallery.clientWidth * .8, behavior: 'smooth' }));
    section?.querySelector('[data-gallery-next]')?.addEventListener('click', () => gallery.scrollBy({ left: gallery.clientWidth * .8, behavior: 'smooth' }));
  });

  const lightbox = document.querySelector('[data-lightbox]');
  const shots = Array.from(document.querySelectorAll('[data-screenshot]'));
  if (lightbox && shots.length && typeof lightbox.showModal === 'function') {
    const large = lightbox.querySelector('[data-lightbox-image]');
    const caption = lightbox.querySelector('[data-lightbox-caption]');
    const counter = lightbox.querySelector('[data-lightbox-counter]');
    let active = 0;
    let trigger;
    const show = index => {
      active = (index + shots.length) % shots.length;
      const shot = shots[active];
      large.src = shot.dataset.full;
      large.alt = shot.querySelector('img').alt;
      caption.textContent = shot.dataset.caption;
      counter.textContent = `${active + 1} of ${shots.length}`;
    };
    const close = () => lightbox.close();
    shots.forEach((shot, index) => shot.addEventListener('click', event => {
      event.preventDefault();
      trigger = shot;
      show(index);
      lightbox.showModal();
      document.body.classList.add('dialog-open');
    }));
    lightbox.querySelector('[data-lightbox-close]')?.addEventListener('click', close);
    lightbox.querySelector('[data-lightbox-previous]')?.addEventListener('click', () => show(active - 1));
    lightbox.querySelector('[data-lightbox-next]')?.addEventListener('click', () => show(active + 1));
    lightbox.addEventListener('click', event => { if (event.target === lightbox) close(); });
    lightbox.addEventListener('close', () => { document.body.classList.remove('dialog-open'); trigger?.focus(); });
    lightbox.addEventListener('keydown', event => {
      if (event.key === 'ArrowRight') { event.preventDefault(); show(active + 1); }
      if (event.key === 'ArrowLeft') { event.preventDefault(); show(active - 1); }
    });
  }

  const gameSelect = document.querySelector('[data-support-game]');
  const emailLink = document.querySelector('[data-support-email]');
  gameSelect?.addEventListener('change', () => {
    const selected = gameSelect.value || 'General enquiry';
    emailLink.href = `mailto:classicfreegames3d@gmail.com?subject=${encodeURIComponent('CFG Studio support: ' + selected)}&body=${encodeURIComponent('Game: ' + selected + '\nDevice model: \nAndroid version: \nGame version: \n\nHow can we help?\n')}`;
  });

  const copyEmail = document.querySelector('[data-copy-email]');
  copyEmail?.addEventListener('click', async () => {
    const status = document.querySelector('[data-copy-status]');
    try {
      await navigator.clipboard.writeText('classicfreegames3d@gmail.com');
      if (status) status.textContent = 'Email address copied.';
    } catch {
      if (status) status.textContent = 'Email us at classicfreegames3d@gmail.com';
    }
  });

  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('is-visible'); observer.unobserve(entry.target); }
    }), { threshold: .06, rootMargin: '0px 0px 35px 0px' });
    document.querySelectorAll('[data-reveal]').forEach(element => { element.classList.add('reveal-ready'); observer.observe(element); });
  }
})();
