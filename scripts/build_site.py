# -*- coding: utf-8 -*-
"""Builds every page of the The Forestia Chikhali site from scripts/content.py and the guides_*.py files.
Run:  python3 scripts/build_site.py"""
import json, os, re, html
from urllib.parse import quote_plus
from PIL import Image
import content
import blog_schedule
blog_schedule.apply(content)
from content import *
import legal
from guides_extra import EXTRA
import guides_more_x  # noqa: E402,F401  (adds sections to the scheduled guides)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
OG = DOMAIN + "/images/og-image.jpg"
THEME = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "theme_color.txt")).read().strip()
SPRITE = open(os.path.join(ROOT, "scripts", "sprite.html"), encoding="utf8").read()
TEL = "tel:+91" + PHONE


def slim(text):
    """Drop unused sprite icons and indentation (HTML here has no <pre> or <textarea>)."""
    used = set(re.findall(r'href="#(i-[a-z0-9-]+)"', text))
    def keep(m):
        return m.group(0) if m.group(1) in used else ""
    text = re.sub(r'<symbol id="(i-[a-z0-9-]+)".*?</symbol>\s*', keep, text, flags=re.S)
    text = re.sub(r"\n[ \t]+", "\n", text)
    return re.sub(r"\n{2,}", "\n", text)


def drop_unpublished(text):
    """Guides that are not due yet have no page: drop their cards and list items and unwrap links to them."""
    for g in UNPUBLISHED:
        q = re.escape(f"/blog/{CATS[g['cat']][0]}/{g['slug']}/")
        href = r'href="%s(?:#[^"]*)?"' % q
        text = re.sub(r'<li class="gl-card">\s*<a [^>]*%s(?:(?!</li>).)*</li>' % href, "", text, flags=re.S)
        text = re.sub(r'<a class="gcard[^"]*"[^>]*%s.*?</a>' % href, "", text, flags=re.S)
        text = re.sub(r'<li>\s*<a %s>(?:(?!</li>).)*</li>' % href, "", text, flags=re.S)
        text = re.sub(r'<a [^>]*%s[^>]*>(.*?)</a>' % href, r"\1", text, flags=re.S)
    return text


def w(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if path.endswith(".html") and UNPUBLISHED:
        text = drop_unpublished(text)
    open(full, "w", encoding="utf-8").write(slim(text) if path.endswith(".html") else text)


_dim = {}
def dims(src):
    if src not in _dim:
        _dim[src] = Image.open(os.path.join(ROOT, src.lstrip("/"))).size
    return _dim[src]


def img(src, alt, cls="", sizes="100vw", eager=False, extra=""):
    base = src[:-5]
    fw, h = dims(src)
    ss = [f"{base}-{v}.webp {v}w" for v in (480, 640, 800) if v < fw and os.path.exists(os.path.join(ROOT, f"{base}-{v}.webp".lstrip("/")))]
    ss.append(f"{src} {fw}w")
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{", ".join(ss)}" sizes="{sizes}" width="{fw}" height="{h}" alt="{E(alt, True)}" {load} {extra}>'.replace("  ", " ")


def A(desc):
    return f"{SHORT}, Pune: {desc}"


def ic(n, cls="ic"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'


LOGO_LIGHT = '<img class="brand-logo" src="/images/logo/forestia-logo-light.webp" width="360" height="282" alt="The Forestia Chikhali, Pune: project logo">'
LOGO_DARK = '<img class="brand-logo" src="/images/logo/forestia-logo.webp" width="360" height="282" alt="The Forestia Chikhali, Pune: project logo">'


def brand(cls="brand", href="/"):
    if "footer" in cls:
        return f'<a href="{href}" class="{cls}">{LOGO_LIGHT}</a>'
    return f'<a href="{href}" class="{cls}" aria-label="{NAME} home">{LOGO_DARK}<span class="bt"><b>The Forestia</b></span></a>'


# ------------------------------------------------------------------ head
def head(title, desc, path, jsonld, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", og_image=OG, type_="website", blog=False, preload="", keywords=None, og_alt=None):
    url = DOMAIN + path
    og_alt = og_alt or f"{SHORT}: 2 and 3 BHK homes on Pune"
    assert len(title) <= 60, (len(title), title)
    assert len(desc) <= 160, (len(desc), desc)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False, separators=(",", ":"))}</script>' for j in jsonld)
    cssfile = "blog" if blog else "style"
    kw = keywords or ", ".join([re.sub(r"\s*\|.*$", "", title), "The Forestia Chikhali", "The Forestia", "flats in Chikhali Pune", "2 BHK 3 BHK Chikhali"])
    place_tags = geo_tags = ""
    if GEO:
        lat, lon = GEO
        geo_tags = f'<meta name="geo.position" content="{lat};{lon}">\n<meta name="ICBM" content="{lat}, {lon}">\n'
        place_tags = f'<meta property="place:location:latitude" content="{lat}">\n<meta property="place:location:longitude" content="{lon}">\n' if path == "/" else ""
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc, True)}">
<meta name="author" content="{DEV}">
<meta name="keywords" content="{E(kw, True)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="{THEME}">
<meta name="format-detection" content="telephone=yes">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-IN" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="IN-MH">
<meta name="geo.placename" content="Chikhali, Pune, Maharashtra">
{geo_tags}{place_tags}<meta property="og:type" content="{type_}">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title, True)}">
<meta property="og:description" content="{E(desc, True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_image}">
<meta property="og:image:secure_url" content="{og_image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{E(og_alt, True)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title, True)}">
<meta name="twitter:description" content="{E(desc, True)}">
<meta name="twitter:image" content="{og_image}">
<meta name="twitter:image:alt" content="{E(og_alt, True)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://rgzpytocxhjzxsopkrmu.supabase.co" crossorigin>
{preload}<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/montserrat-variable.woff2">
<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/inter-variable.woff2">
<link rel="stylesheet" href="/css/{cssfile}.css?v={VER}">
<script>document.documentElement.classList.add("js");</script>
{ld}
</head>
"""


ORG_ID = DOMAIN + "/#organization"
def org():
    o = {"@type": ["RealEstateAgent", "Organization"], "@id": ORG_ID, "name": f"{NAME} by {DEV}", "url": DOMAIN + "/",
         "logo": DOMAIN + "/images/icon-512.png", "image": OG,
         "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Chikhali, Pune", "addressRegion": "Maharashtra", "postalCode": "411062", "addressCountry": "IN"},
         "areaServed": {"@type": "City", "name": "Pune"},
         "contactPoint": [{"@type": "ContactPoint", "name": RM_NAME, "telephone": "+91" + PHONE, "url": DOMAIN + "/#contact", "contactType": "sales", "areaServed": "IN", "availableLanguage": ["English", "Hindi", "Marathi"]}]}
    if GEO:
        o["geo"] = {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}
    return o


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]}


# ------------------------------------------------------------------ shared blocks
def header(blog=False):
    if blog:
        items = [("Home", "/"), ("Blog", "/blog/"), ("Homes", "/#configurations"), ("Amenities", "/#amenities"), ("Location", "/#location"), ("Insights", "/#insights"), ("Contact", "/#contact")]
    else:
        items = [("Homes", "#configurations"), ("Overview", "#overview"), ("Plans", "#plans"), ("Amenities", "#amenities"), ("Gallery", "#gallery"), ("Location", "#location"), ("Insights", "#insights"), ("Blog", "/blog/"), ("Contact", "#contact")]
    cur = ' aria-current="page"'
    lis = "".join(f'<li><a href="{h}"{cur if (blog and n == "Blog") else ""}>{n}</a></li>' for n, h in items)
    return f"""{SPRITE if blog else ""}<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header nav" id="top">
  <div class="container header-inner">
    {brand("brand", "/" if blog else "#top")}
    <nav class="main-nav" id="mainNav" aria-label="Primary"><ul>{lis}</ul></nav>
    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mainNav"><span></span><span></span><span></span></button>
  </div>
