#!/usr/bin/env python3
"""Generates the static pages of the Amazing Logistics site.

Shared header, footer and contact details live here once, so every page stays
consistent. Edit the content below, then run:

    python3 tools/build.py

The generated .html files are committed, so the site can be served as-is.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMPANY = "Amazing Logistics"
PHONE = "+91-9371009372"
PHONE_TEL = "+919371009372"
EMAIL = "ashwin@amazinglpl.com"
HEAD_OFFICE = "16/17, Pavitra Enclave, Opp. Ladkat Petrol Pump, Somwar Peth, Pune 411011, Maharashtra"
WAREHOUSE = "Opp. Sangam Dhaba, Behind Hans Travels Parking No. 3, Sangamwadi, Pune 411001, Maharashtra"
FACEBOOK = "https://www.facebook.com/amazinglpl/"
LINKEDIN = "https://in.linkedin.com/company/amazing-logistics"

SERVICES = [
    {
        "file": "service-details-1.html", "name": "Courier", "icon": "box",
        "short": "Fast, secure parcel and document delivery for businesses and individuals across India.",
        "lead": "Our courier service is built for businesses and individuals across India, backed by two decades of experience and real-time tracking.",
        "body": [
            "Whether it is a single document or a consignment of IT equipment, our courier network moves it quickly and safely to its destination. With a track record of nearly two decades, we know what it takes to deliver on time, every time.",
            "Our network and technology give you continuous visibility of your items from pickup to proof of delivery, so you always know where your shipment is.",
        ],
        "features": ["Door-to-door pickup and delivery", "Real-time shipment tracking", "Domestic and international parcels", "Secure handling for IT assets", "Proof of delivery", "Business accounts and bulk shipping"],
    },
    {
        "file": "service-details-2.html", "name": "Air Freight", "icon": "plane",
        "short": "Direct and consolidated air freight through a network of airlines and airports across India.",
        "lead": "Through our network of airlines and airports across India, we offer direct and consolidated air freight at competitive prices.",
        "body": [
            "When time matters, air freight gets your goods there fastest. We work with airlines and airport partners across India to move your cargo on the right flight, whether as a direct shipment or consolidated with others to reduce cost.",
            "Every shipment is planned around the size and type of your cargo, with careful packing for sensitive and high-value IT equipment.",
        ],
        "features": ["Direct and consolidated options", "Shipments customised by cargo size and type", "Airline and airport network across India", "Competitive pricing", "Packing for sensitive and high-value goods", "Airport-to-door delivery"],
    },
    {
        "file": "service-details-3.html", "name": "Cargo Express", "icon": "bolt",
        "short": "Our fastest option for urgent deliveries within India, with real-time visibility.",
        "lead": "Cargo Express is our fastest option for urgent deliveries within India, with tracking that gives you real-time visibility.",
        "body": [
            "Some shipments cannot wait. Cargo Express prioritises your consignment at every stage, from pickup and line-haul to last-mile delivery, so urgent goods arrive as fast as possible.",
            "Our tracking systems keep you informed in real time, and our team stays on hand to resolve anything that comes up in transit.",
        ],
        "features": ["Priority handling end-to-end", "Time-bound delivery within India", "Real-time tracking", "Dedicated vehicle options", "Same-city and inter-city express", "Single point of contact"],
    },
    {
        "file": "service-details-4.html", "name": "Logistics", "icon": "truck",
        "short": "End-to-end IT asset logistics: transportation, warehousing, distribution and supply chain optimization.",
        "lead": "End-to-end IT asset logistics, covering transportation, warehousing, distribution and supply chain optimization, forward and reverse.",
        "body": [
            "IT asset logistics is where we started and what we know best. From bulk rollouts of laptops and desktops to the movement of servers and networking equipment, we plan, pack, move and deliver your technology safely.",
            "Our 3PL and warehousing services let you store, stage and distribute assets from Pune, while forward and reverse logistics keep equipment flowing to and from your users. Detailed MIS reports give you full visibility of every movement.",
        ],
        "features": ["IT asset logistics, forward and reverse", "Transportation with a dedicated fleet", "Warehousing and 3PL in Pune", "Distribution to multiple locations", "Supply chain optimization", "Detailed MIS reports"],
    },
]

ICONS = {
    "box": '<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>',
    "plane": '<path d="M10.5 13.5L3 11l1.5-1.5 8 1L17 6c1-1 3-1.5 3.5-1s0 2.5-1 3.5l-4.5 4.5 1 8L14.5 22 12 14.5z"/>',
    "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "truck": '<path d="M3 7h13v10H3zM16 10h4l1 3v4h-5z"/><circle cx="7" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>',
    "shield": '<path d="M12 2l8 4v6c0 5-3.4 9.4-8 10-4.6-.6-8-5-8-10V6l8-4z"/><path d="M9 12l2 2 4-4"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 7v5l3 2"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 010 20M12 2a15 15 0 000 20"/>',
    "chart": '<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>',
    "warehouse": '<path d="M3 10l9-6 9 6v10H3z"/><path d="M8 20v-6h8v6"/>',
    "swap": '<path d="M4 12a8 8 0 0114-5.3L20 9M20 4v5h-5M20 12a8 8 0 01-14 5.3L4 15M4 20v-5h5"/>',
    "phone": '<path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1.9.4 1.8.7 2.7a2 2 0 01-.5 2.1L8 9.8a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.7.7a2 2 0 011.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 017.8-1"/>',
    "pin": '<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/>',
}


def icon(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def header(active):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'

    sub = "".join(f'<a href="{s["file"]}">{s["name"]}</a>' for s in SERVICES)
    svc_cur = ' aria-current="page"' if active == "services" else ""
    return f"""
  <a class="skip" href="#main">Skip to content</a>
  <div class="topbar">
    <div class="container topbar-inner">
      <span>{icon("pin")} Somwar Peth, Pune, Maharashtra</span>
      <span><a href="tel:{PHONE_TEL}">{icon("phone")} {PHONE}</a><a href="mailto:{EMAIL}">{icon("mail")} {EMAIL}</a></span>
    </div>
  </div>
  <header class="site-header">
    <div class="container nav">
      <a class="brand" href="index.html" aria-label="{COMPANY} home">
        <img src="assets/logo.png" alt="" width="40" height="40">
        <span>Amazing<b>Logistics</b></span>
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav-menu" aria-label="Menu">
        <span></span><span></span><span></span>
      </button>
      <nav id="nav-menu" class="nav-menu" aria-label="Main">
        {link("index.html", "Home", "home")}
        {link("about.html", "About Us", "about")}
        <div class="dropdown">
          <a href="services.html"{svc_cur}>Services</a>
          <button class="dd-toggle" aria-expanded="false" aria-label="Show services">▾</button>
          <div class="dd-menu">{sub}</div>
        </div>
        {link("track.html", "Track Shipment", "track")}
        {link("gallery.html", "Gallery", "gallery")}
        {link("contact.html", "Contact", "contact")}
        <a href="contact.html#enquiry" class="btn btn-sm">Get a Quote</a>
      </nav>
    </div>
  </header>"""


def footer():
    svc = "".join(f'<a href="{s["file"]}">{s["name"]}</a>' for s in SERVICES)
    return f"""
  <footer class="footer">
    <div class="container footer-grid">
      <div>
        <a class="brand brand-light" href="index.html"><img src="assets/logo.png" alt="" width="36" height="36"><span>Amazing<b>Logistics</b></span></a>
        <p>Headquartered in Pune, Maharashtra, with a 20-year legacy in IT asset logistics: transportation, warehousing, distribution and supply chain optimization.</p>
        <div class="social">
          <a href="{FACEBOOK}" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M14 8h3V4h-3a4 4 0 00-4 4v2H8v4h2v8h4v-8h3l1-4h-4V8z"/></svg></a>
          <a href="{LINKEDIN}" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24"><path d="M4 9h4v12H4zM6 3a2 2 0 110 4 2 2 0 010-4zM10 9h4v2c.6-1.1 2-2.3 4-2.3 3.5 0 4 2.3 4 5.3v7h-4v-6c0-1.5 0-3.3-2-3.3s-2.3 1.6-2.3 3.2V21h-4z"/></svg></a>
        </div>
      </div>
      <div>
        <h4>Quick Links</h4>
        <a href="index.html">Home</a><a href="about.html">About Us</a><a href="services.html">Services</a><a href="track.html">Track Shipment</a><a href="gallery.html">Gallery</a><a href="contact.html">Contact</a>
      </div>
      <div>
        <h4>Services</h4>{svc}
      </div>
      <div>
        <h4>Contact</h4>
        <p class="f-addr">{HEAD_OFFICE}</p>
        <a href="tel:{PHONE_TEL}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="container copy">© <span class="year">2026</span> {COMPANY}. All rights reserved.</div>
  </footer>
  <a href="#top" class="to-top" aria-label="Back to top">↑</a>"""


def page(filename, title, description, active, main, scripts=""):
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#d61f45">
  <link rel="icon" type="image/x-icon" href="assets/favicon.ico" sizes="16x16 32x32 48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="192x192" href="assets/logo.png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
</head>
<body id="top">{header(active)}
  <main id="main">
{main}
  </main>{footer()}
  <script src="script.js"></script>{scripts}
</body>
</html>
"""
    (ROOT / filename).write_text(html)


