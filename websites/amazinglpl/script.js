(function () {
  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var menu = document.getElementById('nav-menu');
  toggle.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  menu.addEventListener('click', function (e) {
    if (e.target.tagName === 'A') {
      menu.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }
  });

  // Header shadow on scroll
  var header = document.querySelector('.site-header');
  var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  document.getElementById('year').textContent = new Date().getFullYear();

  // Quote form: validates, then opens the visitor's mail client.
  // To send to a backend instead, replace the mailto block with a fetch() POST.
  var form = document.getElementById('quote-form');
  var note = form.querySelector('.form-note');
  var TO = 'info@amazinglpl.com';
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true;
    ['name', 'email'].forEach(function (n) {
      var f = form.elements[n];
      var valid = f.value.trim() !== '' && (n !== 'email' || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.value.trim()));
      f.classList.toggle('invalid', !valid);
      if (!valid) ok = false;
    });
    if (!ok) {
      note.textContent = 'Please enter your name and a valid email.';
      note.className = 'form-note err';
      return;
    }
    var d = form.elements;
    var body = [
      'Name: ' + d.name.value,
      'Company: ' + d.company.value,
      'Email: ' + d.email.value,
      'Phone: ' + d.phone.value,
      'Service: ' + d.service.value,
      '',
      d.message.value
    ].join('\n');
    window.location.href = 'mailto:' + TO +
      '?subject=' + encodeURIComponent('Quote request: ' + d.service.value) +
      '&body=' + encodeURIComponent(body);
    note.textContent = 'Thanks! Your email app should open with the enquiry ready to send.';
    note.className = 'form-note ok';
  });
})();