</header>"""


def interest_select(sid):
    opts = '<option value="">Select type</option>' + "".join(f'<option value="{c["g"]}" data-sub="{c["sub"]}">{c["g"]}</option>' for c in GROUPS) + '<option value="Not sure yet" data-sub="We will help you choose">Not sure yet</option>'
    return f'<select id="{sid}" name="interest" required>{opts}</select>'


def form(p, form_id, button, title=None, consent='By submitting you agree to be contacted. See our <a href="/privacy-policy/">Privacy Policy</a>.'):
    t = f'<p class="ct" id="{p}FormTitle">{title}</p>' if title else ""
    meta = (f'<div class="form-meta"><span>{ic("building")}<span><small>Project</small><b data-config-text="PROJECT_NAME">{SHORT}</b></span></span>'
            f'<span>{ic("user")}<span><small>Relationship Manager</small><b data-config-text="DEFAULT_MANAGER_NAME">Sagar Hunde</b></span></span></div>')
    fields = ""
    for nm, lab, extra in (("name", "Full name", 'type="text" autocomplete="name" required minlength="3" placeholder="Your full name"'),
                           ("phone", "Mobile number", 'type="tel" inputmode="numeric" autocomplete="tel" required maxlength="10" placeholder="10-digit mobile"'),
                           ("email", "Email", 'type="email" autocomplete="email" required placeholder="you@mail.com"')):
        fields += f'<div class="field"><label for="{p}-{nm}">{lab}</label><input id="{p}-{nm}" name="{nm}" {extra}><span class="field-error" id="{p}-{nm}-error" aria-live="polite"></span></div>'
    fields += f'<div class="field"><label for="{p}-interest">Interested in</label>{interest_select(p + "-interest")}<span class="field-error" id="{p}-interest-error" aria-live="polite"></span></div>'
    return (f'<form class="lead-form" id="{form_id}" novalidate>{t}{meta}<div class="field-grid">{fields}</div>'
            '<input type="hidden" name="project"><input type="hidden" name="developer"><input type="hidden" name="manager_name"><input type="hidden" name="manager_email">'
            '<input type="hidden" name="source"><input type="hidden" name="source_link">'
            f'<button type="submit" class="btn btn-gold btn-block">{button}{ic("arrow")}</button><p class="consent">{consent}</p><noscript><p class="consent">This form needs JavaScript. Please call or WhatsApp the sales team on the number in the buttons below, or enable JavaScript.</p></noscript></form>'
            '<div class="success-message" role="status"><strong>Thank you!</strong> Our sales team will call you shortly.</div>')


def footer(blog=False):
    nav = [("Home", "/"), ("Guides", "/blog/"), ("Site map", "/sitemap/"), ("About", "/about/"), ("Privacy", "/privacy-policy/"), ("Cookies", "/cookie-policy/"), ("Homes", "/#configurations"), ("Amenities", "/#amenities"), ("Location", "/#location"), ("Contact", "/#contact")]
    links = "".join(f'<a href="{h}">{n}</a>' for n, h in nav)
    cta = ""
    if not blog:
        cta = f'''<div class="footer-cta"><a href="{TEL}" data-config-phone data-open-modal data-intent="call" class="btn btn-gold btn-sm">{ic("phone")}Call Now</a>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
<button type="button" class="btn btn-outline-light btn-sm" data-open-modal>{ic("file")}Brochure</button></div>'''
    disc = ("Images are for representation only. Plans, specifications, amenities and prices are indicative and subject to change as per approvals. Map links, distances and travel times are approximate." if not blog else
            "Information in these guides is indicative and for general guidance only. Plans, specifications, amenities and prices are subject to change as per approvals. Map links and distances are approximate.")
    return f"""<footer class="site-footer"><div class="container footer-inner">
{brand("footer-brand")}
<p class="footer-tag">by {DEV}</p>
<p class="footer-loc">{ic("pin")}Chikhali, Pune</p>
<span class="footer-rule" aria-hidden="true"></span>
<nav class="footer-links" aria-label="Footer">{links}</nav>
{cta}
<a class="footer-rera txt" href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener"><span><small>{ic("shield")}MahaRERA Reg. No.</small><strong>{RERA_NO}</strong><small class="rera-site">maharera.maharashtra.gov.in</small></span></a>
<p class="disclaimer"><strong>Disclaimer:</strong> {disc}</p>
<p class="copy">&copy; <span id="year">2026</span> {NAME}. All rights reserved.</p>
</div></footer>"""


def modal_block():
    return f"""<nav class="mobile-bar" aria-label="Quick actions">
  <a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call</a>
  <button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button>
  <button type="button" class="primary" data-open-modal>{ic("edit")}Enquire</button>
</nav>
<button type="button" class="float-wa" data-open-modal data-intent="whatsapp" aria-label="Chat on WhatsApp">{ic("whatsapp")}</button>
<button class="to-top" id="toTop" aria-label="Back to top">{ic("up")}</button>
<div class="modal-overlay" id="modalOverlay" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal-box">
    <button class="modal-close" id="modalClose" type="button" aria-label="Close">&times;</button>
    <div class="modal-head"><img class="modal-logo" src="/images/logo/forestia-logo-light.webp" width="360" height="282" alt="The Forestia Chikhali, Pune: project logo"><div><p class="eyebrow">Enquiries open</p><p class="ct" id="modalTitle">Get Price &amp; Brochure</p></div></div>
    {form("modal", "modalForm", "Get Details")}
  </div>
