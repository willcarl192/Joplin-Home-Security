from build import *

def render_home():
    trail = [("Home", "/")]
    body = f'''
  <section class="hero">
    <div class="container">
      <div class="hero-copy reveal is-visible">
        <span class="eyebrow">Joplin, Missouri &amp; Surrounding Areas</span>
        <h1>Home Security Installation in Joplin, MO</h1>
        <p class="lede">Professional home security solutions for homeowners in Joplin and surrounding communities — cameras, alarm systems, smart locks, and system upgrades, installed and set up correctly the first time.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="/contact/">Get a Free Quote</a>
          <a class="btn btn-outline" href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:">{icon('phone')} Call Now</a>
        </div>
        <div class="hero-note">
          <span>{icon('pin')} Joplin, Webb City, Carl Junction, Carthage &amp; Neosho</span>
          <span>{icon('clock')} <span data-config="hoursNote">Mon–Sat, 8:00 AM – 6:00 PM</span></span>
        </div>
      </div>
      <div class="reveal is-visible">{HERO_SCHEMATIC}</div>
    </div>
  </section>

  <div class="trust-bar">
    <div class="container">
      <div class="trust-item">{icon('shield')} Locally focused installation service</div>
      <div class="trust-item">{icon('camera')} Cameras, alarms &amp; smart security</div>
      <div class="trust-item">{icon('pin')} Serving Joplin &amp; nearby communities</div>
      <div class="trust-item">{icon('phone')} Free, no-pressure quotes</div>
    </div>
  </div>

  <section>
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Why Professional Installation</span>
        <h2>Why Home Security Installation Matters</h2>
        <p class="lede mx-auto">A security system is only as strong as its installation. Cameras aimed at the wrong angle, sensors placed on the wrong side of a door, or a system that isn't properly connected to your phone can leave real gaps in coverage — often without the homeowner realizing it until it's too late.</p>
      </div>
      <div class="two-col">
        <div>
          <h3>What Goes Into a Correct Install</h3>
          <ul class="list-check">
            <li>{icon('check')}<span>Entry points, blind spots, and high-traffic areas are mapped before any equipment is mounted.</span></li>
            <li>{icon('check')}<span>Cameras and sensors are positioned for real coverage, not just quick placement.</span></li>
            <li>{icon('check')}<span>Wiring, power, and connectivity are tested on-site, not assumed.</span></li>
            <li>{icon('check')}<span>Smart-home and app connections are configured and verified before the job is considered done.</span></li>
          </ul>
        </div>
        <div>
          <h3>What Homeowners Often Overlook</h3>
          <ul class="list-check">
            <li>{icon('check')}<span>Older systems that no longer receive support or app updates.</span></li>
            <li>{icon('check')}<span>Cameras with recording gaps due to poor Wi-Fi placement.</span></li>
            <li>{icon('check')}<span>Secondary entry points — garages, side doors, basement windows — left unmonitored.</span></li>
            <li>{icon('check')}<span>Smart locks and sensors that were never fully integrated with the rest of the system.</span></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Services</span>
        <h2>Home Security Services in Joplin, MO</h2>
        <p class="lede mx-auto">From a first-time full-system install to upgrading equipment you already have, each service below is scoped around what your property actually needs — for homeowners and local businesses alike.</p>
      </div>
      {service_cards()}
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">How It Works</span>
        <h2>How the Installation Process Works</h2>
        <p class="lede mx-auto">A straightforward, four-step process from first call to a fully working system.</p>
      </div>
      <ol class="steps">
        <li class="step"><h4>Request a Quote</h4><p>Tell us about your home, your concerns, and what you'd like covered — by phone or the online form.</p></li>
        <li class="step"><h4>On-Site Walkthrough</h4><p>We review entry points, layout, and existing equipment to scope the right setup for your home.</p></li>
        <li class="step"><h4>Installation</h4><p>Cameras, sensors, alarms, or smart-home devices are mounted, wired, and connected.</p></li>
        <li class="step"><h4>Walkthrough &amp; Setup</h4><p>We test every device with you and set up app access before we leave.</p></li>
      </ol>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Service Area</span>
        <h2>Serving Joplin, MO &amp; Nearby Communities</h2>
        <p class="lede mx-auto">Joplin Home Security installs home security systems for homeowners in Joplin and the surrounding area.</p>
      </div>
      {area_chips()}
      <div style="margin-top:28px;"><a class="card-link" href="/service-areas/">View all service areas {icon('arrow')}</a></div>
    </div>
  </section>

  <section>
    <div class="container">
      {faq_block([
        ("How much does home security installation cost?", "Cost depends on the number of cameras or sensors, the size of your home, and whether you need new equipment or an upgrade to an existing system. Request a free quote and we'll walk through pricing based on your specific setup."),
        ("What does a home security system include?", "Most systems combine a few core elements: entry-point sensors on doors and windows, one or more cameras, a central alarm or hub, and — for many homeowners — smart-home features like app control and smart locks. We help you decide what makes sense for your home."),
        ("Are security cameras worth installing?", "Cameras give homeowners visibility they wouldn't otherwise have, both while away and at home. Whether they're the right fit depends on your layout and priorities, which is something we can talk through during a quote."),
        ("Can security cameras be installed on an existing home?", "Yes. Camera installation is one of the more flexible upgrades and can typically be added to a home regardless of its age or existing wiring, using wired or wireless options depending on the location."),
        ("Can a home security system be upgraded?", "In many cases, yes. Depending on the age and type of your current system, we can often add cameras, replace outdated panels, or extend smart-home connectivity rather than starting over completely."),
        ("What is the difference between an alarm system and a security camera system?", "An alarm system is built around sensors that detect entry and trigger a response, like a siren or notification. A camera system is built around visual monitoring and recorded footage. Many homes use both together for layered coverage."),
        ("Can smart home devices work with a security system?", "Smart locks, video doorbells, and connected sensors can often be integrated into a broader security setup so everything is controllable from a single app, depending on the equipment involved."),
        ("How long does security system installation take?", "Timing depends on the scope of the job — a single camera addition is much faster than a full-home install with multiple sensors and a new panel. We'll give you a time estimate as part of your quote."),
        ("What should homeowners consider when choosing a security system?", "Layout of the home, which entry points matter most, whether remote monitoring is a priority, and how the system will connect to Wi-Fi or a central panel are all worth discussing before choosing equipment."),
      ])}
    </div>
  </section>

  <section>
    <div class="container">
      {cta_band_full("Ready to Secure Your Joplin Home?", "Request a free, no-pressure quote and we'll help you figure out exactly what your home needs.")}
    </div>
  </section>
'''
    schema = {
        "@context": "https://schema.org",
        "@type": "LocalBusiness",
        "name": "Joplin Home Security",
        "description": "Home security installation service serving Joplin, Missouri and surrounding communities, including security cameras, alarm systems, smart home security, and system upgrades.",
        "url": BASE_URL + "/",
        "telephone": "+1-417-555-0142",
        "areaServed": [a["name"] for a in AREAS],
        "address": {"@type": "PostalAddress", "addressLocality": "Joplin", "addressRegion": "MO", "addressCountry": "US"},
    }
    html = page(
        "Home Security Installation in Joplin, MO | Joplin Home Security",
        "Professional home security installation in Joplin, MO. Cameras, alarm systems, smart home security, and upgrades for homeowners in Joplin and nearby communities. Get a free quote.",
        "/",
        body,
        schema_json=schema,
    )
    write("/index.html", html)