def page_hero(title, crumb, sub=""):
    sub_html = f"<p>{sub}</p>" if sub else ""
    return f"""    <section class="page-hero">
      <div class="container">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> {crumb}</nav>
        <h1>{title}</h1>
        {sub_html}
      </div>
    </section>"""


def service_cards():
    return "\n".join(
        f"""          <a class="card reveal" href="{s['file']}">
            <div class="icon">{icon(s['icon'])}</div>
            <h3>{s['name']}</h3>
            <p>{s['short']}</p>
            <span class="more">Read more →</span>
          </a>"""
        for s in SERVICES
    )


CTA = f"""    <section class="band">
      <div class="container band-inner reveal">
        <div>
          <h2>Need to move IT assets or cargo?</h2>
          <p>Call us on <a href="tel:{PHONE_TEL}">{PHONE}</a> or send an enquiry and we'll get back to you.</p>
        </div>
        <a href="contact.html#enquiry" class="btn btn-light">Get a Quote</a>
      </div>
    </section>"""

WHY = [
    ("shield", "Reliable & Secure", "Careful packing and handling, with a documented chain of custody for every consignment."),
    ("clock", "On-Time Delivery", "Planned routes and priority options so your shipments arrive when promised."),
    ("globe", "Nationwide Reach", "Our partner network lets us deliver across India, plus international parcels."),
    ("chart", "Real-Time Tracking & MIS", "Live tracking for forward and reverse shipments and detailed MIS reports."),
]


