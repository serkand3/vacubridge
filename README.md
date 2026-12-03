# VacuBridge website

Static site for vacubridge.com (English at `/`, Turkish at `/tr/`), served by Cloudflare Workers static assets.

- `public/` – the live site files
- `tools/build.py` – regenerates both language pages (writes to `site/`; copy the result into `public/`)
- `tools/render_model.py` – draws the machine illustrations
