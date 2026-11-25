# Health Map.ai — Odoo.sh deployment

Repository: <https://github.com/minimaccars/health-map-odoo> (private)

Embeds the live map at <https://healthmap-ai-eight.vercel.app/> in the Odoo website.

![Embedded map preview](docs/embed-preview.png)

Verified 2026-11-25 in headless Chrome: the Vercel site loads inside an iframe,
renders the Kerala map, and logs no console errors.

## What is in this folder

```
health_map_ai/
├── __manifest__.py                 # depends on "website"
├── __init__.py
├── controllers/main.py             # public route /health-map
├── views/health_map_templates.xml  # full-screen iframe page (no header/footer)
└── data/website_menu.xml           # top-level "Health Map" website menu entry
```

Result: a public page at **`https://<your-db>.odoo.sh/health-map`** that shows the map
full-screen, plus a **Health Map** item in the website menu.

The live Vercel site sends no `X-Frame-Options` and no `Content-Security-Policy:
frame-ancestors`, so it can be framed. (Checked 2026-11-25.)

## Odoo.sh deployment

1. Sign in at <https://www.odoo.sh> and create a project from this GitHub
   repository (`minimaccars/health-map-odoo`), branch `production`.
   Odoo.sh installs its GitHub app on the repository and builds the branch.
2. If the project already exists, push this repository's `production` branch
   (or copy the `health_map_ai` folder into the existing project repository).
3. In Odoo: **Apps → Update Apps List → search "Health Map.ai" → Install**.
4. Open `https://<your-db>.odoo.sh/health-map`.
5. The menu entry is top-level with sequence 25. Move it in
   **Website → Site → Menus** if needed.

No Python packages, no API keys, no data migration.

## No-code alternative (Website builder only)

If you prefer not to install a module:

1. **Website → Site → Pages → New Page**, title `Health Map`, URL `health-map`.
2. Add a **Building Block → Structure → Embed Code** (or an HTML block).
3. Paste the contents of `snippet.html`.
4. Save. Hide the header/footer for that page in the page properties if you want
   it truly full-screen.

## Notes

- The map is third-party hosted (Vercel). If that URL changes, update
  `HEALTH_MAP_URL` in `controllers/main.py` (or the snippet).
- Geolocation inside the iframe requires the `allow="geolocation"` attribute
  (already set) **and** the browser's permission prompt.
- Odoo's own `X-Frame-Options` does not affect embedding an external site.
- If the page shows the Odoo header, the active theme may ignore `no_header`;
  the template also hides it with CSS. Adjust `body:has(...)` rules if your
  theme uses different header IDs.
