(function () {
  'use strict';

  // ---- Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('nav-menu');
  if (toggle && menu) {
    toggle.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('open')) {
        menu.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
  }

  // ---- Services dropdown (click/tap on the arrow; hover works on desktop via CSS)
  document.querySelectorAll('.dropdown').forEach(function (dd) {
    var btn = dd.querySelector('.dd-toggle');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', function (e) {
    document.querySelectorAll('.dropdown.open').forEach(function (dd) {
      if (!dd.contains(e.target)) {
        dd.classList.remove('open');
        dd.querySelector('.dd-toggle').setAttribute('aria-expanded', 'false');
      }
    });
  });

  // ---- Header shadow + back-to-top button
  var header = document.querySelector('.site-header');
  var toTop = document.querySelector('.to-top');
  var onScroll = function () {
    var y = window.scrollY;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (toTop) toTop.classList.toggle('show', y > 600);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // ---- Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // ---- Count-up numbers
  document.querySelectorAll('[data-count]').forEach(function (el) {
    var target = parseInt(el.getAttribute('data-count'), 10);
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;
    var started = false;
    new IntersectionObserver(function (entries, obs) {
      if (!entries[0].isIntersecting || started) return;
      started = true; obs.disconnect();
      var t0 = null;
      var step = function (t) {
        if (!t0) t0 = t;
        var p = Math.min((t - t0) / 1200, 1);
        el.textContent = Math.round(target * p);
        if (p < 1) requestAnimationFrame(step);
      };
      el.textContent = '0';
      requestAnimationFrame(step);
    }).observe(el);
  });

  // ---- Footer year
  document.querySelectorAll('.year').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  // ---- Gallery lightbox
  var lb = document.querySelector('.lightbox');
  if (lb) {
    var thumbs = Array.prototype.slice.call(document.querySelectorAll('.g-open'));
    var img = lb.querySelector('img');
    var cap = lb.querySelector('figcaption');
    var idx = 0, lastFocus = null;
    var show = function (i) {
      idx = (i + thumbs.length) % thumbs.length;
      img.src = thumbs[idx].getAttribute('data-src');
      img.alt = cap.textContent = thumbs[idx].getAttribute('data-caption');
    };
    var close = function () { lb.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); };
    thumbs.forEach(function (t, i) {
      t.addEventListener('click', function () {
        lastFocus = t; show(i); lb.hidden = false; document.body.style.overflow = 'hidden';
        lb.querySelector('.lb-close').focus();
      });
    });
    lb.querySelector('.lb-close').addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(idx - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(idx + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(idx - 1);
      if (e.key === 'ArrowRight') show(idx + 1);
    });
  }

  // ---- Enquiry form: validates, then opens the visitor's email app with the
  // enquiry pre-filled to the address in data-to. To post to a backend instead,
  // replace the mailto block with a fetch() call.
  var form = document.getElementById('quote-form');
  if (form) {
    var note = form.querySelector('.form-note');
    var checks = {
      name: function (v) { return v.length > 1; },
      email: function (v) { return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v); },
      phone: function (v) { return /^[+\d][\d\s-]{7,}$/.test(v); }
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var firstBad = null;
      Object.keys(checks).forEach(function (n) {
        var f = form.elements[n];
        var ok = checks[n](f.value.trim());
        f.classList.toggle('invalid', !ok);
        f.setAttribute('aria-invalid', String(!ok));
        if (!ok && !firstBad) firstBad = f;
      });
      if (firstBad) {
        note.textContent = 'Please enter your name, a valid email and a phone number.';
        note.className = 'form-note err';
        firstBad.focus();
        return;
      }
      var d = form.elements;
      var body = [
        'Name: ' + d.name.value,
        'Company: ' + d.company.value,
        'Email: ' + d.email.value,
        'Phone: ' + d.phone.value,
        'Service: ' + d.service.value,
        'From: ' + d.from.value,
        'To: ' + d.to.value,
        '',
        d.message.value
      ].join('\n');
      window.location.href = 'mailto:' + form.getAttribute('data-to') +
        '?subject=' + encodeURIComponent('Enquiry: ' + d.service.value + ' - ' + d.name.value) +
        '&body=' + encodeURIComponent(body);
      note.textContent = 'Thank you! Your email app should open with the enquiry ready to send.';
      note.className = 'form-note ok';
    });
    form.addEventListener('input', function (e) {
      if (e.target.classList.contains('invalid')) {
        e.target.classList.remove('invalid');
        e.target.removeAttribute('aria-invalid');
      }
    });
  }
})();