def why_grid():
    return "\n".join(
        f'          <li class="reveal">{icon(i, "ico big")}<h3>{t}</h3><p>{d}</p></li>' for i, t, d in WHY
    )


# ---------------------------------------------------------------- Home
page("index.html",
     "Amazing Logistics | IT Asset Logistics, Courier & Cargo in Pune",
     "Amazing Logistics: premium logistics company headquartered in Pune, Maharashtra, with a 20-year legacy in IT asset logistics, courier, air freight, cargo express and warehousing.",
     "home", f"""    <section class="hero">
      <div class="container hero-grid">
        <div class="hero-copy reveal">
          <p class="eyebrow">Premium Logistics · Pune, Maharashtra</p>
          <h1>Your trusted partner in <span class="accent">IT asset logistics.</span></h1>
          <p class="lead">Headquartered in Pune, Maharashtra, Amazing Logistics has an illustrious 20-year legacy as a leader in IT asset logistics. Our services span transportation, warehousing, distribution and supply chain optimization, with swift, secure parcel delivery both domestic and international.</p>
          <div class="hero-cta">
            <a href="contact.html#enquiry" class="btn">Get a Quote</a>
            <a href="services.html" class="btn btn-ghost">Our Services</a>
          </div>
          <form class="quick-track" action="track.html" method="get" role="search">
            <label for="qt">Track your shipment</label>
            <div><input id="qt" name="q" required placeholder="AWB… / SHP-…" autocomplete="off"><button class="btn" type="submit">Track</button></div>
          </form>
          <ul class="trust">
            <li>{icon("shield")}Secure &amp; reliable</li>
            <li>{icon("clock")}On-time delivery</li>
            <li>{icon("chart")}Real-time tracking</li>
          </ul>
        </div>
        <div class="hero-art reveal" aria-hidden="true">
          <img src="assets/hero.svg" alt="" width="480" height="400">
        </div>
      </div>
    </section>

    <section class="stats" aria-label="Highlights">
      <div class="container stats-grid">
        <div class="stat reveal"><strong data-count="20">20</strong><b>+</b><span>Years of experience</span></div>
        <div class="stat reveal"><strong>2001</strong><span>Established</span></div>
        <div class="stat reveal"><strong>Pan-India</strong><span>Delivery through partners</span></div>
        <div class="stat reveal"><strong>24×7</strong><span>Shipment tracking</span></div>
      </div>
    </section>

    <section class="section">
      <div class="container about-grid">
        <div class="reveal">
          <p class="eyebrow">About Us</p>
          <h2>Fast, comprehensive IT asset mobility services</h2>
          <p>For two decades, Amazing Logistics has moved laptops, desktops, servers and networking equipment for businesses across India. Technology is valuable and sensitive, so we treat every consignment that way, from pickup to proof of delivery.</p>
          <p>Our mission is to lead the evolution of logistics in Maharashtra and, ultimately, across India.</p>
          <a href="about.html" class="link-arrow">More about us →</a>
        </div>
        <ul class="values reveal">
          <li><h3>Transportation</h3><p>A dedicated fleet for intra-city and inter-city movement.</p></li>
          <li><h3>Warehousing</h3><p>Secure storage, staging and 3PL services in Pune.</p></li>
          <li><h3>Distribution</h3><p>Multi-location rollouts to offices and employees.</p></li>
          <li><h3>Supply Chain</h3><p>Optimization of routes, flows and inventory.</p></li>
        </ul>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">What We Do</p>
          <h2>Our Services</h2>
          <p>Secure and reliable logistics for every kind of shipment.</p>
        </div>
        <div class="cards cards-4">
{service_cards()}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Why Choose Us</p>
          <h2>Why businesses trust Amazing Logistics</h2>
        </div>
        <ul class="why">
{why_grid()}
        </ul>
      </div>
    </section>

{CTA}""")