</div>
"""


def scripts_home():
    v = f"?v={VER}"
    return ("".join(f'<script src="/js/{f}.js{v}" defer></script>' for f in ("config", "form", "dropdown", "app", "extras", "lightbox")))


# ------------------------------------------------------------------ HOME
_AI = {"Swimming pool": "pool", "Open-air gym": "gym", "Indoor gym": "gym", "Yoga and meditation zone": "yoga", "Children's play area": "kids", "Jungle-themed play zone": "tree",
       "Multipurpose hall / clubhouse": "hall", "Co-working space": "briefcase", "Rooftop stargazing deck": "sparkle", "Rooftop amphitheatre": "sparkle", "Rooftop library": "hall",
       "Gazebo and barbeque zone": "sparkle", "Aroma garden": "tree", "Decorative water body": "pool", "Acupressure walkway": "run", "Guest room": "bed",
       "24×7 security with CCTV": "shield", "Video door phone": "shield", "EV charging points": "bolt", "DG set for power backup": "bolt", "Piped PNG connection": "building",
       "Sewage treatment plant": "building", "Solar water heating": "sparkle", "Fire safety system": "shield"}
AMEN_ICONS = {a: _AI[a] for a in AMENITIES}

# every project render: file -> (caption, alt description). Alt text always carries the project name and place (see A()).
IMGS = {
    "aerial-view": ("Aerial view", "aerial view of the towers, clubhouse and landscaped grounds"),
    "tower-evening-view": ("Tower in the evening", "tower with a glazed crown in the evening light"),
    "tower-and-retail-street-view": ("Tower and retail street", "tower rising above the retail street"),
    "retail-frontage-view": ("Retail frontage", "retail shop frontage along the road"),
    "forest-mist": ("Forest-style landscaping", "forest-style landscaping with mist around the towers"),
    "swimming-pool": ("Swimming pool", "swimming pool with a wave-patterned tiled wall"),
    "clubhouse": ("Clubhouse", "clubhouse building"),
    "clubhouse-and-play-area": ("Clubhouse and play area", "clubhouse beside the children's play area"),
    "jungle-themed-play-zone": ("Jungle-themed play zone", "jungle-themed children's play zone"),
    "rooftop-amenities-aerial": ("Rooftop amenities", "rooftop amenity level with the stargazing deck, amphitheatre and gazebos"),
    "gazebo-seating": ("Gazebo seating", "gazebo seating among the planting"),
    "yoga-lawn": ("Yoga lawn", "yoga lawn with mats and exercise balls"),
    "yoga-and-play-lawn": ("Yoga and play lawn", "lawn for yoga and play"),
    "sports-court-walkway": ("Walkway and court", "walkway beside a green court enclosed with mesh"),
    "entrance-lobby": ("Entrance lobby", "entrance lobby"),
}
HOME_GALLERY = ["aerial-view", "tower-evening-view", "swimming-pool", "clubhouse-and-play-area", "rooftop-amenities-aerial", "jungle-themed-play-zone", "yoga-lawn", "entrance-lobby", "forest-mist", "retail-frontage-view"]
PLAN_IMGS = [("unit-plan-2bhk-741-sqft", "2 BHK, 741 sq ft", "2 BHK unit plan of 741 sq ft total carpet area"),
             ("unit-plan-2bhk-744-sqft", "2 BHK, 744 sq ft", "2 BHK unit plan of 744 sq ft total carpet area"),
             ("unit-plan-2bhk-779-sqft", "2 BHK, 779 sq ft", "2 BHK unit plan of 779 sq ft total carpet area"),
             ("unit-plan-3bhk-904-sqft", "3 BHK, 904 sq ft", "3 BHK unit plan of 904 sq ft total carpet area"),
             ("typical-floor-layout", "Typical floor layout", "typical floor layout showing the wings, lifts and refuge floors"),
             ("first-floor-layout", "First-floor layout", "first-floor layout"),
             ("ground-floor-shops-layout", "Ground-floor shops layout", "ground-floor layout of the retail shops"),
             ("isometric-view-2bhk", "2 BHK isometric view", "isometric view of the 2 BHK home"),
             ("isometric-view-3bhk", "3 BHK isometric view", "isometric view of the 3 BHK home")]
HOME_PLANS = [p for p in PLAN_IMGS if p[0].startswith("unit-plan") or p[0] == "typical-floor-layout"]
LOCMAP_Q = quote_plus(MAPQ)


def distances_table():
    cols = "".join(f'<tr class="grp"><th colspan="2">{g}</th></tr>' + "".join(f"<tr><td>{n}</td><td>{d} km</td></tr>" for n, d in rows) for g, rows in DISTANCES)
    return (f'<div class="tw"><table class="tbl dist"><thead><tr><th>Place</th><th>Approx. distance</th></tr></thead><tbody>{cols}</tbody></table></div>'
            "<p class=\"note\">Distances are approximate figures from the developer's location chart, not measured by us. Check the route and time on a live map for your own hour of travel.</p>")


def distance_tabs():
    tabs = "".join(f'<button type="button" role="tab" id="dt-tab-{i}" aria-controls="dt-panel-{i}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}" class="dt-tab">{g}</button>' for i, (g, _) in enumerate(DISTANCES))
    panels = "".join(
        f'<div class="dt-panel" role="tabpanel" id="dt-panel-{i}" aria-labelledby="dt-tab-{i}" tabindex="0"><ul class="dt-rows">'
        + "".join(f"<li><span>{n}</span><b>{d} km</b></li>" for n, d in rows) + "</ul></div>"
        for i, (g, rows) in enumerate(DISTANCES))
    return (f'<div class="dtabs rv" data-tabs><div class="dt-list" role="tablist" aria-label="Distance categories">{tabs}</div>{panels}'
            "<p class=\"note\">Approximate distances as listed by the developer, not measured by us. Use Google Maps for travel time at your own hour.</p></div>")


def amen_list():
    return "".join(f"<h3>{g}</h3><ul>" + "".join(f"<li>{a}</li>" for a in items) + "</ul>" for g, items in AMEN_GROUPS)


def LIVE_CATS():
    live = {x["cat"] for x in GUIDES}
    return [c for c in CATS if c in live]


CAT_LABEL = {"project": "Project page", "locality": "Locality guide", "buying": "Buying guide", "topic": "Chikhali flat guide", "tool": "Calculator", "plans": "Floor plan guide", "amen": "Amenity guide", "bhk": "BHK by area", "budget": "Budget guide", "area": "Area guide"}


def guide_path(g_):
    return f"/blog/{CATS[g_['cat']][0]}/{g_['slug']}/"


def sq(v):
    return f"{v[1]:,.1f} sq ft ({v[0]:,.2f} sq m)"


def unit_table(keys=None):
    keys = keys or list(UNITS)
    trs = "".join(f"<tr><td>{UNITS[k]['kind']}, {UNITS[k]['total'][1]:.0f} sq ft</td><td>{sq(UNITS[k]['flat'])}</td><td>{sq(UNITS[k]['sit'])}</td><td>{sq(UNITS[k]['dry'])}</td>"
                  f"<td>{sq(UNITS[k]['total'])}</td><td>{UNITS[k]['sale']:,} sq ft</td></tr>" for k in keys)
    return ('<table class="tbl"><thead><tr><th>Home</th><th>Flat carpet (RERA)</th><th>Sit-out</th><th>Dry balcony</th><th>Total carpet</th><th>Sale area at 40% loading</th></tr></thead>'
            f"<tbody>{trs}</tbody></table><p class=\"note\">Areas as printed on the developer's unit plans. The sale area is the total carpet area multiplied by 1.4, which is our arithmetic on the printed 40% loading.</p>")


def cost_table():
    """Cost sheet as supplied by the developer: home type, total carpet area and total value only."""
    trs = "".join(f"<tr><td>{k}</td><td>{a:,} sq ft</td><td>{inr(v)}</td></tr>" for k, a, v in COST)
    return ('<div class="table-wrap cost-wrapper"><table class="tbl cost-tbl"><thead><tr><th>Home</th><th>Total carpet area</th><th>Total value</th></tr></thead>'
            f"<tbody>{trs}</tbody></table></div>")


def room_table(k):
    rows = ""
    for name, ft, m in UNITS[k]["rooms"]:
        a, b = [float(x) for x in re.findall(r"[\d.]+", m)[:2]]
        rows += f"<tr><td>{name}</td><td>{ft}</td><td>{m}</td><td>about {a * b * 10.764:,.0f} sq ft</td></tr>"
    return (f'<table class="tbl"><thead><tr><th>Room</th><th>Size (feet and inches)</th><th>Size (metres)</th><th>Approx. area</th></tr></thead><tbody>{rows}</tbody></table>'
            '<p class="note">Room sizes are as printed on the unit plan; the approximate area is our arithmetic on the metric size and is for comparison only.</p>')


def snapshot_table():
    rows = [("Project", SHORT), ("Developer", DEV), ("Address", ADDRESS), ("Site", "2 acres, 3 towers of 21 floors, 5 wings, retail shops (18 shops on the retail layout)"),
            ("Home types", "2 BHK and 3 BHK"), ("Total carpet area", "741 to 779 sq ft (2 BHK) and 903 to 904 sq ft (3 BHK), including sit-out and dry balcony"),
            ("RERA flat carpet area", "649 to 687 sq ft (2 BHK) and 814 sq ft (3 BHK)"), ("Amenities", "30+ (as described by the developer)"),
            ("Total value", "From " + inr(COST[0][2]) + " (2 BHK) to " + inr(COST[-1][2]) + " (3 BHK), as per the developer's cost sheet"), ("MahaRERA number", RERA_NO + " (verify it on MahaRERA before paying any token)")]
    return '<table class="tbl kv"><tbody>' + "".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a, b in rows) + "</tbody></table>"


def plan_fig(f):
    t, d = next((t, d) for k, t, d in PLAN_IMGS if k == f)
    src = f"/images/plans/{f}.webp"
    return (f'<figure class="mp plan-one"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 768px) 420px, 86vw")}</button><figcaption>{t}. Tap to enlarge.</figcaption></figure>')


def plan_card(f):
    t, d = next((t, d) for k, t, d in PLAN_IMGS if k == f)
    src = f"/images/plans/{f}.webp"
    return (f'<figure class="plan"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, 46vw")}</button><figcaption>{t}</figcaption></figure>')


def project_fig(name):
    t, d = IMGS[name]
    src = f"/images/project/{name}.webp"
    return (f'<figure class="mp"><button type="button" class="zoom" data-zoom="{src}" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
            f'{img(src, A(d), sizes="(min-width: 1024px) 900px, 94vw")}</button><figcaption>{t}. Tap to enlarge.</figcaption></figure>')


def render_body(g_):
    b = g_["body"]
    ex = EXTRA.get(g_["slug"], "")
    if ex:
        i = b.rfind('<p class="soft-cta">')
        b = b[:i] + ex + b[i:] if i >= 0 else b + ex
    b = re.sub(r"@@ROOMTABLE:(.+?)@@", lambda m: room_table(m.group(1)), b)
    b = re.sub(r"@@PLAN:(.+?)@@", lambda m: plan_fig(m.group(1)), b)
    b = re.sub(r"@@PLANCARD:(.+?)@@", lambda m: plan_card(m.group(1)), b)
    b = re.sub(r"@@IMG:(.+?)@@", lambda m: project_fig(m.group(1)), b)
    b = (b.replace("@@UNITTABLE2@@", unit_table(["741", "744", "779"])).replace("@@UNITTABLE3@@", unit_table(["904"])).replace("@@UNITTABLE@@", unit_table()).replace("@@COSTTABLE@@", cost_table())
          .replace("@@AMENLIST@@", amen_list()).replace("@@DISTANCES@@", distances_table()).replace("@@SNAPSHOT@@", snapshot_table()))
    assert "@@" not in b, (g_["slug"], re.findall(r"@@[^@]*@@", b)[:3])
    return tables(b)


def read_min(g_):
    return max(2, round(len(re.sub(r"<[^>]+>", " ", render_body(g_)).split()) / 200))


def blog_alt(g_):
    t = g_["title"]
    return f"{t} (guide illustration)" if ("Forestia" in t and "Chikhali" in t) else f"{SHORT}, Pune: {t} (guide illustration)"


def blog_img(g_, sizes, eager=False):
    return img(f"/images/blog/{g_['slug']}.webp", blog_alt(g_), sizes=sizes, eager=eager)


def gcard(g_, tag="h3"):
    return (f'<a class="gcard" href="{guide_path(g_)}" data-title="{E(g_["title"], True)}" data-cat="{g_["cat"]}"><div class="im">{blog_img(g_, "(min-width: 1024px) 360px, (min-width: 600px) 45vw, 92vw")}</div>'
            f'<div class="tx"><small>{CAT_LABEL[g_["cat"]]}</small><{tag}>{E(g_["title"])}</{tag}><p>{E(g_["desc"])}</p><div class="ft"><span>{read_min(g_)} min read</span><em>Read guide &rarr;</em></div></div></a>')


def price_products():
    """Product + AggregateOffer per home type, from the developer's cost sheet (total value in INR)."""
    out = []
    for kind in ("2 BHK", "3 BHK"):
        rows = [r for r in COST if r[0] == kind]
        if not rows:
            continue
        vals = [r[2] for r in rows]
        out.append({"@type": "Product", "@id": DOMAIN + "/#product-" + kind.split()[0] + "-bhk", "name": f"{kind} at {SHORT}", "category": "Apartment",
                    "description": f"{kind} home at {NAME}, {', '.join(str(r[1]) for r in rows)} sq ft total carpet area..",
                    "url": DOMAIN + "/#configurations", "image": [OG], "brand": {"@type": "Brand", "name": NAME},
                    "offers": {"@type": "AggregateOffer", "priceCurrency": "INR", "lowPrice": str(min(vals)), "highPrice": str(max(vals)), "offerCount": len(rows),
                               "offers": [{"@type": "Offer", "name": f"{r[0]}, {r[1]} sq ft total carpet area", "price": str(r[2]), "priceCurrency": "INR",
                                           "url": DOMAIN + "/#configurations", "seller": {"@id": ORG_ID}} for r in rows]}})
    return out


