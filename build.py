#!/usr/bin/env python3
"""Stamps out the static HTML pages for the Hudson Valley Drywall site.
Run: python3 tools/build.py  (regenerates the HTML pages in the repo root)"""
import json
import os
import re
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://www.hvdrywall.com/"
FONTS = ("https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..800"
         "&family=Public+Sans:wght@400;500;600;700&display=swap")

with open(os.path.join(ROOT, "data/site.json")) as f:
    SITE = json.load(f)
with open(os.path.join(ROOT, "data/projects.json")) as f:
    PROJECTS = json.load(f)

PHONE = SITE["phone"]
PHONE_HREF = "tel:+1" + re.sub(r"\D", "", PHONE)
EMAIL = SITE["email"]
CITY = SITE["city"]

MARK = '<img class="mark" src="Images/logo-mark.png" alt="" height="40">'
FAVICON_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" stroke-width="3">'
               '<rect width="32" height="32" rx="6" fill="#103818"/>'
               '<path d="M5 7h22M5 25h22" stroke="#f3ecd9"/><path d="M10 10v12M16 10v12M22 10v12" stroke="#d0a860"/></svg>')
FAVICON = "data:image/svg+xml," + urllib.parse.quote(FAVICON_SVG)
CHEV_DOWN = '<svg viewBox="0 0 14 14" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M2 5l5 5 5-5"/></svg>'
CHEV_RIGHT = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 3l7 7-7 7"/></svg>'
ICON_LEFT = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M13 3L6 10l7 7"/></svg>'
ICON_RIGHT = CHEV_RIGHT
ICON_CLOSE = '<svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 4l12 12M16 4L4 16"/></svg>'

SERVICES = [
    dict(
        id="framing", name="Metal framing",
        short="Stud and track partitions, soffits and bulkheads",
        lead="Cold-formed steel framing for the walls, soffits and ceilings every interior is built on.",
        bullets=["Interior stud and track partitions", "Soffits, bulkheads and furring", "Ceiling framing",
                 "Structural stud, floor joist and roof joist framing"],
        spec=("CSI sections: 05 40 00 Cold-Formed Metal Framing, 05 41 00 Structural Metal Stud Framing, "
              "05 42 13 Cold-Formed Metal Floor Joist Framing, 05 42 23 Cold-Formed Metal Roof Joist Framing."),
    ),
    dict(
        id="drywall", name="Drywall",
        short="Hanging and finishing for new and alteration work",
        lead="Hanging and finishing for commercial and residential interiors, from new construction to alterations.",
        bullets=["New construction and tenant build-outs", "Alteration and renovation work",
                 "Commercial and residential interiors"],
        spec="CSI section: 01 35 16 Alteration Project Procedures.",
    ),
    dict(
        id="ceilings", name="Acoustical ceilings",
        short="Grid, tile and fabric-wrapped systems",
        lead="Suspended acoustical ceilings and fabric ceiling systems for offices, banks, restaurants and retail.",
        bullets=["Suspended acoustical grid and tile", "Fabric-wrapped ceiling panels", "Stretched-fabric ceiling systems"],
        spec="CSI sections: 09 54 43 Stretched-Fabric Ceiling Systems, 09 54 46 Fabric-Wrapped Ceiling Panels.",
    ),
    dict(
        id="doors-hardware", name="Doors and hardware",
        short="Frames, doors and hardware installed",
        lead="Door frames, doors and finish hardware installed as part of the interior package.",
        bullets=["Frames and doors", "Hardware installation"],
        spec="",
    ),
    dict(
        id="millwork", name="Millwork",
        short="Small millwork packages",
        lead="Small millwork packages that tie into the rest of your interior scope.",
        bullets=["Small millwork packages", "Pairs with the framing, drywall and ceiling scope on the same job"],
        spec="",
    ),
]

TEAM = [
    ("Vinny Kelly", "President", "Vinny.jpg"),
    ("Joseph Kelly", "Vice President", "Joey.jpeg"),
    ("Joe Kelly", "Project Executive", "Joe Kelly.JPG"),
    ("Lisa Kelly", "Office Manager", "Lisa.jpg"),
]


def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


def photo(path, alt, ratio=None, eager=False):
    name = os.path.basename(path)
    src = urllib.parse.quote(path, safe="/")
    style = f' style="--ratio:{ratio}"' if ratio else ""
    lazy = "" if eager else ' loading="lazy"'
    return (f'<span class="ph" data-file="{esc(name)}"{style}><img src="{esc(src)}" alt="{esc(alt)}"{lazy} decoding="async"></span>')


