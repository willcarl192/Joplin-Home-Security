from build import *

AREA_DETAIL = {
    "joplin-mo": {
        "name": "Joplin, MO",
        "title": "Home Security Installation in Joplin, MO | Joplin Home Security",
        "desc": "Home security installation in Joplin, MO — cameras, alarm systems, smart home security, and upgrades for Joplin homeowners.",
        "intro": "Joplin Home Security is based around Joplin, Missouri and works with homeowners throughout the city — from established neighborhoods near downtown to newer subdivisions on the outskirts. Home layouts, lot sizes, and existing wiring vary block to block, which is why every install starts with a walkthrough of your specific property rather than a one-size-fits-all package.",
        "local_notes": [
            "Older Joplin homes near the city center may have existing wiring that can sometimes be reused for a new system.",
            "Newer construction on the city's edges often has stronger Wi-Fi coverage, which opens up more wireless camera and sensor options.",
            "Detached garages and larger lots are common considerations when planning outdoor camera coverage.",
        ],
        "nearby": ["webb-city-mo", "carl-junction-mo"],
    },
    "webb-city-mo": {
        "name": "Webb City, MO",
        "title": "Home Security Installation in Webb City, MO | Joplin Home Security",
        "desc": "Home security installation in Webb City, MO. Cameras, alarms, and smart home security installed for Webb City homeowners.",
        "intro": "Webb City sits just northeast of Joplin and includes a mix of long-established homes and newer residential development. We install and upgrade home security systems for Webb City homeowners, scoping each job around the home's layout, entry points, and existing equipment.",
        "local_notes": [
            "Many Webb City homes benefit from a straightforward door and window sensor setup as a strong starting point.",
            "Homes near Route 66 and the historic district may have older construction worth reviewing for wiring compatibility.",
            "Newer neighborhoods often support fully wireless camera and smart-lock installations without major retrofitting.",
        ],
        "nearby": ["joplin-mo", "carl-junction-mo"],
    },
    "carl-junction-mo": {
        "name": "Carl Junction, MO",
        "title": "Home Security Installation in Carl Junction, MO | Joplin Home Security",
        "desc": "Home security installation in Carl Junction, MO — camera installation, alarm systems, and smart home security for local homeowners.",
        "intro": "Carl Junction, northwest of Joplin, has grown steadily with a mix of single-family homes on larger lots. That layout tends to shape what a security system needs to cover — longer driveways, detached structures, and more exterior area than a typical in-town lot.",
        "local_notes": [
            "Larger lots and longer driveways are a common reason Carl Junction homeowners prioritize outdoor camera coverage.",
            "Detached garages, sheds, and workshops are frequently included in system planning.",
            "Newer subdivisions typically support wireless equipment well; older rural-adjacent properties are assessed individually for connectivity.",
        ],
        "nearby": ["joplin-mo", "webb-city-mo"],
    },
    "carthage-mo": {
        "name": "Carthage, MO",
        "title": "Home Security Installation in Carthage, MO | Joplin Home Security",
        "desc": "Home security installation in Carthage, MO. Camera, alarm, and smart home security installation for Carthage homeowners.",
        "intro": "Carthage, south of Joplin, includes a well-known historic downtown along with surrounding residential neighborhoods. Home security needs here range from protecting a historic home's original doors and windows to setting up a straightforward system in newer construction outside the city core.",
        "local_notes": [
            "Historic homes near the downtown square are reviewed carefully for the least invasive sensor and camera mounting options.",
            "Surrounding residential streets typically support standard wired or wireless installations without complication.",
            "Homeowners further from the city center often prioritize driveway and perimeter camera coverage.",
        ],
        "nearby": ["joplin-mo", "neosho-mo"],
    },
    "neosho-mo": {
        "name": "Neosho, MO",
        "title": "Home Security Installation in Neosho, MO | Joplin Home Security",
        "desc": "Home security installation in Neosho, MO. Cameras, alarm systems, and smart home security setup for Neosho homeowners.",
        "intro": "Neosho, southwest of Joplin, includes both in-town neighborhoods and more spread-out properties on the outskirts. We install home security systems scoped to whichever type of property you have — from compact in-town lots to larger acreage with more ground to cover.",
        "local_notes": [
            "In-town Neosho homes are often well suited to a standard door, window, and camera setup.",
            "Properties on the outskirts of town may need additional planning for Wi-Fi range and outdoor camera power sources.",
            "Homeowners with detached structures or larger perimeters often start with camera coverage before adding a full alarm system.",
        ],
        "nearby": ["carthage-mo", "joplin-mo"],
    },
}

