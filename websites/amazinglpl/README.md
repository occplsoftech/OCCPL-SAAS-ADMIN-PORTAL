# Amazing Logistics website (amazinglpl.com redesign)

A static, dependency-free one-page site: `index.html`, `styles.css`, `script.js`, `assets/`.

## Preview locally

```bash
cd websites/amazinglpl && python3 -m http.server 8080
```

Then open http://localhost:8080.

## Before going live

The live amazinglpl.com could not be read when this was built (its domain did not resolve from
the build environment), so the content is based on the company's public description: a Pune,
Maharashtra logistics company with a 20-year legacy in IT asset logistics, covering transportation,
warehousing, distribution and supply chain optimization.

Replace these placeholders with the real details:

- Contact block in `index.html` (search for `TODO`): address, phone, hours.
- Email `info@amazinglpl.com` in `index.html` and `script.js` (`TO`): confirm the real inbox.
- Logo: `assets/logo.svg` and `assets/favicon.svg` are new placeholder marks; swap in the brand logo.
- Industries list and service wording: check against what the company actually offers.

## Quote form

The form validates and opens the visitor's email client with the enquiry pre-filled (no backend
needed). To post to an API instead, replace the `mailto` block at the end of `script.js` with a
`fetch()` call.

## Deploy

Any static host works (Nginx, Caddy, S3 + CloudFront, Netlify, GitHub Pages). Copy this folder to
the web root.
