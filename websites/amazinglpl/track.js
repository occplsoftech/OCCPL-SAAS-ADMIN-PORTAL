// Track Shipment: the same behaviour as the courier web app's public tracking page
// (src/app/features/public/track-shipment.ts), on the courier backend's public API:
//   GET  {api}/track/{number}                      -> shipment summary + timeline (404 when unknown)
//   POST {api}/track/{number}/verify {phoneLast4}  -> proof of delivery, for delivered shipments
// The API base comes from data-api on #track-app. The backend must list this site's origin in its
// CORS settings (WEBSITE_ORIGINS, see infra/vps/RUNBOOK.md section 7a).
(function () {
  'use strict';

  var app = document.getElementById('track-app');
  if (!app) return;
  var API = app.getAttribute('data-api').replace(/\/+$/, '');

  var form = document.getElementById('track-form');
  var input = document.getElementById('track-q');
  var btn = document.getElementById('track-btn');
  var empty = document.getElementById('track-empty');
  var out = document.getElementById('track-result');

  // Status badge tones, as the web app's StatusBadge.
  function tone(v) {
    v = String(v || '').toUpperCase();
    if (['ACTIVE', 'DELIVERED', 'PAID', 'APPROVED'].indexOf(v) >= 0) return 'success';
    if (['PENDING', 'TRIAL', 'IN_TRANSIT'].indexOf(v) >= 0) return 'warning';
    if (['INACTIVE', 'SUSPENDED', 'EXPIRED', 'LOCKED', 'DISABLED', 'REJECTED', 'RTO'].indexOf(v) >= 0) return 'danger';
    return 'neutral';
  }
  function humanize(v) {
    return String(v || '').replace(/_/g, ' ').toLowerCase();
  }
  function esc(v) {
    return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  // Angular's 'medium' date format, e.g. "Nov 28, 2026, 6:18:13 PM".
  function medium(v) {
    if (!v) return '';
    var d = new Date(v);
    if (isNaN(d)) return esc(v);
    return d.toLocaleString('en-US', {
      month: 'short', day: 'numeric', year: 'numeric',
      hour: 'numeric', minute: '2-digit', second: '2-digit'
    });
  }
  function fact(label, value) {
    return '<div><p class="cap">' + esc(label) + '</p><p>' + esc(value || '—') + '</p></div>';
  }
  function setBusy(b, busy) {
    b.disabled = busy;
    b.classList.toggle('is-loading', busy);
  }

  function request(method, path, body) {
    var opts = { method: method, headers: { Accept: 'application/json' } };
    if (body) {
      opts.headers['Content-Type'] = 'application/json';
      opts.body = JSON.stringify(body);
    }
    return fetch(API + path, opts).then(function (res) {
      return res.json().catch(function () { return null; }).then(function (json) {
        if (!res.ok) {
          var err = new Error((json && json.message) || ('HTTP ' + res.status));
          err.status = res.status;
          throw err;
        }
        // The backend may wrap payloads as {success, data}; the web app's ApiService unwraps it.
        return json && json.data !== undefined && json.success !== undefined ? json.data : json;
      });
    });
  }

  var current = null;

  function track(q) {
    q = (q || '').trim();
    if (!q) { input.focus(); return; }
    setBusy(btn, true);
    empty.hidden = true;
    out.hidden = true;
    out.innerHTML = '';
    current = null;
    request('GET', '/track/' + encodeURIComponent(q)).then(function (r) {
      setBusy(btn, false);
      current = r;
      render(r);
      try { history.replaceState(null, '', '?q=' + encodeURIComponent(q)); } catch (e) { /* file:// */ }
    }).catch(function (e) {
      setBusy(btn, false);
      if (e.status === 404 || e.status === 400) {
        empty.textContent = 'No shipment matches "' + q + '". Check the number and try again.';
      } else {
        empty.textContent = 'Tracking is unavailable right now. Please try again in a moment, or call us.';
        console.error('Track shipment failed', e);
      }
      empty.hidden = false;
    });
  }

  function render(r) {
    var h = '';
    h += '<div class="track-head"><div><p class="cap">AWB / Tracking No.</p>' +
         '<p class="track-number">' + esc(r.trackingNumber) + '</p></div>' +
         '<span class="badge" data-tone="' + tone(r.status) + '">' + esc(humanize(r.status)) + '</span></div>';

    h += '<div class="track-grid">';
    h += fact(r.carrier ? 'Reference' : 'Shipment No.', r.shipmentNumber);
    if (r.carrier) h += fact('Delivered by', r.carrier);
    h += fact('From', r.fromCity) + fact('To', r.toCity) + fact('Booking Date', r.bookingDate);
    if (r.expectedDeliveryDate) h += fact('Expected Delivery', r.expectedDeliveryDate);
    h += '</div>';

    if (r.latestStatus || r.latestLocation) {
      h += '<p class="track-latest"><span class="cap">Latest update</span>' +
           esc(r.latestStatus || '') + (r.latestStatus && r.latestLocation ? ' · ' : '') + esc(r.latestLocation || '') + '</p>';
    }

    var tl = r.timeline || [];
    if (tl.length) {
      h += '<div class="track-timeline"><p class="cap">Timeline</p><ul>';
      tl.forEach(function (ev, i) {
        h += '<li' + (i === 0 ? ' class="latest"' : '') + '><span class="dot" aria-hidden="true"></span>' +
             '<span class="tl-status">' + esc(humanize(ev.status)) + '</span>' +
             '<span class="tl-date">' + (ev.changedAt ? medium(ev.changedAt) : '') + '</span></li>';
      });
      h += '</ul></div>';
    }

    if (String(r.status).toUpperCase() === 'DELIVERED' && !r.carrier) {
      h += '<div class="pod" id="pod"><p class="cap">Proof of delivery</p><div id="pod-body"></div></div>';
    }

    out.innerHTML = h;
    out.hidden = false;
    if (document.getElementById('pod')) podForm();
  }

  function podForm(error) {
    var body = document.getElementById('pod-body');
    body.innerHTML =
      '<p class="pod-note">Enter the last 4 digits of the receiver\'s phone number to see the delivery photo.</p>' +
      '<form class="track-row" id="pod-form" novalidate>' +
      '<label class="track-field">Receiver\'s phone, last 4 digits' +
      '<input id="pod-phone" type="tel" inputmode="numeric" maxlength="4" placeholder="1234" autocomplete="off"></label>' +
      '<button class="btn" type="submit" id="pod-btn">Show proof of delivery</button></form>' +
      (error ? '<p class="pod-error" role="alert">' + esc(error) + '</p>' : '');
    var f = document.getElementById('pod-form');
    var ph = document.getElementById('pod-phone');
    var pb = document.getElementById('pod-btn');
    if (error) ph.focus();
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var code = ph.value.trim();
      if (!/^\d{4}$/.test(code)) { podForm('Enter exactly 4 digits.'); return; }
      setBusy(pb, true);
      request('POST', '/track/' + encodeURIComponent(current.trackingNumber) + '/verify', { phoneLast4: code })
        .then(function (d) {
          if (d && d.pod) showPod(d.pod);
          else body.innerHTML = '<p class="pod-note">Proof of delivery is not available for this shipment yet.</p>';
        })
        .catch(function (e) {
          podForm(e.status === 429 ? 'Too many attempts. Please try again later.'
            : (e.status && e.message && !/^HTTP /.test(e.message) ? e.message : 'Verification failed. Check the phone number and try again.'));
        });
    });
  }

  function showPod(p) {
    var h = '<div class="pod-facts">';
    if (p.deliveredAt) h += '<p><span class="cap">Delivered on</span>' + medium(p.deliveredAt) + '</p>';
    if (p.receivedBy) h += '<p><span class="cap">Received by</span>' + esc(p.receivedBy) + '</p>';
    if (p.deliveredBy) h += '<p><span class="cap">Delivered by</span>' + esc(p.deliveredBy) + '</p>';
    h += '</div>';
    if (p.photoUrl) h += '<img class="pod-img" src="' + esc(p.photoUrl) + '" alt="Proof of delivery photo">';
    if (p.signatureUrl) h += '<img class="pod-img pod-sig" src="' + esc(p.signatureUrl) + '" alt="Receiver\'s signature">';
    if (!p.photoUrl && !p.signatureUrl) h += '<p class="pod-note">No delivery photo was uploaded for this shipment.</p>';
    document.getElementById('pod-body').innerHTML = h;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    track(input.value);
  });

  // ?q=<number> opens straight to a result (links from the home page box, SMS, e-mails).
  var q = new URLSearchParams(location.search).get('q');
  if (q) { input.value = q; track(q); }
})();