def nav(current):
    def cur(page):
        return ' aria-current="page"' if page == current else ""

    services_items = "".join(
        f'<a href="services.html"><span class="m-name">{esc(s["name"])}</span></a>'
        for s in SERVICES)
    markets = [("Office buildings", "market-office-building"), ("Restaurants", "market-restaurant"),
               ("Banks", "market-bank"), ("Retail stores", "market-retail-store")]
    scopes = [("Metal framing", "scope-metal-framing"), ("Drywall", "scope-drywall"),
              ("Acoustical ceilings", "scope-acoustical-ceilings")]
    mk = "".join(f'<a href="Projects.html#{h}"><span class="m-name">{esc(n)}</span></a>' for n, h in markets)
    sc = "".join(f'<a href="Projects.html#{h}"><span class="m-name">{esc(n)}</span></a>' for n, h in scopes)
    return f'''<header class="site-header" data-header>
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="Hudson Valley Drywall, home">{MARK}<span>Hudson Valley Drywall</span></a>
    <button class="menu-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="site-nav"><span class="t-open">Menu</span><span class="t-close">Close</span></button>
    <nav class="nav" id="site-nav" data-nav aria-label="Main">
      <ul>
        <li class="has-menu"><button class="trigger" type="button" data-menu-trigger aria-expanded="false">Services {CHEV_DOWN}</button>
          <div class="menu">{services_items}</div></li>
        <li class="has-menu"><button class="trigger" type="button" data-menu-trigger aria-expanded="false">Projects {CHEV_DOWN}</button>
          <div class="menu menu-wide"><div class="menu-grid">
            <div><div class="m-group">By market</div>{mk}</div>
            <div><div class="m-group">By scope</div>{sc}</div>
            <a class="menu-all" href="Projects.html"><span class="m-name">All projects</span></a>
          </div></div></li>
        <li><a href="about.html"{cur("about")}>About</a></li>
        <li><a href="contact.html"{cur("contact")}>Contact</a></li>
        <li class="nav-cta"><a class="btn btn-primary" href="contact.html#bid">Request a bid</a></li>
      </ul>
    </nav>
  </div>
</header>'''


def footer():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a href="index.html" aria-label="Hudson Valley Drywall, home"><img class="foot-logo" src="Images/logo.png" alt="Hudson Valley Drywall" width="160" height="97"></a>
        <p style="margin-top:1rem">Family-owned commercial and residential interior contractor in <span data-site="city">{esc(CITY)}</span>. Fully insured.</p>
      </div>
      <div><h3>Pages</h3><ul>
        <li><a href="services.html">Services</a></li>
        <li><a href="Projects.html">Projects</a></li>
        <li><a href="about.html">About</a></li>
        <li><a href="contact.html">Contact</a></li></ul></div>
      <div><h3>Contact</h3><ul>
        <li><a data-site="phone" data-site-href="phone" href="{PHONE_HREF}">{esc(PHONE)}</a></li>
        <li><a data-site="email" data-site-href="email" href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></li>
        <li data-site="city">{esc(CITY)}</li>
        <li><a href="https://www.instagram.com/hudsonvalleydrywallny/" target="_blank" rel="noopener">Instagram</a></li></ul></div>
    </div>
    <p class="fine">&copy; <span data-year>2026</span> Hudson Valley Drywall. All rights reserved.</p>
  </div>
</footer>
<div class="mobile-bar"><a class="btn btn-ghost" data-site-href="phone" href="{PHONE_HREF}">Call us</a><a class="btn btn-primary" href="contact.html#bid">Request a bid</a></div>'''


def band(title="Send us the plans.", text="Tell us about the project and we will come back with a bid."):
    return f'''<section class="band">
  <div class="wrap band-grid">
    <div><h2>{esc(title)}</h2><p>{esc(text)}</p></div>
    <div>
      <a class="phone-big" data-site="phone" data-site-href="phone" href="{PHONE_HREF}">{esc(PHONE)}</a>
      <div class="actions"><a class="btn btn-light" href="contact.html#bid">Request a bid</a></div>
      <p class="band-mail">Plans and specs: <a data-site="email" data-site-href="email" href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></p>
    </div>
  </div>
</section>'''


def head(title, desc, filename, extra=""):
    canon = BASE + ("" if filename == "index.html" else filename)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#103818">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="css/site.css">
{extra}<script src="js/site.js" defer></script>
</head>'''