# ---------------------------------------------------------------- About
page("about.html",
     "About Us | Amazing Logistics",
     "Amazing Logistics: fast, comprehensive IT asset mobility services from Pune, Maharashtra since 2001.",
     "about", f"""{page_hero("About Us", "About Us", "Fast, comprehensive IT asset mobility services")}

    <section class="section">
      <div class="container about-grid">
        <div class="reveal">
          <p class="eyebrow">Who We Are</p>
          <h2>A 20-year legacy in IT asset logistics</h2>
          <p>Established in 2001 and headquartered in Pune, Maharashtra, Amazing Logistics is a premium logistics company and a leader in IT asset logistics. Our services encompass transportation, warehousing, distribution and supply chain optimization.</p>
          <p>We are known for reliability. Through our partner network we reach destinations across India, and our real-time tracking covers both forward and reverse logistics, so our clients always know where their assets are.</p>
          <p>Every client receives detailed MIS reports, giving full visibility of shipments, timelines and deliveries.</p>
        </div>
        <div class="about-art reveal" aria-hidden="true"><img src="assets/hero.svg" alt="" width="480" height="400"></div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container mv">
        <article class="mv-card reveal">
          {icon("globe", "ico big")}
          <h3>Our Mission</h3>
          <p>To lead the evolution of logistics in Maharashtra and, ultimately, across India, by delivering secure, reliable and transparent services.</p>
        </article>
        <article class="mv-card reveal">
          {icon("shield", "ico big")}
          <h3>Our Promise</h3>
          <p>To handle every asset as if it were our own: packed with care, tracked in real time and delivered on schedule.</p>
        </article>
        <article class="mv-card reveal">
          {icon("swap", "ico big")}
          <h3>Forward &amp; Reverse</h3>
          <p>From rollouts to returns, we manage the full lifecycle of IT asset movement with real-time visibility.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Why Choose Us</p>
          <h2>What sets us apart</h2>
        </div>
        <ul class="why">
{why_grid()}
        </ul>
      </div>
    </section>

{CTA}""")

