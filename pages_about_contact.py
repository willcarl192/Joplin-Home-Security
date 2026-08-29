from build import *

def render_about():
    trail = [("Home", "/"), ("About", "/about/")]
    body = f'''
  <div class="page-header">
    {breadcrumbs(trail)}
    <div class="container" style="margin-top:18px;">
      <h1>About Joplin Home Security</h1>
      <p class="lede">Joplin Home Security installs and upgrades home security systems for homeowners in Joplin, Missouri and the surrounding communities.</p>
    </div>
  </div>

  <section>
    <div class="container">
      <div class="two-col">
        <div>
          <h2>What We Do</h2>
          <p>Joplin Home Security focuses on installing security systems correctly — for homeowners and local businesses alike. That covers full-home installations, individual camera and alarm additions, smart-home integration, upgrades to systems already in place, and commercial installations for offices, retail, and other business properties. Every job starts with understanding the property itself — its entry points, layout, and existing equipment — rather than applying a standard package to every address.</p>
          <h3>Our Approach</h3>
          <p>We believe a security system is only as good as its installation. That means taking the time to walk a property before recommending equipment, testing every device before calling a job finished, and making sure homeowners actually understand how to use the app, panel, or controls they're left with.</p>
        </div>
        <div class="card">
          <h4 style="margin-bottom:14px;">Company Details</h4>
          <p style="color:var(--slate);font-size:var(--step--1);margin-bottom:16px;">This section is set up as placeholder content. Replace it with your business's real details — years in business, licensing, certifications, or affiliations — once available.</p>
          <ul class="list-check">
            <li>{icon('pin')}<span data-config="addressLine">Serving Joplin, MO &amp; surrounding communities</span></li>
            <li>{icon('clock')}<span data-config="hoursNote">Mon–Sat, 8:00 AM – 6:00 PM</span></li>
            <li>{icon('phone')}<span data-config="phoneDisplay">(417) 555-0142</span></li>
            <li>{icon('mail')}<span data-config="email">info@joplinhomesecurity.example</span></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Service Area</span>
        <h2>Where We Work</h2>
        <p class="lede mx-auto">Joplin Home Security serves homeowners in Joplin and the following nearby communities.</p>
      </div>
      {area_chips()}
    </div>
  </section>

  <section>
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Services</span>
        <h2>What We Install</h2>
      </div>
      {service_cards()}
    </div>
  </section>

  <section>
    <div class="container">
      {cta_band_full("Have Questions About Your Home?", "Reach out for a free, no-pressure quote and we'll walk you through your options.")}
    </div>
  </section>
'''
    schema = {
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "url": BASE_URL + "/about/",
        "about": {"@type": "LocalBusiness", "name": "Joplin Home Security"},
    }
    html = page(
        "About Joplin Home Security | Home Security Installation Company",
        "Learn about Joplin Home Security, a home security installation service serving Joplin, Missouri and surrounding communities.",
        "/about/",
        body,
        schema_json=schema,
    )
    write("/about/index.html", html)