def render_area_page(slug, data):
    trail = [("Home", "/"), ("Service Areas", "/service-areas/"), (data["name"], f"/service-areas/{slug}/")]
    notes = "".join(f'<li>{icon("check")}<span>{n}</span></li>' for n in data["local_notes"])
    nearby_cards = "".join(
        f'<a class="chip" href="/service-areas/{n}/">{icon("pin")} {AREA_DETAIL[n]["name"]}</a>' for n in data["nearby"]
    )
    body = f'''
  <div class="page-header">
    {breadcrumbs(trail)}
    <div class="container" style="margin-top:18px;">
      <h1>Home Security Installation in {data["name"]}</h1>
      <p class="lede">{data["desc"]}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="/contact/">Get a Free Quote</a>
        <a class="btn btn-outline" href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} Call Now</a>
      </div>
    </div>
  </div>

  <section>
    <div class="container">
      <div class="two-col">
        <div>
          <h2>Serving Homeowners in {data["name"]}</h2>
          <p>{data["intro"]}</p>
        </div>
        <div class="card">
          <h4 style="margin-bottom:14px;">Local Considerations</h4>
          <ul class="list-check">{notes}</ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Services Available</span>
        <h2>Available Services in {data["name"]}</h2>
      </div>
      {service_cards()}
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Nearby</span>
        <h2>Also Serving Nearby Communities</h2>
      </div>
      <div class="chip-row" style="justify-content:center;">{nearby_cards}<a class="chip" href="/service-areas/">{icon('pin')} View All Areas</a></div>
    </div>
  </section>

  <section>
    <div class="container">
      {cta_band_full(f'Get a Free Quote for Your {data["name"]} Home', "Tell us a bit about your property and we'll follow up with next steps.")}
    </div>
  </section>
'''
    schema = {
        "@context": "https://schema.org",
        "@type": "Service",
        "serviceType": "Home Security Installation",
        "provider": {"@type": "LocalBusiness", "name": "Joplin Home Security", "telephone": "+1-417-555-0142"},
        "areaServed": {"@type": "City", "name": data["name"]},
        "description": data["desc"],
        "url": BASE_URL + f"/service-areas/{slug}/",
    }
    html = page(data["title"], data["desc"], f"/service-areas/{slug}/", body, schema_json=schema)
    write(f"/service-areas/{slug}/index.html", html)


def render_areas_hub():
    trail = [("Home", "/"), ("Service Areas", "/service-areas/")]
    cards = "".join(
        f'''<div class="card reveal">
      <div class="card-icon">{icon("pin")}</div>
      <h3>{AREA_DETAIL[a["slug"]]["name"]}</h3>
      <p>{AREA_DETAIL[a["slug"]]["desc"]}</p>
      <a class="card-link" href="/service-areas/{a["slug"]}/">View area details {icon('arrow')}</a>
    </div>'''
        for a in AREAS
    )
    body = f'''
  <div class="page-header">
    {breadcrumbs(trail)}
    <div class="container" style="margin-top:18px;">
      <h1>Home Security Service Areas Near Joplin, MO</h1>
      <p class="lede">Joplin Home Security installs home security systems for homeowners in Joplin, Missouri and the surrounding communities listed below. Select your area for local details, or request a free quote directly.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="/contact/">Get a Free Quote</a>
        <a class="btn btn-outline" href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} Call Now</a>
      </div>
    </div>
  </div>

  <section>
    <div class="container">
      <div class="grid grid-3">{cards}</div>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Don't See Your City?</span>
        <h2>Ask Us About Your Area</h2>
        <p class="lede mx-auto">Not every nearby community has its own page yet. If you're close to Joplin and don't see your town listed, reach out — we can let you know whether we're able to serve your address.</p>
      </div>
      <div class="text-center"><a class="btn btn-primary" href="/contact/">Ask About Your Area</a></div>
    </div>
  </section>
'''
    schema = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": BASE_URL + f"/service-areas/{a['slug']}/", "name": a["name"]}
            for i, a in enumerate(AREAS)
        ],
    }
    html = page(
        "Home Security Service Areas Near Joplin, MO | Joplin Home Security",
        "Joplin Home Security serves Joplin, Webb City, Carl Junction, Carthage, and Neosho, Missouri with home security installation and upgrades.",
        "/service-areas/",
        body,
        schema_json=schema,
    )
    write("/service-areas/index.html", html)


def render_all_areas():
    render_areas_hub()
    for slug, data in AREA_DETAIL.items():
        render_area_page(slug, data)
