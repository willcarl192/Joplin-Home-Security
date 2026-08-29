#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Static site generator for Joplin Home Security.
Produces production-ready static HTML into /home/claude/site/
"""
import os, json, re

ROOT = "/home/claude/site"
BASE_URL = "https://www.joplinhomesecurity.com"

# ---------------------------------------------------------------------------
# ICONS (inline SVG, currentColor, no external requests)
# ---------------------------------------------------------------------------
ICON = {
"phone": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.362 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.338 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
"shield": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
"check": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>',
"camera": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>',
"bell": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>',
"lock": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>',
"wifi": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.55a11 11 0 0 1 14.08 0"/><path d="M1.42 9a16 16 0 0 1 21.16 0"/><path d="M8.53 16.11a6 6 0 0 1 6.95 0"/><line x1="12" y1="20" x2="12.01" y2="20"/></svg>',
"upgrade": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="M5 12l7-7 7 7"/></svg>',
"pin": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
"clock": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
"mail": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v16H4z"/><path d="M22 6l-10 7L2 6"/></svg>',
"menu": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>',
"doc": '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg>',
"arrow": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
}

BRAND_MARK = '''<svg class="brand-mark" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<path d="M20 3 L35 9 V19 C35 28 28.5 34.5 20 37 C11.5 34.5 5 28 5 19 V9 Z" fill="#1E3049" stroke="#D9A441" stroke-width="1.6"/>
<path d="M13.5 20.5 L17.5 24.5 L26.5 15" stroke="#D9A441" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

# Hero "coverage schematic" — signature illustration: stylized house with labeled security zones
HERO_SCHEMATIC = '''<svg class="hero-schematic" viewBox="0 0 480 420" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diagram of a home showing security camera, door sensor, motion sensor, and smart lock coverage zones">
  <defs>
    <pattern id="scan" width="14" height="14" patternUnits="userSpaceOnUse">
      <path d="M0 14 L14 0" stroke="#2C3D53" stroke-width="1"/>
    </pattern>
  </defs>
  <rect x="10" y="10" width="460" height="400" rx="10" fill="none" stroke="#2C3D53" stroke-width="1.5" stroke-dasharray="2 6"/>
  <!-- house -->
  <path d="M120 220 L240 130 L360 220 V340 H120 Z" fill="#1E3049" stroke="#3A4E68" stroke-width="2"/>
  <path d="M100 232 L240 122 L380 232" fill="none" stroke="#D9A441" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="160" y="255" width="55" height="85" fill="#152232" stroke="#D9A441" stroke-width="2"/>
  <rect x="255" y="250" width="45" height="45" fill="#0F1620" stroke="#3A4E68" stroke-width="2"/>
  <rect x="255" y="250" width="45" height="45" fill="url(#scan)" opacity="0.5"/>
  <!-- camera node -->
  <circle cx="365" cy="150" r="7" fill="#D9A441"/>
  <path d="M365 150 L365 100" stroke="#D9A441" stroke-width="1.5" stroke-dasharray="3 4"/>
  <path d="M340 190 L365 150 L400 200" fill="#D9A441" opacity="0.12"/>
  <text x="378" y="98" fill="#D9A441" font-family="IBM Plex Mono, monospace" font-size="11">CAMERA</text>
  <!-- door sensor -->
  <circle cx="188" cy="255" r="6" fill="#D9A441"/>
  <text x="60" y="255" fill="#C7D0DA" font-family="IBM Plex Mono, monospace" font-size="11">DOOR SENSOR</text>
  <line x1="130" y1="255" x2="180" y2="255" stroke="#3A4E68" stroke-width="1" stroke-dasharray="2 4"/>
  <!-- motion sensor -->
  <circle cx="277" cy="272" r="5" fill="#D9A441"/>
  <text x="300" y="330" fill="#C7D0DA" font-family="IBM Plex Mono, monospace" font-size="11">MOTION ZONE</text>
  <line x1="295" y1="326" x2="280" y2="278" stroke="#3A4E68" stroke-width="1" stroke-dasharray="2 4"/>
  <!-- smart lock -->
  <circle cx="188" cy="290" r="4" fill="#D9A441"/>
  <text x="60" y="300" fill="#C7D0DA" font-family="IBM Plex Mono, monospace" font-size="11">SMART LOCK</text>
  <line x1="130" y1="296" x2="182" y2="290" stroke="#3A4E68" stroke-width="1" stroke-dasharray="2 4"/>
  <circle cx="240" cy="132" r="3" fill="#D9A441"/>
</svg>'''

def icon(name, cls=""):
    return ICON[name]

# ---------------------------------------------------------------------------
# NAV / SERVICES / AREAS DATA
# ---------------------------------------------------------------------------
SERVICES = [
    {"slug": "home-security-installation", "name": "Home Security Installation", "short": "Full-system design and installation for your home.", "icon": "shield"},
    {"slug": "security-camera-installation", "name": "Security Camera Installation", "short": "Indoor and outdoor camera coverage you can monitor remotely.", "icon": "camera"},
    {"slug": "alarm-system-installation", "name": "Alarm System Installation", "short": "Door, window, and motion sensors tied to a central alarm.", "icon": "bell"},
    {"slug": "smart-home-security", "name": "Smart Home Security", "short": "Connected locks, sensors, and app-based control.", "icon": "wifi"},
    {"slug": "home-security-upgrades", "name": "Home Security System Upgrades", "short": "Modernize or expand a system you already have.", "icon": "upgrade"},
    {"slug": "commercial-security-installation", "name": "Commercial Security Installation", "short": "Cameras, access control, and alarm systems for businesses.", "icon": "shield"},
]

AREAS = [
    {"slug": "joplin-mo", "name": "Joplin, MO"},
    {"slug": "webb-city-mo", "name": "Webb City, MO"},
    {"slug": "carl-junction-mo", "name": "Carl Junction, MO"},
    {"slug": "carthage-mo", "name": "Carthage, MO"},
    {"slug": "neosho-mo", "name": "Neosho, MO"},
]

def url_for(path):
    """path like '' , 'services/', 'services/home-security-installation/' """
    return "/" + path if path else "/"

# ---------------------------------------------------------------------------
# LAYOUT PIECES
# ---------------------------------------------------------------------------

def nav_dropdown_services():
    items = "".join(
        f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES
    )
    return f'''<li class="has-dropdown"><a href="/services/">Services</a>
      <div class="dropdown">{items}<a href="/services/">All Services</a></div>
    </li>'''

def nav_dropdown_areas():
    items = "".join(
        f'<a href="/service-areas/{a["slug"]}/">{a["name"]}</a>' for a in AREAS
    )
    return f'''<li class="has-dropdown"><a href="/service-areas/">Service Areas</a>
      <div class="dropdown">{items}<a href="/service-areas/">All Areas</a></div>
    </li>'''

def header():
    return f'''<header class="site-header">
    <div class="container">
      <a class="brand" href="/">
        {BRAND_MARK}
        <span>Joplin Home Security<span class="brand-sub">Installation &amp; Monitoring Setup</span></span>
      </a>
      <nav class="main-nav" aria-label="Primary">
        <ul>
          {nav_dropdown_services()}
          {nav_dropdown_areas()}
          <li><a href="/about/">About</a></li>
          <li><a href="/contact/">Contact</a></li>
        </ul>
      </nav>
      <div class="header-actions">
        <a class="header-phone" data-config-href="phoneHref" data-href-prefix="tel:" href="tel:+14175550142">{icon('phone')}<span data-config="phoneDisplay">(417) 555-0142</span></a>
        <a class="btn btn-primary btn-sm" href="/contact/">Get a Free Quote</a>
        <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="mobileNav">{icon('menu')}</button>
      </div>
    </div>
    <div class="mobile-nav" id="mobileNav">
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/services/">Services</a>
          <ul class="sub-list">
            {''.join(f'<li><a href="/services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)}
          </ul>
        </li>
        <li><a href="/service-areas/">Service Areas</a>
          <ul class="sub-list">
            {''.join(f'<li><a href="/service-areas/{a["slug"]}/">{a["name"]}</a></li>' for a in AREAS)}
          </ul>
        </li>
        <li><a href="/about/">About</a></li>
        <li><a href="/contact/">Contact</a></li>
      </ul>
    </div>
  </header>'''

def sticky_call():
    return f'''<div class="sticky-call">
    <a href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} <span data-config="phoneDisplay">(417) 555-0142</span></a>
    <a class="quote" href="/contact/">Get a Free Quote</a>
  </div>'''

def footer():
    services_li = "".join(f'<li><a href="/services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    areas_li = "".join(f'<li><a href="/service-areas/{a["slug"]}/">{a["name"]}</a></li>' for a in AREAS)
    return f'''<footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="footer-brand" href="/">{BRAND_MARK}Joplin Home Security</a>
          <p style="max-width:34ch;font-size:var(--step--1);">Home security installation for homeowners in Joplin, Missouri and nearby communities.</p>
        </div>
        <div>
          <h5>Services</h5>
          <ul>{services_li}</ul>
        </div>
        <div>
          <h5>Service Areas</h5>
          <ul>{areas_li}</ul>
        </div>
        <div class="footer-contact">
          <h5>Contact</h5>
          <p>{icon('phone')} <a href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:"><span data-config="phoneDisplay">(417) 555-0142</span></a></p>
          <p>{icon('mail')} <a href="mailto:info@joplinhomesecurity.example" data-config-href="email" data-href-prefix="mailto:"><span data-config="email">info@joplinhomesecurity.example</span></a></p>
          <p>{icon('pin')} <span data-config="addressLine">Serving Joplin, MO &amp; surrounding communities</span></p>
          <p>{icon('clock')} <span data-config="hoursNote">Mon–Sat, 8:00 AM – 6:00 PM</span></p>
        </div>
      </div>
      <p class="footer-note">Joplin Home Security is a local home-security installation service. Service availability, equipment options, and pricing are provided upon request and confirmed prior to scheduling.</p>
      <div class="footer-bottom">
        <span>&copy; <span id="year">2026</span> Joplin Home Security. All rights reserved.</span>
        <span>Website by your web team &middot; <a href="/about/">About</a> &middot; <a href="/contact/">Contact</a></span>
      </div>
    </div>
  </footer>'''

def breadcrumbs(trail):
    """trail: list of (label, url) tuples, last one is current page (no link)"""
    lis = []
    for i, (label, u) in enumerate(trail):
        if i == len(trail) - 1:
            lis.append(f'<li aria-current="page">{label}</li>')
        else:
            lis.append(f'<li><a href="{u}">{label}</a></li>')
    return f'<nav class="breadcrumbs container" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></nav>'

def faq_block(items, heading="Frequently Asked Questions"):
    out = [f'<div class="section-head center"><span class="eyebrow">FAQ</span><h2>{heading}</h2></div>', '<div class="faq-list">']
    for q, a in items:
        out.append(f'<details class="faq-item"><summary>{q}</summary><div class="faq-a"><p>{a}</p></div></details>')
    out.append('</div>')
    return "\n".join(out)

def cta_band(heading, sub, primary_label="Get a Free Quote", primary_href="/contact/", secondary_label="Call Now"):
    return f'''<div class="cta-band">
      <div>
        <h3>{heading}</h3>
        <p>{sub}</p>
      </div>
      <div class="cta-row" style="margin-top:0;">
        <a class="btn btn-primary" href="{primary_href}">{heading and primary_label}</a>
        <a class="btn btn-outline" href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} {secondary_label}</a>
      </div>
    </div>'''

def cta_band_full(heading, sub):
    return f'''<section class="cta-band-full">
    <div class="container">
      <h2>{heading}</h2>
      <p class="lede mx-auto">{sub}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="/contact/">Get a Free Quote</a>
        <a class="btn btn-outline" href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} Call Now</a>
      </div>
    </div>
  </section>'''

def service_cards(exclude_slug=None):
    cards = []
    for s in SERVICES:
        if s["slug"] == exclude_slug:
            continue
        cards.append(f'''<div class="card reveal">
      <div class="card-icon">{icon(s["icon"])}</div>
      <h3>{s["name"]}</h3>
      <p>{s["short"]}</p>
      <a class="card-link" href="/services/{s["slug"]}/">Learn more {icon('arrow')}</a>
    </div>''')
    return f'<div class="grid grid-3">{"".join(cards)}</div>'

def area_chips(exclude_slug=None):
    chips = []
    for a in AREAS:
        if a["slug"] == exclude_slug:
            continue
        chips.append(f'<a class="chip" href="/service-areas/{a["slug"]}/">{icon("pin")} {a["name"]}</a>')
    return f'<div class="chip-row">{"".join(chips)}</div>'

# ---------------------------------------------------------------------------
# PAGE SHELL
# ---------------------------------------------------------------------------

def page(title, description, canonical_path, body_html, schema_json=None, og_type="website"):
    canonical = BASE_URL + canonical_path
    schema_tag = f'<script type="application/ld+json">{json.dumps(schema_json)}</script>' if schema_json else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Joplin Home Security">
<meta name="twitter:card" content="summary">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Cpath d='M20 3 35 9v10c0 9-6.5 15.5-15 18-8.5-2.5-15-9-15-18V9z' fill='%231E3049'/%3E%3Cpath d='M13.5 20.5 17.5 24.5 26.5 15' stroke='%23D9A441' stroke-width='2.4' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
{schema_tag}
</head>
<body>
<a href="#main" class="visually-hidden" style="position:absolute;left:-9999px;">Skip to content</a>
{header()}
<main id="main">
{body_html}
</main>
{footer()}
{sticky_call()}
<script src="/js/config.js"></script>
<script src="/js/main.js"></script>
</body>
</html>'''

def write(path, html):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", full)

print("layout module ready")
