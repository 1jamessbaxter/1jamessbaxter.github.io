'use strict';
const box = document.querySelector('#lightbox');
const photo = document.querySelector('#lightbox-image');
const caption = document.querySelector('#lightbox-caption');
document.querySelectorAll('[data-image]').forEach(button => {
  button.addEventListener('click', () => {
    photo.src = button.dataset.image;
    photo.alt = button.querySelector('img').alt;
    caption.textContent = button.dataset.caption;
    box.showModal();
  });
});
box.addEventListener('click', event => {
  if (event.target === box) {
    const rect = box.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) box.close();
  }
});
document.querySelector('#year').textContent = new Date().getFullYear();

// Keep sound from overlapping when a visitor starts another trailer.
const trailers = Array.from(document.querySelectorAll('video'));
trailers.forEach(video => {
  video.addEventListener('play', () => {
    trailers.forEach(other => { if (other !== video) other.pause(); });
  });
});
