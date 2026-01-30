import './style.css'

// Intersection Observer for scroll-triggered animations
const observerOptions = {
  root: null,
  rootMargin: '0px',
  threshold: 0.15
};

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, observerOptions);

// Navigation Active State Observer
const navObserverOptions = {
  root: null,
  rootMargin: '-50% 0px -50% 0px', // Detect when section is in the middle of viewport
  threshold: 0
};

const navObserver = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      const id = entry.target.getAttribute('id');
      document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.toggle('active', link.getAttribute('href') === `#${id}`);
      });
    }
  });
}, navObserverOptions);

// Staggered Entrance Utility
document.querySelectorAll('.stagger').forEach(el => {
  observer.observe(el);
});

// Select all elements with the data-animate attribute
document.querySelectorAll('[data-animate]').forEach(el => {
  observer.observe(el);
});

// Observe sections for navigation
document.querySelectorAll('section[id]').forEach(section => {
  navObserver.observe(section);
});

// Dynamic Tech Accent: Simulating a system boot sequence
console.log('%c [SYSTEM] Boot sequence initiated...', 'color: #3b82f6; font-weight: bold;');
console.log('%c [SYSTEM] Prajwal_v2.0 loaded successfully.', 'color: #8b5cf6; font-weight: bold;');

// Fetching vitals from the simulated Python generated JSON
fetch('/assets/vitals.json')
  .then(response => response.json())
  .then(data => {
    console.log('[SYSTEM] Vitals Received:', data);
    // Optional: Update UI with these vitals in the footer or a specialized widget
  })
  .catch(() => {
    console.warn('[SYSTEM] Local vitals node offline. Using cached state.');
  });
