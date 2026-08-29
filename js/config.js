/**
 * SITE CONFIG — edit this file to rebrand or re-point the site.
 * These values are injected into the page by js/main.js on load,
 * so header, footer, CTAs, and schema stay in sync automatically.
 */
window.SITE_CONFIG = {
  businessName: "Joplin Home Security",
  phoneDisplay: "(417) 555-0142",      // TODO: replace with real number
  phoneHref: "+14175550142",           // TODO: replace with real number (E.164, no spaces)
  email: "info@joplinhomesecurity.example", // TODO: replace with real email
  addressLine: "Serving Joplin, MO & surrounding communities", // TODO: replace with real address if desired
  hoursNote: "Mon–Sat, 8:00 AM – 6:00 PM", // TODO: replace with real hours

  // TODO: paste real IDs when available — leave blank to keep tracking disabled
  googleAnalyticsId: "",   // e.g. "G-XXXXXXXXXX"
  googleTagManagerId: "",  // e.g. "GTM-XXXXXXX"

  serviceAreas: [
    { name: "Joplin, MO", slug: "joplin-mo" },
    { name: "Webb City, MO", slug: "webb-city-mo" },
    { name: "Carl Junction, MO", slug: "carl-junction-mo" },
    { name: "Carthage, MO", slug: "carthage-mo" },
    { name: "Neosho, MO", slug: "neosho-mo" }
  ]
};