# ---------------------------------------------------------------- Services
page("services.html",
     "Services | Amazing Logistics",
     "Courier, air freight, cargo express and IT asset logistics services from Amazing Logistics, Pune.",
     "services", f"""{page_hero("Our Services", "Services", "We are international cargo services: secure, reliable and on time.")}

    <section class="section">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">What We Offer</p>
          <h2>Secure &amp; reliable logistics solutions</h2>
          <p>From a single parcel to a full IT rollout, choose the service that fits your shipment.</p>
        </div>
        <div class="cards cards-4">
{service_cards()}
        </div>
      </div>
    </section>

    <section class="section section-alt">
      <div class="container">
        <div class="section-head reveal">
          <p class="eyebrow">Also Available</p>
          <h2>Value-added services</h2>
        </div>
        <ul class="why">
          <li class="reveal">{icon("warehouse", "ico big")}<h3>Warehousing &amp; 3PL</h3><p>Secure storage, staging and inventory management at our Sangamwadi warehouse.</p></li>
          <li class="reveal">{icon("swap", "ico big")}<h3>Reverse Logistics</h3><p>Collection and return of IT assets from employees and branch offices.</p></li>
          <li class="reveal">{icon("truck", "ico big")}<h3>Distribution</h3><p>Planned multi-location deliveries and rollouts across India.</p></li>
          <li class="reveal">{icon("chart", "ico big")}<h3>MIS Reporting</h3><p>Detailed reports on every shipment for complete transparency.</p></li>
        </ul>
      </div>
    </section>

{CTA}""")

# ---------------------------------------------------------------- Service details
for s in SERVICES:
    current = ' aria-current="page"'
    others = "".join(
        f'<a href="{o["file"]}"{current if o is s else ""}>{o["name"]} <span>→</span></a>'
        for o in SERVICES
    )
    body = "\n".join(f"          <p>{p}</p>" for p in s["body"])
    feats = "".join(f"<li>{icon('shield')}{f}</li>" for f in s["features"])
    page(s["file"],
         f"{s['name']} | Amazing Logistics",
         s["lead"],
         "services", f"""{page_hero(s["name"], f'<a href="services.html">Services</a> <span>/</span> {s["name"]}', "Secure &amp; Reliable")}

    <section class="section">
      <div class="container detail-grid">
        <article class="detail reveal">
          <div class="detail-banner">{icon(s["icon"], "ico huge")}<span>{s["name"]}</span></div>
          <p class="lead">{s["lead"]}</p>
{body}
          <h3>What you get</h3>
          <ul class="features">{feats}</ul>
          <a href="contact.html#enquiry" class="btn">Request a Quote</a>
        </article>
        <aside class="sidebar reveal">
          <div class="side-box">
            <h3>All Services</h3>
            <nav class="side-links">{others}</nav>
          </div>
          <div class="side-box side-cta">
            <h3>Need help?</h3>
            <p>Talk to our team about your shipment.</p>
            <a href="tel:{PHONE_TEL}">{icon("phone")} {PHONE}</a>
            <a href="mailto:{EMAIL}">{icon("mail")} {EMAIL}</a>
          </div>
        </aside>
      </div>
    </section>""")

# ---------------------------------------------------------------- Gallery
GALLERY = [
    ("fleet", "Our fleet"), ("warehouse", "Warehouse, Sangamwadi"), ("packing", "IT asset packing"),
    ("loading", "Careful loading"), ("delivery", "On-site delivery"), ("team", "Our team"),
]
tiles = "\n".join(
    f"""          <figure class="g-item reveal">
            <button class="g-open" data-src="assets/gallery/{k}.svg" data-caption="{c}" aria-label="View {c}">
              <img src="assets/gallery/{k}.svg" alt="{c}" loading="lazy" width="600" height="420">
            </button>
            <figcaption>{c}</figcaption>
          </figure>"""
    for k, c in GALLERY
)
page("gallery.html",
     "Gallery | Amazing Logistics",
     "Some shots of our activity at Amazing Logistics, Pune.",
     "gallery", f"""{page_hero("Our Gallery", "Gallery", "Some shots of our activity")}

    <section class="section">
      <div class="container">
        <div class="gallery">
{tiles}
        </div>
      </div>
    </section>

    <div class="lightbox" hidden role="dialog" aria-modal="true" aria-label="Image viewer">
      <button class="lb-close" aria-label="Close">×</button>
      <button class="lb-prev" aria-label="Previous">‹</button>
      <figure><img alt=""><figcaption></figcaption></figure>
      <button class="lb-next" aria-label="Next">›</button>
    </div>""")