def page(filename, current, title, desc, main, page_id, extra_head=""):
    html = (head(title, desc, filename, extra_head) + "\n<body>\n<a class=\"skip\" href=\"#main\">Skip to content</a>\n"
            + nav(current) + f'\n<main id="main" data-page="{page_id}">\n{main}\n</main>\n' + footer() + "\n</body>\n</html>\n")
    with open(os.path.join(ROOT, filename), "w") as f:
        f.write(html)


def json_ld():
    data = {
        "@context": "https://schema.org",
        "@type": "HomeAndConstructionBusiness",
        "name": "Hudson Valley Drywall",
        "url": BASE,
        "telephone": "+1-" + re.sub(r"\D", "", PHONE)[0:3] + "-" + re.sub(r"\D", "", PHONE)[3:6] + "-" + re.sub(r"\D", "", PHONE)[6:],
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": CITY.split(",")[0].strip(),
                    "addressRegion": "NY", "addressCountry": "US"},
        "areaServed": ["New York", "New Jersey", "Connecticut"],
    }
    return '<script type="application/ld+json">' + json.dumps(data) + "</script>\n"


def hero_svg():
    p = []
    p.append('<svg class="wall" viewBox="0 0 560 580" role="img" '
             'aria-label="Drawing of a steel stud wall with studs 16 inches on center and a drywall board being hung">')
    p.append('<path class="line draw" pathLength="1" style="--i:0" d="M40 80H520V92H40Z"/>')
    p.append('<path class="line draw" pathLength="1" style="--i:0" d="M40 508H520V520H40Z"/>')
    for i in range(8):
        cx = 70 + 60 * i
        p.append(f'<path class="line draw" pathLength="1" style="--i:{i + 1}" d="M{cx - 7} 92H{cx + 7}V508H{cx - 7}Z"/>')
    p.append('<g class="fade">')
    for i in range(8):
        cx = 70 + 60 * i
        for y in (170, 300, 430):
            p.append(f'<ellipse class="ko" cx="{cx}" cy="{y}" rx="3.2" ry="7"/>')
    p.append('</g>')
    # 16 inch on-center dimension
    p.append('<g class="fade">')
    p.append('<path class="dim" stroke-dasharray="3 3" d="M130 522V548M190 522V548"/>')
    p.append('<path class="dim" d="M130 556H190M130 549V563M190 549V563"/>')
    p.append('<text x="160" y="543" text-anchor="middle">16&#8243; O.C.</text>')
    # ceiling height dimension
    p.append('<path class="dim" d="M32 80V520M24 80H40M24 520H40"/>')
    p.append('<text transform="translate(19 300) rotate(-90)" text-anchor="middle">9&#8242;-0&#8243;</text>')
    p.append('<text x="63" y="68">Steel studs</text>')
    p.append('</g>')
    # drywall board
    p.append('<g class="board-g">')
    p.append('<rect class="board" x="250" y="92" width="180" height="416"/>')
    for x in (256, 310, 370, 424):
        for k in range(9):
            p.append(f'<circle class="screw" cx="{x}" cy="{118 + k * 46}" r="2.2"/>')
    p.append('<text class="board-note" x="430" y="68" text-anchor="end">4&#8242; &#215; 9&#8242; board</text>')
    p.append('</g>')
    p.append('</svg>')
    return "".join(p)


def services_rows():
    return "".join(
        f'<li><a class="row" href="services.html#{s["id"]}"><span class="r-name">{esc(s["name"])}</span>'
        f'<span class="r-desc">{esc(s["short"])}</span>{CHEV_RIGHT}</a></li>' for s in SERVICES)


def build_home():
    proof = [("Family owned", "The Kelly family, based in " + CITY + "."),
             ("Fully insured", "Commercial and residential work."),
             ("50+ years", "Combined experience on the team."),
             ("Tri-state", "New York, New Jersey and Connecticut.")]
    proof_html = "".join(f"<div><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>" for a, b in proof)
    markets_html = "".join(f"<li>{esc(m)}</li>" for m in SITE["markets"])
    main = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1>Metal framing, drywall and ceilings for commercial interiors.</h1>
      <p class="lede">Family owned in {esc(CITY)} and fully insured. Over 50 years of combined experience, working across the tri-state area.</p>
      <div class="actions"><a class="btn btn-primary" href="contact.html#bid">Request a bid</a><a class="btn btn-ghost" href="Projects.html">See our work</a></div>
      <p class="hero-meta">Or call <a data-site="phone" data-site-href="phone" href="{PHONE_HREF}">{esc(PHONE)}</a></p>
    </div>
    <div class="hero-art">{hero_svg()}</div>
  </div>
