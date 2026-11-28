# Amazing Logistics website (amazinglpl.com rebuild)

A static, dependency-free website with the same pages as the live amazinglpl.com:

| Page | File |
|---|---|
| Home | `index.html` |
| About Us | `about.html` |
| Services | `services.html` |
| Courier | `service-details-1.html` |
| Air Freight | `service-details-2.html` |
| Cargo Express | `service-details-3.html` |
| Logistics | `service-details-4.html` |
| Gallery | `gallery.html` |
| Contact | `contact.html` |
| Track Shipment | `track.html` (new, same as the courier web app's tracking page) |

The file names match the live site, so existing links and search results keep working.

## Editing content

Header, footer, contact details and all page text live in `tools/build.py`. Edit it, then
regenerate the pages:

```bash
python3 tools/build.py
```

Styles are in `styles.css`, behaviour in `script.js`.

## Preview locally

```bash
python3 -m http.server 8080
```

Run it from this folder, then open http://localhost:8080.

## What works

- Navigation on every page, with a Services dropdown (hover on desktop, tap on mobile).
- Mobile menu (closes with Escape).
- Click-to-call and click-to-email links for the real phone number and email.
- Gallery lightbox: click to enlarge, arrows/keyboard to browse, Escape to close.
- Enquiry form: checks name, email and phone, then opens the visitor's email app with the enquiry
  filled in, addressed to the email in `data-to`. To send it to a server instead, replace the
  `mailto` block at the end of `script.js` with a `fetch()` call.
- Google Maps embed of the head office, plus links to both addresses in Google Maps.
- Back-to-top button, scroll animations (switched off for reduced-motion users).

## Before going live

- **Gallery photos:** `assets/gallery/*.svg` are illustrated placeholders. Put the real photos in
  `assets/gallery/` and update the `GALLERY` list in `tools/build.py`.
- **Wording:** the page text was rebuilt from search-engine summaries of the live site (the site
  itself could not be loaded from the build environment). Check it against the original.

## Logo

`assets/logo.png`, `favicon.ico`, `favicon-32.png` and `apple-touch-icon.png` are the same files as the OCCPL web
apps (`frontend/admin-portal/public/`).

## Track Shipment

`track.html` + `track.js` work like the courier web app's public tracking page: AWB or shipment number, status badge,
shipment facts, latest update, timeline, and for delivered shipments proof of delivery after the receiver's last 4
phone digits. It calls the courier backend's public API from the visitor's browser:

- `GET  https://courier.dev.occplsoftech.com/api/v1/track/{number}`
- `POST https://courier.dev.occplsoftech.com/api/v1/track/{number}/verify` with `{"phoneLast4": "1234"}`

The API address is `TRACK_API` in `tools/build.py` (change it for production and rebuild).
The backend only answers browsers from allowed sites, so the website's address must be in its CORS list:
`WEBSITE_ORIGINS` in the VPS `.env` (default `https://amazinglpl.com,https://www.amazinglpl.com`), see
`infra/vps/RUNBOOK.md` section 7a. Links like `track.html?q=AWB123` open straight to a result.

## Deploy

Any static host works (Nginx, Caddy, S3 + CloudFront, Netlify, GitHub Pages). Copy this folder,
except `tools/`, to the web root.
