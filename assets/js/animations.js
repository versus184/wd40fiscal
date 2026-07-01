(function(){'use strict';
/* NXP-style scroll reveal, count-up, and page transitions */

// Scroll reveal (IntersectionObserver-based)
function initReveal(){
  var els = document.querySelectorAll('.reveal, .reveal-stagger');
  if(!els.length) return;
  var io = new IntersectionObserver(function(entries){
    entries.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}});
  },{threshold:0.1});
  els.forEach(function(el){io.observe(el)});
}

// Count-up animation
function animateCount(el){
  var target = parseFloat(el.dataset.count);
  if(isNaN(target)) return;
  var prefix = el.dataset.prefix || '';
  var suffix = el.dataset.suffix || '';
  var decimals = el.dataset.decimals !== undefined ? parseInt(el.dataset.decimals) : (target < 10 ? 2 : (target >= 1000 ? 1 : 1));
  var dur = 1500, start = null;
  function step(ts){
    if(!start) start = ts;
    var p = Math.min((ts-start)/dur, 1);
    var eased = 1 - Math.pow(1-p, 3);
    el.textContent = prefix + (target*eased).toFixed(decimals) + suffix;
    if(p < 1) requestAnimationFrame(step);
    else el.textContent = prefix + target.toFixed(decimals) + suffix;
  }
  requestAnimationFrame(step);
}

function initCountUp(){
  document.querySelectorAll('[data-count]').forEach(function(el){
    // Check if already visible on load
    var rect = el.getBoundingClientRect();
    if(rect.top < window.innerHeight && rect.bottom > 0){
      animateCount(el);
    } else {
      var io = new IntersectionObserver(function(entries){
        entries.forEach(function(e){if(e.isIntersecting){animateCount(e.target);io.unobserve(e.target)}});
      },{threshold:0.3});
      io.observe(el);
    }
  });
}

// Page enter transition
function initPageEnter(){
  var content = document.getElementById('page-content');
  if(content) content.classList.add('page-enter');
}

function init(){
  initReveal();
  initCountUp();
  initPageEnter();
}

if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
else init();

window.animateCount = animateCount;
})();