</section>
<div class="wrap"><dl class="proof">{proof_html}</dl></div>
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>What we install</h2><a class="link" href="services.html">All services</a></div>
    <ul class="rows">{services_rows()}</ul>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Recent work</h2><a class="link" href="Projects.html">All projects</a></div>
    <div class="work-grid feature" id="featured"><p class="empty">Loading projects.</p></div>
    <noscript><p><a class="link" href="Projects.html">See all projects</a></p></noscript>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><div><h2>Markets we work in</h2><p>Serving <span data-site="serviceArea">{esc(SITE["serviceArea"])}</span>.</p></div></div>
    <ul class="markets" data-markets>{markets_html}</ul>
  </div>
</section>
{band()}'''
    page("index.html", "home", "Hudson Valley Drywall | Metal framing, drywall and ceilings",
         "Family-owned commercial and residential interior contractor in Fishkill, NY. Metal framing, drywall, acoustical ceilings, doors and hardware, and millwork across the tri-state area.",
         main, "home", json_ld())


def build_services():
    blocks = []
    for s in SERVICES:
        bullets = "".join(f"<li>{esc(b)}</li>" for b in s["bullets"])
        spec = f'<p class="spec">{esc(s["spec"])}</p>' if s["spec"] else ""
        blocks.append(f'''<section class="svc" id="{s["id"]}">
  <div><h2>{esc(s["name"])}</h2></div>
  <div><p>{esc(s["lead"])}</p><ul class="checks">{bullets}</ul>{spec}</div>
</section>''')
    main = f'''<section class="page-head"><div class="wrap">
  <h1>What we install</h1>
  <p class="lede">Metal framing, drywall, acoustical ceilings, doors and hardware, and small millwork packages for commercial and residential interiors.</p>
</div></section>
<section class="section"><div class="wrap">{"".join(blocks)}</div></section>
{band("Have a project to price?", "Send the plans and scope and we will come back with a bid.")}'''
    page("services.html", "services", "Services | Hudson Valley Drywall",
         "Metal framing, drywall, acoustical ceilings, doors and hardware, and small millwork packages from Hudson Valley Drywall.",
         main, "services")


def build_projects():
    main = f'''<section class="page-head"><div class="wrap">
  <h1>Our work</h1>
  <p class="lede">Filter by market or scope, then open a project for photos and details.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter projects">
    <div class="filter-row"><span class="filter-label" id="lbl-sector">Market</span><div class="pills" id="pills-sector" role="group" aria-labelledby="lbl-sector"></div></div>
    <div class="filter-row"><span class="filter-label" id="lbl-scope">Scope</span><div class="pills" id="pills-scope" role="group" aria-labelledby="lbl-scope"></div></div>
  </div>
  <p class="count" id="count" aria-live="polite"></p>
  <div class="work-grid" id="grid"><p class="empty">Loading projects.</p></div>
  <noscript><p>Turn on JavaScript to filter projects, or call <a class="link" href="{PHONE_HREF}">{esc(PHONE)}</a>.</p></noscript>
</div></section>
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="m-title" hidden>
  <div class="modal-backdrop" data-close></div>
  <div class="modal-panel">
    <button type="button" class="icon-btn modal-close" data-close aria-label="Close project">{ICON_CLOSE}</button>
    <div class="modal-media" id="m-media"></div>
    <div class="modal-info">
      <h2 id="m-title"></h2>
      <p class="modal-sector" id="m-sector"></p>
      <dl class="facts" id="m-facts"></dl>
      <p id="m-summary"></p>
      <ul class="chips" id="m-chips"></ul>
      <a class="btn btn-primary" href="contact.html#bid">Request a bid</a>
    </div>
  </div>
</div>
{band()}'''
    page("Projects.html", "projects", "Projects | Hudson Valley Drywall",
         "Commercial interior projects by Hudson Valley Drywall: offices, restaurants, banks and retail, with metal framing, drywall and acoustical ceilings.",
         main, "projects")


def build_about():
    team = "".join(
        f'<li class="person">{photo("Images/" + img, name, "4 / 5")}<h3>{esc(name)}</h3><p>{esc(role)}</p></li>'
        for name, role, img in TEAM)
    main = f'''<section class="page-head"><div class="wrap">
  <h1>Family owned. Fully insured.</h1>
  <p class="lede">Hudson Valley Drywall is a family-owned commercial and residential construction company based in {esc(CITY)}.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <h2>Our family</h2>
    <p style="margin-top:1rem">Our company is continuing to grow and we are fully committed to our work. Your needs are our priorities, and we promise to always put our customers first.</p>
  </div>
  {photo("Images/Company.jpeg", "The Hudson Valley Drywall team", "4 / 3", True)}