# ---------------------------------------------------------------- Contact
opts = "".join(f"<option>{s['name']}</option>" for s in SERVICES) + "<option>Warehousing / 3PL</option><option>Other</option>"
page("contact.html",
     "Contact Us | Amazing Logistics",
     "Get in touch with Amazing Logistics, Pune. Head office in Somwar Peth, warehouse in Sangamwadi.",
     "contact", f"""{page_hero("Contact Us", "Contact", "Get in touch with us")}

    <section class="section">
      <div class="container">
        <div class="info-cards">
          <div class="info reveal">{icon("pin", "ico big")}<h3>Pune Head Office</h3><p>{HEAD_OFFICE}</p></div>
          <div class="info reveal">{icon("warehouse", "ico big")}<h3>Warehouse</h3><p>{WAREHOUSE}</p></div>
          <div class="info reveal">{icon("phone", "ico big")}<h3>Call Us</h3><p><a href="tel:{PHONE_TEL}">{PHONE}</a></p></div>
          <div class="info reveal">{icon("mail", "ico big")}<h3>Email Us</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="enquiry">
      <div class="container contact-grid">
        <div class="reveal">
          <p class="eyebrow">Send an Enquiry</p>
          <h2>Let's talk about your shipment</h2>
          <p>Fill in the form and our team will get back to you. For urgent requests, call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
          <div class="map">
            <iframe title="Map: Amazing Logistics head office, Somwar Peth, Pune" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
              src="https://maps.google.com/maps?q=Pavitra%20Enclave%2C%20Somwar%20Peth%2C%20Pune%20411011&amp;z=15&amp;output=embed"></iframe>
          </div>
          <p class="map-links"><a href="https://www.google.com/maps/search/?api=1&amp;query=Pavitra%20Enclave%2C%20Somwar%20Peth%2C%20Pune%20411011" target="_blank" rel="noopener">{icon("pin")} Head office in Google Maps</a>
          <a href="https://www.google.com/maps/search/?api=1&amp;query=Sangam%20Dhaba%2C%20Sangamwadi%2C%20Pune%20411001" target="_blank" rel="noopener">{icon("pin")} Warehouse in Google Maps</a></p>
        </div>
        <form class="form reveal" id="quote-form" novalidate data-to="{EMAIL}">
          <div class="row">
            <label>Name *<input name="name" required autocomplete="name"></label>
            <label>Company<input name="company" autocomplete="organization"></label>
          </div>
          <div class="row">
            <label>Email *<input name="email" type="email" required autocomplete="email"></label>
            <label>Phone *<input name="phone" type="tel" required autocomplete="tel" inputmode="tel"></label>
          </div>
          <label>Service<select name="service">{opts}</select></label>
          <div class="row">
            <label>From (city)<input name="from"></label>
            <label>To (city)<input name="to"></label>
          </div>
          <label>Message<textarea name="message" rows="4" placeholder="What are you shipping, and when?"></textarea></label>
          <button class="btn" type="submit">Send Enquiry</button>
          <p class="form-note" role="status" aria-live="polite"></p>
        </form>
      </div>
    </section>""")

# ---------------------------------------------------------------- Track shipment
# Same page as the courier web app's public "Track Shipment" (features/public/track-shipment.ts):
# GET {API}/track/{number}, and for delivered shipments POST {API}/track/{number}/verify {phoneLast4}.
TRACK_API = "https://courier.dev.occplsoftech.com/api/v1"
page("track.html",
     "Track Shipment | Amazing Logistics",
     "Track your Amazing Logistics shipment with its AWB (tracking number) or shipment number.",
     "track", f"""{page_hero("Track Shipment", "Track Shipment", "Real-time status of your consignment")}

    <section class="section section-alt">
      <div class="container">
        <div class="track-card" id="track-app" data-api="{TRACK_API}">
          <h2>Track Shipment</h2>
          <p class="track-intro">Enter your AWB (Tracking No.) or Shipment No. to see its current status.</p>
          <form class="track-row" id="track-form" novalidate>
            <label class="track-field">AWB / Shipment No.
              <input name="q" id="track-q" required placeholder="AWB… / SHP-…" autocomplete="off" spellcheck="false">
            </label>
            <button class="btn" type="submit" id="track-btn">{icon("search")}<span>Track</span></button>
          </form>
          <p class="track-empty" id="track-empty" hidden></p>
          <section class="track-result" id="track-result" hidden aria-live="polite"></section>
        </div>
        <p class="track-help">Can't find your shipment? Call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      </div>
    </section>""", scripts='\n  <script src="track.js"></script>')

print("Built:", ", ".join(sorted(p.name for p in ROOT.glob("*.html"))))