def home():
    title = "The Forestia Chikhali, Pune | 2 & 3 BHK Flats"
    desc = "The Forestia Pune by Splendid Prestige: 2 & 3 BHK homes of 741–904 sq ft carpet at Chikhali, Pune, 2 acres, 3 towers, 30+ amenities."
    faq_ld = {"@type": "FAQPage", "@id": DOMAIN + "/#faq", "mainEntity": [{"@type": "Question", "name": f[0], "acceptedAnswer": {"@type": "Answer", "text": f[1] + (" " + f[3] if len(f) > 2 else "")}} for f in FAQ]}
    proj = DOMAIN + "/#residence"
    amen = list(AMEN_ICONS)
    apts = []
    for x in GROUPS:
        aid = DOMAIN + "/#apt-" + x["g"].split()[0].lower() + "-bhk"
        apts.append({"@type": "Apartment", "@id": aid, "name": f'{x["g"]} at {SHORT}', "numberOfBedrooms": x["beds"],
                     "floorSize": {"@type": "QuantitativeValue", "minValue": x["lo"], "maxValue": x["hi"], "unitCode": "FTK", "unitText": "sq ft (total carpet area)"}})
    resid = {"@type": ["ApartmentComplex", "Residence"], "@id": proj, "name": SHORT, "alternateName": [NAME, "The Forestia", "The Forestia Pune", "Splendid Prestige The Forestia"],
             "description": f"{NAME} by {DEV}: a residential project in Chikhali, Pune with 2 BHK and 3 BHK homes, retail shops and 30+ amenities, on 2 acres with 3 towers of 21 floors.",
             "url": DOMAIN + "/", "image": [OG],
             "address": {"@type": "PostalAddress", "streetAddress": ADDRESS, "addressLocality": "Chikhali, Pune", "addressRegion": "Maharashtra", "postalCode": "411062", "addressCountry": "IN"},
             "hasMap": MAPLINK, "containedInPlace": {"@type": "Place", "name": "Chikhali, Pimpri-Chinchwad, Pune"}, "tourBookingPage": DOMAIN + "/#contact",
             "keywords": "The Forestia, The Forestia Chikhali, flats in Chikhali, 2 BHK Chikhali, 3 BHK Chikhali, Chikhali Pune",
             "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in amen],
             "containsPlace": [{"@id": a["@id"]} for a in apts], "brand": {"@type": "Brand", "name": NAME}}
    if GEO:
        resid["geo"] = {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]}
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": NAME, "alternateName": [SHORT, "The Forestia", "The Forestia Pune", "Splendid Prestige The Forestia"], "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}},
        {"@type": ["WebPage", "RealEstateListing"], "@id": DOMAIN + "/#webpage", "url": DOMAIN + "/", "name": title, "isPartOf": {"@id": DOMAIN + "/#website"}, "about": {"@id": proj},
         "primaryImageOfPage": {"@id": DOMAIN + "/#img-hero"}, "inLanguage": "en-IN", "datePosted": TODAY},
        resid, *apts, *price_products(),
        {"@type": "ImageObject", "@id": DOMAIN + "/#img-hero", "contentUrl": OG, "url": OG, "caption": f"{SHORT}: 2 and 3 BHK homes in Chikhali", "width": 1200, "height": 630},
        {"@type": "ItemList", "name": f"{NAME} project pages", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g_["title"], "url": DOMAIN + guide_path(g_)} for i, g_ in enumerate([x for x in GUIDES if x["cat"] == "project"])]},
        crumbs([("Pune Real Estate", "/"), ("Chikhali", "/"), (NAME, "/")]),
        faq_ld]}]
    h = head(title, desc, "/", ld, preload='<link rel="preload" as="image" href="/images/project/forest-mist-800.webp" imagesrcset="/images/project/forest-mist-480.webp 480w, /images/project/forest-mist-640.webp 640w, /images/project/forest-mist-800.webp 800w, /images/project/forest-mist.webp 1600w" imagesizes="100vw" fetchpriority="high">\n')
    chev = ic("chevron", "ic chev")

    cards = "".join(f"""<button type="button" class="price-card rv" data-open-modal data-plan="{c[1]}"><span class="pc-ic">{ic("bed")}</span>
<span class="pc-body"><strong>{c[2]}</strong><span>{c[3].replace("–", " – ")} sq.ft. total carpet</span><em>RERA flat carpet {c[4].replace("–", " – ")} sq.ft.</em></span><span class="pc-go">{ic("arrow")}</span></button>""" for c in CONFIGS)

    amg = "".join(f'<li>{ic(AMEN_ICONS[a])}{a}</li>' for a in AMEN_ICONS)
    faq = "".join(f'<details><summary>{E(f[0])}{chev}</summary><p>{E(f[1])}' + (f' <a href="{f[2]}">{E(f[3])}</a>' if len(f) > 2 else '') + '</p></details>' for f in FAQ)
    gl = [x for x in GUIDES if not x.get("noindex")]   # every live guide, so new releases appear on the home page automatically
    g6 = "".join(f'<button type="button" class="g-item zoom" data-zoom="/images/project/{f}.webp" data-alt="{E(A(IMGS[f][1]), True)}">'
                 f'{img(f"/images/project/{f}.webp", A(IMGS[f][1]), sizes="(min-width: 1024px) 33vw, (min-width: 768px) 45vw, 86vw")}<span class="g-cap"><b>{n:02d}</b>{IMGS[f][0]}</span></button>' for n, f in enumerate(HOME_GALLERY, 1))
    plans_html = "".join(f'<figure class="plan"><button type="button" class="zoom" data-zoom="/images/plans/{f}.webp" data-alt="{E(A(d), True)}" aria-label="Enlarge {E(t, True)}">'
                         f'{img(f"/images/plans/{f}.webp", A(d), sizes="(min-width: 1024px) 25vw, (min-width: 768px) 33vw, 46vw")}</button><figcaption>{t}</figcaption></figure>' for f, t, d in HOME_PLANS)
    promo = (f'<li><button type="button" class="strip" data-open-modal>'
             + img("/images/project/live-exotic-model.webp", "A woman in an emerald gown resting on a green velvet sofa among indoor plants, from The Forestia Live Exotic campaign", cls="strip-img", sizes="(min-width: 1100px) 1100px, 100vw")
             + f'<span class="strip-shade"></span><span class="strip-tx"><em>Now enquiring</em><b><i>Live</i> Exotic. <i>Live Forestia.</i></b>'
             f'<span class="strip-sub">2 &amp; 3 BHK homes and retail shops &middot; Total value from <strong>{inr(COST[0][2])}*</strong></span><u>Enquire Now</u></span></button></li>')
    v3 = "".join(f'<figure class="v3-card rv"><button type="button" class="zoom" data-zoom="/images/plans/{f}.webp" data-alt="{E(A(d), True)}" aria-label="Tap to enlarge: {E(t, True)}">'
                 f'{img(f"/images/plans/{f}.webp", A(d), sizes="(min-width: 900px) 46vw, 92vw")}<span class="zoom-hint">{ic("zoom")}Tap to enlarge</span></button>'
                 f'<figcaption><strong>{t}</strong><button type="button" class="btn btn-gold btn-sm" data-open-modal data-plan="{k}">Enquire for {k}</button></figcaption></figure>'
                 for f, t, d, k in [("isometric-view-2bhk", "2 BHK 3D view", "3D isometric view of the 2 BHK home", "2 BHK"), ("isometric-view-3bhk", "3 BHK 3D view", "3D isometric view of the 3 BHK home", "3 BHK")])
    glc = "".join(f'<li class="gl-card"><a href="{guide_path(x)}"><span class="gl-im">{blog_img(x, "(min-width: 1024px) 360px, 90vw")}</span>'
                  f'<span class="gl-tx"><strong>{E(x["title"])}</strong><span>{E(x["desc"])}</span><span class="gl-foot"><small>{read_min(x)} min read</small><b>Read guide {ic("arrow")}</b></span></span></a></li>' for x in gl)
    gs = {x["slug"]: x for x in GUIDES}
    _d = {n: v for _c, rows in DISTANCES for n, v in rows}
    _u1, _u4 = UNITS["741"], UNITS["904"]
    _ig = lambda sl: guide_path(gs[sl]) if sl in gs else "/blog/"
    _cards = [
        ("Price range", f"{inr(COST[0][2])} to {inr(COST[3][2])}", f"Total value on the developer's cost sheet, from the {COST[0][1]} sq ft 2 BHK to the {COST[3][1]} sq ft 3 BHK. Ask what is added on top.", "the-forestia-price-and-cost-sheet", "Read the cost sheet guide"),
        ("Carpet area", f"{_u1['total'][1]:.0f} vs {_u1['flat'][1]:.0f} sq ft", f"The 741 sq ft plan counts a sit-out and a dry balcony; its RERA flat carpet is {_u1['flat'][1]:.0f} sq ft. Compare homes on the same area.", "carpet-area-vs-flat-carpet-the-forestia", "Carpet vs flat carpet"),
        ("Work within reach", f"{_d['Bhosari MIDC']} km", f"Bhosari MIDC and Talawade IT Park are each about {_d['Bhosari MIDC']} km away on the developer's chart; Alandi Markal and Pimpri MIDC about {_d['Pimpri MIDC']} km.", "jobs-and-industrial-areas-near-chikhali", "Jobs and industrial areas"),
        ("Schools and colleges", f"{_d['Sterling School']} km", f"Sterling School is about {_d['Sterling School']} km, COEP {_d['COEP']} km and Sri Sri Ravishankar Vidya Mandir {_d['Sri Sri Ravishankar Vidya Mandir']} km, per the chart.", "schools-colleges-and-hospitals-near-chikhali", "Schools, colleges and hospitals"),
        ("Roads and transit", f"{_d['Pune-Nashik Highway']} km", f"The Pune-Nashik Highway is about {_d['Pune-Nashik Highway']} km and the bus stand {_d['Bus stand']} km; Pimpri metro {_d['Metro station, Pimpri']} km and the airport {_d['Airport']} km.", "getting-around-chikhali", "Getting around Chikhali"),
        ("Still to confirm", "Possession date", f"The brochure gives no possession date. Verify MahaRERA {RERA_NO} on the MahaRERA website and ask for the date in writing.", "the-forestia-possession-date", "Possession date guide"),
    ]
    insights = "".join(f'<li class="ins-card rv"><small>{t}</small><strong>{v}</strong><p>{E(d)}</p><a href="{_ig(sl)}">{lbl}{ic("arrow")}</a></li>' for t, v, d, sl, lbl in _cards)
    quick = "".join(f'<a href="{guide_path(gs[s])}">{n}</a>' for n, s in [("Overview", "the-forestia-overview"), ("Price and cost sheet", "the-forestia-price-and-cost-sheet"), ("Floor plans", "the-forestia-floor-plans"),
                                                                       ("RERA details", "the-forestia-rera-details"), ("2 BHK", "2-bhk-flats-in-chikhali-pune"), ("3 BHK", "3-bhk-flats-in-chikhali-pune"),
                                                                       ("Amenities", "the-forestia-amenities"), ("Retail shops", "the-forestia-retail-shops"), ("Near Talawade IT Park", "flats-near-talawade-it-park-chikhali")] if s in gs)

    body = f"""<body>
{SPRITE}
{header()}
<div class="progress" id="progress" aria-hidden="true"></div>
<main id="main">
<section class="hero" aria-labelledby="heroTitle">
  <div class="hero-bg hero-pattern" aria-hidden="true">{img("/images/project/forest-mist.webp", "Misty forest landscape around The Forestia, Chikhali, Pune", cls="hero-forest", sizes="100vw", eager=True)}<span class="hero-forest-shade"></span></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="badge-pill"><span class="pulse" aria-hidden="true"></span>2 &amp; 3 BHK &middot; Chikhali, Pune</p>
      <h1 id="heroTitle"><span class="h1-a">The Forestia Chikhali</span> <span class="h1-b">Pune</span> <span class="h1-c">Live Exotic. Live Forestia. 2 &amp; 3 BHK Homes</span></h1>
      <p class="tagline">Exotic homes and retail shops, by {DEV}</p>
      <ul class="hero-points">
        <li>{ic("building")}<span>2 &amp; 3 BHK<br>741 – 904 sq.ft.</span></li>
        <li>{ic("sparkle")}<span>30+ Lifestyle<br>Amenities</span></li>
        <li>{ic("land")}<span>2 Acres<br>3 Towers</span></li>
      </ul>
      <div class="price-box"><small>Total value from</small><strong>{inr(COST[0][2])}*</strong></div>
      <div class="hero-actions">
        <button class="btn btn-gold" data-open-modal>Enquire Now{ic("arrow")}</button>
        <button class="btn btn-ghost" data-open-modal data-plan="2 BHK">{ic("file")}Get Cost Sheet</button>
      </div>
    </div>
    <div class="card form-card hero-form">{form("hero", "heroForm", "Request Call Back", title='Get <span class="hl">Price</span> &amp; Brochure')}</div>
  </div>
</section>

<div class="container"><ul class="trust-strip rv">
  <li>{ic("building")}<span><small>By</small>Splendid Prestige Pro LLP</span></li>
  <li>{ic("pin")}<span><small>Location</small>Chikhali</span></li>
  <li class="hl-cell">{ic("calendar")}<span><small>Status</small>Enquiries Open</span></li>
</ul></div>

<section class="section tight promo" id="offers-ads" aria-label="The Forestia advertisements"><div class="container">
  <ul class="promo-row rv" aria-label="{NAME} advertisements">{promo}</ul>
</div></section>

<section class="section tight" id="highlights" aria-labelledby="hlTitle"><div class="container">
  <h2 id="hlTitle" class="title-line rv"><span>Key <span class="hl">Highlights</span></span></h2>
  <ul class="stats rv">
    <li>{ic("land")}<strong data-count>2</strong><span>Acres</span></li>
    <li>{ic("towers")}<strong data-count>3</strong><span>Towers of 21 floors</span></li>
    <li>{ic("building")}<strong data-count>5</strong><span>Wings</span></li>
    <li>{ic("sparkle")}<strong data-count>30+</strong><span>Amenities</span></li>
  </ul>
</div></section>

<section class="section band" id="configurations" aria-labelledby="configTitle"><div class="container">
  <h2 id="configTitle" class="section-title light rv">Configuration <span class="hl">&amp; Areas in Chikhali</span></h2>
  <p class="lead light rv">Two home types: 2 BHK of 741 to 779 sq.ft. and 3 BHK of 903 to 904 sq.ft. total carpet area. Ask the sales team for the current cost sheet.</p>
  <div class="price-list">{cards}</div>
  <div class="cost-wrap rv">{cost_table()}</div>
  <p class="note light rv">*Total carpet area includes the sit-out and dry balcony; the flat carpet area as per RERA is shown separately. Areas are as printed on the developer's unit plans. <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">How to read the cost sheet</a> &middot; <a href="/blog/the-forestia/2-bhk-flats-in-chikhali-pune/">2 BHK</a> &middot; <a href="/blog/the-forestia/3-bhk-flats-in-chikhali-pune/">3 BHK</a></p>
</div></section>

<section class="section alt" id="overview" aria-labelledby="overviewTitle"><div class="container">
  <h2 id="overviewTitle" class="section-title rv">{NAME} <span class="hl">Project Overview</span></h2>
  <div class="overview single rv"><div class="ov-text">
    <p>{NAME} is a residential project by <strong>{DEV}</strong> in <strong>Chikhali, Pune</strong>. People also search for it as The Forestia Pune or Splendid Prestige The Forestia. The brochure describes a 2-acre development with 3 towers of 21 floors, 5 wings, 2 BHK and 3 BHK homes, retail shops and 30+ amenities, under the line "Live Exotic. Live Forestia."</p>
    <p>The towers are set among forest-style landscaping, with a swimming pool, a clubhouse, a jungle-themed play zone and a rooftop level with a stargazing deck, an amphitheatre and a library. The retail layout shows 18 shops along the road. Read the full <a href="/blog/the-forestia/the-forestia-overview/">project overview</a>.</p>
    <p>The MahaRERA registration number is <strong>{RERA_NO}</strong>. The brochure does not state a possession date, so please ask the sales team for it in writing before you pay any token.</p>
  </div></div>
  <ul class="feature-row rv">
    <li>{ic("building")}<strong>2 BHK Homes</strong><span>741 &ndash; 779 sq.ft.</span></li>
    <li>{ic("towers")}<strong>3 BHK Homes</strong><span>903 &ndash; 904 sq.ft.</span></li>
    <li>{ic("store")}<strong>Retail Shops</strong><span>18 on the layout</span></li>
    <li>{ic("land")}<strong>2 Acres</strong><span>3 Towers</span></li>
  </ul>
</div></section>

<section class="section" id="plans" aria-labelledby="plansTitle"><div class="container">
  <h2 id="plansTitle" class="section-title rv">Floor <span class="hl">Plans</span></h2>
  <div class="plan-grid rv">{plans_html}</div>
  <p class="note rv">Ask the sales team for the plan of the exact flat. Every plan prints the flat carpet area as per RERA, a sit-out, a dry balcony and a total carpet area. See <a href="/blog/the-forestia/the-forestia-floor-plans/">home types and areas</a> and the <a href="/blog/floor-plans/">floor plan guides</a>.</p>
</div></section>

<section class="section alt" id="views3d" aria-labelledby="v3Title"><div class="container">
  <h2 id="v3Title" class="section-title rv">3D Floor <span class="hl">Views</span></h2>
  <p class="lead rv">Isometric 3D views of the 2 BHK and 3 BHK homes, with the living room, balcony, kitchen, bedrooms and toilets laid out as in the developer's brochure.</p>
  <div class="v3-grid">{v3}</div>
  <p class="note rv">Read <a href="/blog/the-forestia/the-forestia-floor-plans/">home types and areas</a>.</p>
</div></section>

<section class="section alt" id="amenities" aria-labelledby="amenTitle"><div class="container">
  <h2 id="amenTitle" class="section-title rv"><span class="hl">30+</span> Amenities at {NAME}</h2>
  <ul class="amenity-grid rv">{amg}</ul>
  <p class="note rv">The developer lists 30+ amenities; these are highlights. The final list follows the sanctioned plans. See the full list on the <a href="/blog/the-forestia/the-forestia-amenities/">amenities page</a>.</p>
</div></section>

<section class="section band" id="gallery" aria-labelledby="galleryTitle"><div class="container">
  <h2 id="galleryTitle" class="section-title light rv">Project <span class="hl">Gallery</span></h2>
  <p class="lead light rv">Walk through the towers, the pool, the clubhouse, the rooftop and the play zones as the developer shows them.</p>
  <div class="gallery-scroll gx rv">{g6}</div>
  <p class="g-hint light" aria-hidden="true">Swipe to see more &rarr;</p>
  <p class="note light rv">Tap any image to enlarge.</p>
</div></section>

<section class="section alt" id="location" aria-labelledby="locTitle"><div class="container">
  <h2 id="locTitle" class="section-title rv">Location &amp; <span class="hl">Connectivity</span></h2>
  <div class="loc-grid">
    <div class="rv">
      <p class="loc-head">{ic("pin")}Chikhali, Pune</p>
      <address class="loc-addr">{ADDRESS}</address>
      <p class="note">Category-wise distances are below, as the developer lists them. Use Google Maps for current travel times. Read <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</p>
      <a class="btn btn-outline btn-sm" href="{MAPLINK}" target="_blank" rel="noopener">{ic("map")}View on Google Maps</a>
    </div>
    <div class="map-wrap rv" id="mapWrap" data-src="https://www.google.com/maps?q={LOCMAP_Q}&amp;output=embed">
      <button class="map-placeholder" type="button" id="loadMap"><span class="ic-badge lg">{ic("map")}</span><strong>Chikhali, Pune</strong><small>Tap to load the map</small></button>
    </div>
  </div>
  <h3 class="dt-title rv">Distances from {NAME}</h3>
  {distance_tabs()}
</div></section>

<section class="section tight" id="rera" aria-labelledby="devTitle"><div class="container">
  <h2 id="devTitle" class="section-title rv">About the <span class="hl">Developer</span></h2>
  <div class="dev-card rv">
    <div class="dev-brand"><img class="dev-logo" src="/images/logo/forestia-logo.webp" width="360" height="282" alt="The Forestia Chikhali, Pune: project logo" loading="lazy"><strong>{DEV}</strong></div>
    <p>{NAME} is a project by {DEV}, with Housing Mantra named as strategic partner in the brochure. Please verify the project's MahaRERA registration number on the MahaRERA website before paying any token.</p>
    <p class="dev-rera">{ic("shield")}<span><small>MahaRERA Reg. No.</small><strong>{RERA_NO}</strong></span><a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener">Verify{ic("arrow")}</a></p>
  </div>
</div></section>

<section class="section tight" id="insights" aria-labelledby="insTitle"><div class="container">
  <p class="gl-eyebrow rv">At a glance</p>
  <h2 id="insTitle" class="section-title rv">Project <span class="hl">Insights</span></h2>
  <p class="gl-sub rv">The numbers that matter most, taken from the developer's cost sheet and location chart. Distances are approximate.</p>
  <ul class="ins-grid">{insights}</ul>
</div></section>

<section class="section guides" id="guides" aria-labelledby="guidesTitle"><div class="container">
  <p class="gl-eyebrow rv">Free Buyer Guides</p>
  <h2 id="guidesTitle" class="section-title rv">Chikhali <span class="hl">Buyer Guides</span></h2>
  <p class="gl-sub rv">Plain, practical reads on the home types, the cost sheet and the locality, so you can decide with confidence.</p>
  <div class="gl-nav" data-gl-nav><small>Swipe or use the arrows &middot; {len(gl)} guides</small><button type="button" data-gl="-1" aria-label="Previous guides">&lsaquo;</button><button type="button" data-gl="1" aria-label="Next guides">&rsaquo;</button></div>
  <ul class="guide-links" tabindex="0" aria-label="Buyer guides, scroll sideways">{glc}</ul>
  <p class="gl-quick rv">{quick}</p>
  <p class="guide-more rv"><a class="btn btn-gold" href="/blog/">Explore all guides {ic("arrow")}</a></p>
</div></section>

<section class="section tight" id="faq" aria-labelledby="faqTitle"><div class="container narrow">
  <h2 id="faqTitle" class="section-title rv">Frequently Asked <span class="hl">Questions</span></h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="cta" id="contact" aria-labelledby="contactTitle"><div class="container"><div class="cta-box rv"><div class="cta-bg" aria-hidden="true"></div><div class="cta-inner">
  <h2 id="contactTitle">Book a <span class="hl">Site Visit Today</span></h2>
  <p class="cta-sub">Get the current cost sheet and brochure. Our sales team will call you back.</p>
  <p class="cta-sub">Relationship manager: <strong>{RM_NAME}</strong> &middot; <a href="{TEL}">{RM_PHONE_DISPLAY}</a></p>
  {form("contact", "contactForm", "Enquire Now")}
  <div class="cta-quick"><a href="{TEL}" data-config-phone data-open-modal data-intent="call">{ic("phone")}Call Now</a><button type="button" data-open-modal data-intent="whatsapp">{ic("whatsapp")}WhatsApp</button></div>
</div></div></div></section>
</main>
{footer()}
{modal_block()}
{scripts_home()}
</body></html>"""
    w("index.html", h + body)