</div></section>
<section class="section"><div class="wrap split">
  {photo("Images/HV Land.jpg", "Hudson Valley Drywall at work", "4 / 3")}
  <div>
    <h2>Growth and beyond</h2>
    <p style="margin-top:1rem">We specialize in metal framing, drywall, acoustical ceilings, doors and hardware, as well as small millwork packages. Our team has over 50 years of combined experience in the industry.</p>
    <p>We serve the tri-state area and look forward to helping you complete your project with quality craftsmanship, in a timely fashion, at a fair price.</p>
    <a class="link" href="services.html">See our services</a>
  </div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>The team</h2><p>Dedicated to quality and your success.</p></div>
  <ul class="team">{team}</ul>
</div></section>
{band()}'''
    page("about.html", "about", "About | Hudson Valley Drywall",
         "Hudson Valley Drywall is a family-owned, fully insured commercial and residential construction company in Fishkill, NY, with over 50 years of combined experience.",
         main, "about")


def build_contact():
    options = ["Metal framing", "Drywall", "Acoustical ceilings", "Doors and hardware", "Millwork", "Not sure yet"]
    opts = '<option value="">Choose one</option>' + "".join(f"<option>{esc(o)}</option>" for o in options)
    main = f'''<section class="page-head"><div class="wrap">
  <h1>Request a bid</h1>
  <p class="lede">Tell us about the project. You can also call, or email the plans and specs directly.</p>
</div></section>
<section class="section"><div class="wrap contact-grid">
  <form class="form" id="bid-form" action="#">
    <span id="bid"></span>
    <div class="two">
      <div class="field"><label for="f-name">Your name (required)</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" type="text" autocomplete="organization"></div>
    </div>
    <div class="two">
      <div class="field"><label for="f-email">Email (required)</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
    </div>
    <div class="two">
      <div class="field"><label for="f-type">What do you need?</label><select id="f-type" name="scope">{opts}</select></div>
      <div class="field"><label for="f-loc">Project location</label><input id="f-loc" name="location" type="text"></div>
    </div>
    <div class="field"><label for="f-msg">About the project (required)</label><textarea id="f-msg" name="message" required></textarea></div>
    <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
    <p class="status" id="form-status" role="status" tabindex="-1" hidden></p>
    <div><button class="btn btn-primary" type="submit">Send bid request</button></div>
  </form>
  <aside class="contact-side">
    <div><h3>Call us</h3><a class="big-phone" data-site="phone" data-site-href="phone" href="{PHONE_HREF}">{esc(PHONE)}</a><p data-site="hours">Normal business hours</p></div>
    <div><h3>Email plans and specs</h3><p><a data-site="email" data-site-href="email" href="mailto:{esc(EMAIL)}">{esc(EMAIL)}</a></p></div>
    <div><h3>Where we work</h3><p data-site="serviceArea">{esc(SITE["serviceArea"])}</p></div>
    <div><h3>Based in</h3><p data-site="city">{esc(CITY)}</p></div>
  </aside>
</div></section>'''
    page("contact.html", "contact", "Request a bid | Hudson Valley Drywall",
         "Request a bid from Hudson Valley Drywall in Fishkill, NY, or call (845) 202-7745.",
         main, "contact", json_ld())


def build_404():
    main = '''<section class="wrap center-page">
  <h1>Page not found</h1>
  <p>That page has moved or does not exist. Try the links below.</p>
  <div class="actions"><a class="btn btn-primary" href="index.html">Go to the home page</a><a class="btn btn-ghost" href="Projects.html">See our work</a></div>
</section>'''
    page("404.html", "", "Page not found | Hudson Valley Drywall", "Page not found.", main, "404")


def redirects():
    # Old page names from the previous site keep working.
    old = {
        "650Road.html": "Projects.html#650-from-road",
        "Jerico.html": "Projects.html#jericho-plaza-lobby",
        "Tower-Holdings-Group.html": "Projects.html#tower-holdings-group",
        "interior-work.html": "Projects.html",
        "current-work.html": "Projects.html",
        "portfolio-overview.html": "Projects.html",
        "portfolio-item.html": "Projects.html",
    }
    for name, target in old.items():
        html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Redirecting</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="refresh" content="0; url={target}">
<link rel="canonical" href="{BASE}{target}">
<meta name="robots" content="noindex">
<script>location.replace("{target}");</script></head>
<body><p>This page moved. <a href="{target}">Continue to the new page</a>.</p></body></html>
'''
        with open(os.path.join(ROOT, name), "w") as f:
            f.write(html)