def render_contact():
    trail = [("Home", "/"), ("Contact", "/contact/")]
    service_options = "".join(f'<option value="{s["name"]}">{s["name"]}</option>' for s in SERVICES)
    area_options = "".join(f'<option value="{a["name"]}">{a["name"]}</option>' for a in AREAS)
    body = f'''
  <div class="page-header">
    {breadcrumbs(trail)}
    <div class="container" style="margin-top:18px;">
      <h1>Contact Joplin Home Security</h1>
      <p class="lede">Use the form below or call us directly to request information about home security installation. We'll follow up to learn more about your home and put together a free quote.</p>
    </div>
  </div>

  <section>
    <div class="container">
      <div class="two-col">
        <div class="form-card">
          <h2 style="margin-bottom:0.3em;">Get a Free Quote</h2>
          <p style="color:var(--slate);margin-bottom:24px;">Fill out the form and we'll get back to you to discuss your home and put together a free, no-obligation quote. Fields marked required must be filled in before submitting.</p>

          <!-- Netlify Forms ready: add data-netlify="true" and a hidden form-name input
               once deployed, or swap the action attribute for another form service. -->
          <form name="quote-request" method="POST" data-netlify="true" netlify-honeypot="bot-field">
            <input type="hidden" name="form-name" value="quote-request">
            <p style="display:none;"><label>Don't fill this out if you're human: <input name="bot-field"></label></p>

            <div class="form-grid cols-2">
              <div class="field">
                <label for="name">Full Name *</label>
                <input type="text" id="name" name="name" required autocomplete="name">
              </div>
              <div class="field">
                <label for="phone">Phone Number *</label>
                <input type="tel" id="phone" name="phone" required autocomplete="tel">
              </div>
            </div>

            <div class="form-grid cols-2" style="margin-top:18px;">
              <div class="field">
                <label for="email">Email Address *</label>
                <input type="email" id="email" name="email" required autocomplete="email">
              </div>
              <div class="field">
                <label for="city">City / Service Area *</label>
                <select id="city" name="city" required>
                  <option value="">Select your area</option>
                  {area_options}
                  <option value="Other">Other / Not Listed</option>
                </select>
              </div>
            </div>

            <div class="field" style="margin-top:18px;">
              <label for="service">Service You're Interested In *</label>
              <select id="service" name="service" required>
                <option value="">Select a service</option>
                {service_options}
                <option value="Not Sure">Not sure / need help deciding</option>
              </select>
            </div>

            <div class="field" style="margin-top:18px;">
              <label for="message">Message</label>
              <textarea id="message" name="message" placeholder="Tell us about your home, entry points you're concerned about, or any equipment you already have."></textarea>
            </div>

            <button type="submit" class="btn btn-primary btn-block" style="margin-top:22px;">Get a Free Quote</button>
            <p class="form-note">By submitting this form, you're requesting information about home security installation services. We'll follow up using the contact details provided above.</p>
          </form>
        </div>

        <div>
          <h2>Other Ways to Reach Us</h2>
          <ul class="list-check" style="margin-bottom:28px;">
            <li>{icon('phone')}<span>Call or text <a href="tel:+14175550142" data-config-href="phoneHref" data-href-prefix="tel:" style="font-weight:600;color:var(--navy);"><span data-config="phoneDisplay">(417) 555-0142</span></a></span></li>
            <li>{icon('mail')}<span>Email <a href="mailto:info@joplinhomesecurity.example" data-config-href="email" data-href-prefix="mailto:" style="font-weight:600;color:var(--navy);"><span data-config="email">info@joplinhomesecurity.example</span></a></span></li>
            <li>{icon('clock')}<span data-config="hoursNote">Mon–Sat, 8:00 AM – 6:00 PM</span></li>
            <li>{icon('pin')}<span data-config="addressLine">Serving Joplin, MO &amp; surrounding communities</span></li>
          </ul>

          <div class="card">
            <h4 style="margin-bottom:10px;">What Happens After You Reach Out</h4>
            <ol class="steps" style="grid-template-columns:1fr;gap:14px;">
              <li class="step" style="padding:16px 18px;"><h4 style="font-size:var(--step--1);">We Follow Up</h4><p>We'll reach out by phone or email to learn more about your home.</p></li>
              <li class="step" style="padding:16px 18px;"><h4 style="font-size:var(--step--1);">We Scope the Job</h4><p>If needed, we schedule an on-site walkthrough to plan the right setup.</p></li>
              <li class="step" style="padding:16px 18px;"><h4 style="font-size:var(--step--1);">You Get a Free Quote</h4><p>No pressure, no obligation — just a clear picture of your options.</p></li>
            </ol>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section-alt">
    <div class="container">
      <div class="section-head center">
        <span class="eyebrow">Service Area</span>
        <h2>Serving Joplin, MO &amp; Nearby Communities</h2>
      </div>
      {area_chips()}
    </div>
  </section>
'''
    schema = {
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "url": BASE_URL + "/contact/",
        "about": {"@type": "LocalBusiness", "name": "Joplin Home Security", "telephone": "+1-417-555-0142"},
    }
    html = page(
        "Contact Joplin Home Security | Get a Free Quote",
        "Contact Joplin Home Security to request a free quote for home security installation in Joplin, MO and surrounding communities.",
        "/contact/",
        body,
        schema_json=schema,
    )
    write("/contact/index.html", html)