def tables(b):
    n = [0]

    def wrap(_m):
        n[0] += 1
        return f'<div class="tw" tabindex="0" role="region" aria-label="Table {n[0]}, scrolls sideways on small screens"><table class="compare">'
    b = re.sub(r'<table class="tbl[^"]*">', wrap, b)
    return b.replace("</table>", "</table></div>")



def guide_page(i, g_):
    body = render_body(g_)
    path = guide_path(g_)
    cat_slug, cat_name, _ = CATS[g_["cat"]]
    heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc = "".join(f'<li><a href="#{a}">{t}</a></li>' for a, t in heads)
    tk = "".join(f"<li>{E(x)}</li>" for x in g_["takeaways"])
    others = [x for x in GUIDES if x["slug"] != g_["slug"]]
    rel = ([x for x in others if x["cat"] == g_["cat"]] + [x for x in others if x["cat"] != g_["cat"]])[:2]
    relh = "".join(gcard(x) for x in rel)
    prev = GUIDES[i - 1] if i > 0 else None
    nxt = GUIDES[i + 1] if i < len(GUIDES) - 1 else None
    pn = ""
    if prev:
        pn += f'<a class="prev" href="{guide_path(prev)}"><small>&larr; Previous guide</small><b>{E(prev["title"])}</b></a>'
    if nxt:
        pn += f'<a class="next" href="{guide_path(nxt)}"><small>Next guide &rarr;</small><b>{E(nxt["title"])}</b></a>'
    title = g_["title"]
    ld = [{"@context": "https://schema.org", "@graph": [
        org(),
        {"@type": "BlogPosting", "@id": DOMAIN + path + "#article", "headline": title[:110], "description": g_["desc"], "image": f"{DOMAIN}/images/blog/{g_['slug']}-og.jpg", "datePublished": TODAY, "dateModified": TODAY,
         "inLanguage": "en-IN", "mainEntityOfPage": DOMAIN + path, "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID}, "about": {"@id": DOMAIN + "/#residence"}, "isPartOf": {"@id": DOMAIN + "/#website"}},
        crumbs([("Home", "/"), ("Guides", "/blog/"), (cat_name, f"/blog/{cat_slug}/"), (title, path)])]}]
    if g_.get("faq"):
        ld[0]["@graph"].append({"@type": "FAQPage", "@id": DOMAIN + path + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g_["faq"]]})
    if g_["cat"] == "tool":
        ld[0]["@graph"].append({"@type": "WebApplication", "@id": DOMAIN + path + "#app", "name": title, "url": DOMAIN + path, "applicationCategory": "FinanceApplication", "operatingSystem": "Any",
                                "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": "en-IN", "publisher": {"@id": ORG_ID}})
    brandspan = "" if ("Forestia" in title) else f'<span class="h1-brand">{BRAND}</span> '
    h = head(title if len(title) <= 60 else title[:57] + "…", g_["desc"], path, ld, type_="article", blog=True, og_image=f"{DOMAIN}/images/blog/{g_['slug']}-og.jpg", og_alt=blog_alt(g_), **({"robots": "noindex, follow"} if g_.get("noindex") else {}))
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">
<div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; <a href="/blog/">Guides</a> &rsaquo; <a href="/blog/{cat_slug}/">{cat_name}</a></p>
<span class="tag-pill">{CAT_LABEL[g_["cat"]]}</span><h1>{brandspan}{E(title)}</h1><p class="dek">{E(g_["desc"])}</p>
<div class="metarow"><span>{read_min(g_)} min read</span><span>Updated {TODAY}</span><span>{SHORT}</span><button type="button" class="copybtn" data-copy>Copy link</button></div></div></section>
<div class="post-layout container"><article class="post-body">
<figure class="feat">{blog_img(g_, "(min-width: 1024px) 760px, 100vw", eager=True)}</figure>
<div class="takeaways"><p class="kt">Key takeaways</p><ul>{tk}</ul></div>
{body}
<h2 class="relh">Related guides</h2><div class="gcards two">{relh}</div>
<div class="pn">{pn}</div>
</article>
<aside class="side"><details class="toc"><summary>On this page</summary><ol>{toc}</ol></details>
<div class="sidecta"><h3>Interested in {NAME}?</h3><p>Get the current cost sheet, brochure and floor plans from the sales team.</p>
<a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></aside></div>
</main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script><script defer src="/js/lightbox.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def listing(path, title, desc, h1, dek, items, filt=False, crumb_name="Guides", parent=False):
    ld = [{"@context": "https://schema.org", "@graph": [org(), {"@type": "CollectionPage", "@id": DOMAIN + path + "#page", "url": DOMAIN + path, "name": title, "description": desc, "inLanguage": "en-IN", "isPartOf": {"@id": DOMAIN + "/#website"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": DOMAIN + guide_path(x), "name": x["title"]} for i, x in enumerate(items)]}},
          crumbs([("Home", "/")] + ([("Guides", "/blog/")] if parent else []) + [(crumb_name, path)])]}]
    chips = ""
    if filt:
        chips = ('<div class="chips2" role="group" aria-label="Filter guides"><button type="button" class="on" data-cat="all">All guides</button><button type="button" data-cat="project">Project pages</button>'
                 '<button type="button" data-cat="locality">Locality guides</button><button type="button" data-cat="buying">Buying guides</button><button type="button" data-cat="plans">Floor plans</button><button type="button" data-cat="amen">Amenity guides</button><button type="button" data-cat="topic">Chikhali flat guides</button><button type="button" data-cat="tool">Calculators</button></div><p class="count" aria-live="polite"></p>')
    search = '<label class="search"><span class="sr-only">Search guides</span><input id="q" type="search" placeholder="Search guides, e.g. cost sheet, RERA, schools" autocomplete="off"></label>' if filt else ""
    h = head(title, desc, path, ld, blog=True)
    crumbs_html = '<p class="crumbs"><a href="/">Home</a>' + (' &rsaquo; <a href="/blog/">Guides</a>' if parent else "") + f' &rsaquo; {crumb_name}</p>'
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero">
<div class="container">{crumbs_html}<h1>{h1}</h1><p class="dek">{dek}</p>{search}</div></section>
<div class="container listing">
{chips}
<div class="gcards">{"".join(gcard(x, "h2") for x in items)}</div>
<div class="empty">No guides match your search. Try a different word.</div>
<div class="band"><div><h2>Interested in {NAME}?</h2><p>Get the current cost sheet, brochure and floor plans.</p></div><div class="acts"><a class="btn btn-gold" href="/#contact">Get price &amp; brochure</a><a class="btn btn-outline-light" href="{TEL}" data-config-phone>Call Now</a></div></div>
</div></main><button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/config.js?v={VER}"></script><script defer src="/js/blog.js?v={VER}"></script><script defer src="/js/lightbox.js?v={VER}"></script>
</body></html>"""
    w(path.strip("/") + "/index.html", h + page)


def sitemap_html():
    path = "/sitemap/"
    sec = "".join(f'<h2>{CATS[c][1]}</h2><ul>' + "".join(f'<li><a href="{guide_path(x)}">{E(x["title"])}</a></li>' for x in GUIDES if x["cat"] == c) + "</ul>" for c in LIVE_CATS())
    ld = [{"@context": "https://schema.org", "@graph": [org(), crumbs([("Home", "/"), ("Site map", path)])]}]
    h = head(f"Site Map | {NAME}", f"All pages of the {NAME} website: home, cost sheet, home types, RERA details, amenities and locality guides.", path, ld, blog=True)
    page = f"""<body class="blog">
<div id="rp" aria-hidden="true"></div>
{header(True)}
<main id="main">
<section class="bhero"><div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; Site map</p><h1>Site map: {BRAND}</h1><p class="dek">Every page on this website, in one place.</p></div></section>
<div class="container listing"><div class="post-body">
<h2>Main pages</h2><ul><li><a href="/">{BRAND}, home</a></li><li><a href="/blog/">All guides</a></li><li><a href="/blog/the-forestia/">Project pages</a></li><li><a href="/blog/locality/">Locality guides</a></li><li><a href="/blog/buying-guides/">Buying guides</a></li></ul>
{sec}</div></div></main>
<button id="toTop" type="button" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button><div id="toast" role="status"></div>
{footer(True)}
<script defer src="/js/blog.js?v={VER}"></script><script defer src="/js/lightbox.js?v={VER}"></script>
</body></html>"""
    w("sitemap/index.html", h + page)


def utility_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    for path, fn, t, d, h1, dek in (("/thank-you/", "thank-you/index.html", f"Thank You | {NAME}", f"Thank you for your enquiry about {SHORT}, Pune.", "Thank you", f"We have received your enquiry for {SHORT}. The sales team will contact you shortly with the price list and brochure."),
                                     ("/404.html", "404.html", f"Page Not Found | {NAME}", "The page you are looking for could not be found.", "Page not found", "This page does not exist or has moved.")):
        hh = head(t, d, path, ld, robots="noindex, nofollow" if "thank" in path else "noindex, follow", blog=True)
        w(fn, hh + f"""<body class="blog"><div id="rp" aria-hidden="true"></div>{header(True)}
<main id="main"><section class="bhero"><div class="container"><h1>{h1}</h1><p class="dek">{dek}</p><p><a class="btn btn-gold" href="/">Back to the home page</a> <a class="btn btn-outline-light" href="/blog/">Browse guides</a></p></div></section></main>
{footer(True)}<script defer src="/js/blog.js?v={VER}"></script><script defer src="/js/lightbox.js?v={VER}"></script></body></html>""")


def legal_pages():
    ld = [{"@context": "https://schema.org", "@graph": [org()]}]
    for path, (t, d, body) in (("/about/", legal.ABOUT), ("/privacy-policy/", legal.PRIVACY), ("/cookie-policy/", legal.COOKIE)):
        title = f"{t} | {BRAND}"
        if len(title) > 60:
            title = f"{t} | The Forestia"
        hh = head(title, d[:160], path, ld, blog=True)
        heads = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        toc = "".join(f'<li><a href="#{a}">{x}</a></li>' for a, x in heads)
        w(path.strip("/") + "/index.html", hh + f"""<body class="blog"><div id="rp" aria-hidden="true"></div>{header(True)}
<main id="main"><section class="bhero"><div class="container"><p class="crumbs"><a href="/">Home</a> &rsaquo; {t}</p><h1>{t}: {BRAND}</h1><p class="dek">{E(d)}</p><div class="metarow"><span>Updated {TODAY}</span></div></div></section>
<div class="post-layout container"><article class="post-body">{body}</article>
<aside class="side"><details class="toc" open><summary>On this page</summary><ol>{toc}</ol></details></aside></div></main>
{footer(True)}<script defer src="/js/blog.js?v={VER}"></script><script defer src="/js/lightbox.js?v={VER}"></script></body></html>""")


def lastmods(urls):
    """Honest <lastmod>: a page's date changes only when its content changes (dates and ?v= versions are ignored in the hash).
    State lives in scripts/lastmod.json. The page's own dateModified and 'Updated' text are rewritten to match."""
    import hashlib
    mf = os.path.join(ROOT, "scripts", "lastmod.json")
    old = json.load(open(mf)) if os.path.exists(mf) else {}
    new, out = {}, {}
    for u in urls:
        fp = os.path.join(ROOT, u.strip("/"), "index.html") if u != "/" else os.path.join(ROOT, "index.html")
        h = open(fp, encoding="utf8").read()
        norm = re.sub(r"\?v=[0-9a-f]+", "", re.sub(r"20\d\d-\d\d-\d\d", "", h))
        dg = hashlib.md5(norm.encode()).hexdigest()
        prev = old.get(u)
        date = prev["date"] if prev and prev["hash"] == dg else TODAY
        new[u] = {"hash": dg, "date": date}
        out[u] = date
        if date != TODAY:
            h2 = re.sub(r"20\d\d-\d\d-\d\d", lambda m: date if m.group(0) == TODAY else m.group(0), h)
            if h2 != h:
                open(fp, "w", encoding="utf8").write(h2)
    json.dump(new, open(mf, "w"), indent=0, sort_keys=True)
    return out


def static_files():
    urls = ["/", "/blog/"] + [f"/blog/{CATS[c][0]}/" for c in LIVE_CATS()] + [guide_path(x) for x in GUIDES if not x.get("noindex")] + ["/sitemap/", "/about/", "/privacy-policy/", "/cookie-policy/"]
    lm = lastmods(urls)
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{lm[u]}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    ks = [("Home", "/"), ("Overview", "/blog/the-forestia/the-forestia-overview/"), ("Price and cost sheet", "/blog/the-forestia/the-forestia-price-and-cost-sheet/"), ("Home types and areas", "/blog/the-forestia/the-forestia-floor-plans/"),
          ("RERA details", "/blog/the-forestia/the-forestia-rera-details/"), ("Amenities", "/blog/the-forestia/the-forestia-amenities/"),
          ("All guides", "/blog/"), ("Floor plans by type and area", "/blog/floor-plans/"), ("Amenity guides", "/blog/amenity-guides/"), ("Locality guides", "/blog/locality/"), ("Chikhali flat guides", "/blog/chikhali-flat-guides/"), ("About this site", "/about/")]
    w("llms.txt", f"# {NAME}\n\n> {NAME} by {DEV}: 2 and 3 BHK homes and retail shops in Chikhali, Pune. Areas come from the developer's brochure; prices are the total package from the developer's cost sheet; the brochure states no possession date, so verify it in writing. MahaRERA: {RERA_NO}.\n\n## Key pages\n\n" + "\n".join(f"- [{n}]({DOMAIN}{p})" for n, p in ks) + "\n")
    w("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    w("manifest.webmanifest", json.dumps({"name": SHORT, "short_name": NAME, "start_url": "/", "display": "standalone", "background_color": "#ffffff", "theme_color": THEME,
                                          "icons": [{"src": "/images/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/images/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2))
    w(".htaccess", open(os.path.join(ROOT, "scripts", "htaccess.tpl")).read().replace("@@HOST@@", DOMAIN.split("//")[1]))
    return len(urls)


if __name__ == "__main__":
    home()
    for i, g_ in enumerate(GUIDES):
        guide_page(i, g_)
    listing("/blog/", f"{NAME} Guides | Pune", f"Guides for {NAME}: cost sheet, home types, RERA, amenities, commute, schools, hospitals and buying advice.", f"{NAME} guides", "Project pages, floor plans, amenity and locality guides and buying advice for homes at Chikhali, Pune. Search or filter by topic.", GUIDES, filt=True)
    for c, (slug, name, d) in CATS.items():
        if c not in LIVE_CATS():      # a category with no live guide yet gets no hub page (it would be an orphan)
            hub = os.path.join(ROOT, "blog", slug)
            if os.path.isdir(hub):
                import shutil
                shutil.rmtree(hub)
            continue
        listing(f"/blog/{slug}/", f"{name} | {NAME}", d[:160], f"{name}: {BRAND}", d, [x for x in GUIDES if x["cat"] == c], crumb_name=name, parent=True)
    sitemap_html()
    utility_pages()
    legal_pages()
    import shutil
    for g_ in UNPUBLISHED:      # a guide that is not due yet has no page, even if an earlier build wrote one
        d = os.path.join(ROOT, "blog", CATS[g_["cat"]][0], g_["slug"])
        if os.path.isdir(d):
            shutil.rmtree(d)
    print("built; sitemap urls:", static_files(), "| scheduled, not yet live:", len(UNPUBLISHED))
