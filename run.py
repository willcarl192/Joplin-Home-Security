from build import ROOT, BASE_URL, SERVICES, AREAS, write
from pages_home import render_home
from pages_services import render_all_services
from pages_areas import render_all_areas
from pages_about_contact import render_about, render_contact

render_home()
render_all_services()
render_all_areas()
render_about()
render_contact()

# ---------------------------------------------------------------------------
# sitemap.xml
# ---------------------------------------------------------------------------
urls = ["/", "/services/", "/service-areas/", "/about/", "/contact/"]
urls += [f"/services/{s['slug']}/" for s in SERVICES]
urls += [f"/service-areas/{a['slug']}/" for a in AREAS]

sitemap_items = "\n".join(
    f"  <url>\n    <loc>{BASE_URL}{u}</loc>\n    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if u=='/' else '0.7'}</priority>\n  </url>"
    for u in urls
)
sitemap = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{sitemap_items}
</urlset>
'''
write("/sitemap.xml", sitemap)

# ---------------------------------------------------------------------------
# robots.txt
# ---------------------------------------------------------------------------
robots = f'''User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
'''
write("/robots.txt", robots)

# ---------------------------------------------------------------------------
# netlify.toml — clean URLs, security headers, cache rules
# ---------------------------------------------------------------------------
netlify_toml = '''[build]
  publish = "."

[[headers]]
  for = "/*"
  [headers.values]
    X-Frame-Options = "SAMEORIGIN"
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"

[[headers]]
  for = "/css/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"

[[headers]]
  for = "/js/*"
  [headers.values]
    Cache-Control = "public, max-age=31536000, immutable"

[[redirects]]
  from = "/index.html"
  to = "/"
  status = 301
'''
write("/netlify.toml", netlify_toml)

print("\nAll pages generated.")
