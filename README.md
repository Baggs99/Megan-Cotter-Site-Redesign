# Megan Cotter for RI — District 39 Campaign Site

A static campaign website for Rhode Island State Representative Megan Cotter (District 39 — Exeter, Hopkinton, Richmond). Built with plain HTML, CSS, and vanilla JS. No frameworks, no build step.

## Pages

| File | Purpose |
| --- | --- |
| `index.html` | Homepage. **All CSS and JS are inline** in this file, per spec. |
| `meet-megan.html` | Bio, values, and a service timeline. |
| `issues.html` | Detailed issue positions (anchored from the homepage issue tiles). |
| `get-involved.html` | Volunteer sign-up form + ways to help. |
| `vote.html` | Key dates and how-to-vote info. |
| `community.html` | Event gallery, upcoming events, recent coverage. |
| `styles.css` | Shared design system for the subpages (mirrors the homepage tokens). |
| `site.js` | Shared nav / scroll-reveal / form behavior for the subpages. |

## Design system

- **Forest green** `#1a4a2e` (primary) · **Cream** `#f5f0e8` (background) · **Gold** `#c8a84b` (accent)
- **Playfair Display** (headings) + **Source Sans 3** (body) via Google Fonts
- Mobile-first, responsive, with scroll-reveal animations and a sticky blur nav

## Run locally

From this folder:

```bash
python -m http.server 8000
```

Then open http://localhost:8000. Or use the VS Code **Live Server** extension and "Open with Live Server" on `index.html`.

## Notes / placeholders

- Hero and section imagery use inline SVG gradients as placeholders — swap in real photography when available.
- The **Donate** buttons point to `https://secure.actblue.com/` — replace with the real ActBlue page.
- Endorsement logos, news items, dates, and events are placeholder content.
- Forms validate on the front end only and do not submit anywhere yet.