def extras():
    pages = ["", "services.html", "Projects.html", "about.html", "contact.html"]
    urls = "".join(f"  <url><loc>{BASE}{p}</loc></url>\n" for p in pages)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    names = []
    for p in PROJECTS:
        for im in p.get("images", []):
            names.append(os.path.basename(im))
    names += [t[2] for t in TEAM] + ["Company.jpeg", "HV Land.jpg"]
    with open(os.path.join(ROOT, "Images", "README.txt"), "w") as f:
        f.write("PUT YOUR PHOTOS IN THIS FOLDER\n\n"
                "The site is already wired to these exact file names (spelling, spaces and capital letters matter).\n"
                "Copy the originals from your hard drive into this folder and they appear on the site.\n\n"
                + "\n".join(names)
                + "\n\nTip: resize photos to about 2000 pixels on the long side before uploading so pages load fast.\n"
                  "New project photos can have any name. Pick them in the editor (Pages CMS) when you add a project.\n")



def svc_list():
    return '<ul class="svc-list">' + "".join(f"<li>{esc(x['name'])}</li>" for x in SERVICES) + "</ul>"


def build_home():
    main = f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <h1>Residential and commercial interiors.</h1>
      <p class="lede">Metal framing, drywall and ceilings. Family owned in {esc(CITY)}. Fully insured.</p>
      <div class="actions"><a class="btn btn-primary" href="contact.html#bid">Request a bid</a><a class="btn btn-ghost" href="Projects.html">See our work</a></div>
    </div>
    <div class="hero-art">{hero_svg()}</div>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <h2>Residential and commercial services</h2>
    {svc_list()}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><h2>Recent work</h2><a class="link" href="Projects.html">All projects</a></div>
    <div class="work-grid" id="featured"><p class="empty">Loading projects.</p></div>
    <noscript><p><a class="link" href="Projects.html">See all projects</a></p></noscript>
  </div>
</section>
{band("Request a bid", "Send us the plans and we will get back to you.")}'''
    page("index.html", "home", "Hudson Valley Drywall | Residential and commercial interiors",
         "Family-owned residential and commercial interior contractor in Fishkill, NY. Metal framing, drywall, acoustical ceilings, doors and hardware, and millwork.",
         main, "home", json_ld())


def build_services():
    main = f'''<section class="page-head"><div class="wrap">
  <h1>Services</h1>
  <p class="lede">Residential and commercial.</p>
</div></section>
<section class="section"><div class="wrap">{svc_list()}</div></section>
{band("Request a bid", "Send us the plans and we will get back to you.")}'''
    page("services.html", "services", "Services | Hudson Valley Drywall",
         "Metal framing, drywall, acoustical ceilings, doors and hardware, and millwork. Residential and commercial.",
         main, "services")


def build_about():
    team = "".join(
        f'<li class="person">{photo("Images/" + img, name, "4 / 5")}<h3>{esc(name)}</h3><p>{esc(role)}</p></li>'
        for name, role, img in TEAM)
    main = f'''<section class="page-head"><div class="wrap">
  <h1>About us</h1>
  <p class="lede">Family owned in {esc(CITY)}. Fully insured.</p>
</div></section>
<section class="section"><div class="wrap split">
  <div>
    <p>We are a family-owned construction company with over 50 years of combined experience. We serve the tri-state area and put our customers first, with quality craftsmanship, on time, at a fair price.</p>
  </div>
  {photo("Images/Company.jpeg", "The Hudson Valley Drywall team", "4 / 3", True)}
</div></section>
<section class="section"><div class="wrap">
  <h2 style="margin-bottom:1.5rem">The team</h2>
  <ul class="team">{team}</ul>
</div></section>
{band("Request a bid", "Send us the plans and we will get back to you.")}'''
    page("about.html", "about", "About | Hudson Valley Drywall",
         "Hudson Valley Drywall is a family-owned, fully insured construction company in Fishkill, NY, with over 50 years of combined experience.",
         main, "about")


if __name__ == "__main__":
    build_home()
    build_services()
    build_projects()
    build_about()
    build_contact()
    build_404()
    redirects()
    extras()
    print("built")
