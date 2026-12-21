#!/usr/bin/env python3
"""Builds the New Image Outdoor Living static site into ../dist.

Edit CONFIG below, then run:  python3 build.py
Any CONFIG value left empty is simply left off the site (no placeholders go live).
"""
import html, json, os, shutil, datetime

CONFIG = {
    "site_url": "https://newimagedfw.github.io",   # change to https://www.yourdomain.com once the domain points here
    "custom_domain": "",          # e.g. "www.yourdomain.com" -> writes a CNAME file for GitHub Pages
    "name": "New Image Outdoor Living",
    "legal_name": "New Image Roofing and Outdoor Living",
    "phone": "(469) 952-9426",                # e.g. "(214) 555-0123"
    "email": "caine.robbins@newimagedfw.com",                # lead email; also turns on the contact form via FormSubmit
    "street": "", "city": "Dallas", "region": "TX", "zip": "",
    "hours": "",                  # e.g. "Mon–Sat 7am–6pm"
    "license_line": "",           # e.g. "Fully insured. TX registration #..."
    "social": [],                 # e.g. ["https://www.facebook.com/...", "https://www.instagram.com/..."]
    "hero_image": "",             # e.g. "/assets/photos/hero.jpg"
}

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "..", "dist")
E = html.escape
TODAY = datetime.date.today().isoformat()

SERVICES = [
    dict(slug="covered-patios", title="Covered patios", kw="Covered patio builder",
         short="Attached or freestanding. Engineered for Texas sun and storms, tied into your roofline clean.",
         intro="A covered patio is the backbone of a usable backyard in North Texas. Shade in August, dry in a spring storm, and a ceiling that carries fans, lights and heaters. We design it to look like it was built with the house, then we build it.",
         includes=["Attached covers tied into your existing roof, or freestanding structures", "Roofing matched to your home: shingle, standing-seam metal or flat", "Stained or painted tongue-and-groove ceilings", "Ceiling fans, recessed lighting and heater rough-ins", "Engineering, drawings and permits", "Gutters and drainage so water goes where it should"],
         why="We come from roofing. A patio cover is a roof, and the tie-in to your house is where cheap jobs leak. We flash it, seal it and stand behind it."),
    dict(slug="pergolas", title="Pergolas", kw="Pergola builder",
         short="Shade with structure. Wood, aluminum or steel, sized to the way you use the space.",
         intro="A pergola defines an outdoor room without closing it in. Built right, it frames the view, carries lights and fans, and holds up for decades.",
         includes=["Cedar, aluminum and steel builds", "Louvered and solid-top options", "Integrated lighting, fans and power", "Footings and anchoring sized for the structure", "Design matched to your home's architecture", "Permits and inspections"],
         why="We size every post, beam and footing for your yard instead of dropping in a kit. It looks heavier, sits straighter and lasts longer."),
    dict(slug="outdoor-kitchens", title="Outdoor kitchens", kw="Outdoor kitchen builder",
         short="Grills, counters, storage, power and gas. Built to cook on, not to stage.",
         intro="An outdoor kitchen should work as hard as the one inside. We lay it out around how you actually cook and host, then run the gas, power, water and venting it needs.",
         includes=["Layout design around your cooking style", "Built-in grills, griddles, smokers and pizza ovens", "Stone, brick or stucco finishes with stone or concrete tops", "Refrigeration, sinks, storage and bar seating", "Gas, electrical and plumbing runs", "Venting and clearances when it sits under a cover"],
         why="Utilities, venting and the cover overhead all come from one team, so nothing gets designed around a mistake someone else made."),
    dict(slug="fire-features", title="Fireplaces and fire pits", kw="Outdoor fireplace and fire pit builder",
         short="Fireplaces and fire pits that anchor the yard and extend the season.",
         intro="Fire turns a patio into a place people stay. We build wood-burning and gas fireplaces and fire pits that fit the scale of your yard and your house.",
         includes=["Wood-burning and gas outdoor fireplaces", "Gas fire pits and fire tables", "Stone, brick and stucco finishes", "Gas line runs and ignition", "Proper clearances, hearths and spark protection", "Seating walls built in"],
         why="A fireplace is a structure with real weight and real heat. We engineer the footing and clearances first, then make it look good."),
    dict(slug="hardscape", title="Hardscape and pavers", kw="Hardscape and paver contractor",
         short="Pavers, stone and concrete that drain right and stay level.",
         intro="Everything else sits on the hardscape. Patios, walkways, steps and seating walls, built on a base that won't heave in Dallas clay.",
         includes=["Paver, natural stone and concrete patios", "Walkways, steps and landings", "Seating and retaining walls", "Base prep for expansive clay soils", "Grading and drainage", "Pool deck extensions"],
         why="Most hardscape failures happen under the surface. We dig, compact and drain it right so what you see stays flat."),
    dict(slug="lighting-and-audio", title="Lighting and audio", kw="Outdoor lighting and audio installer",
         short="Low-voltage lighting, fans and sound, wired in during the build, not bolted on after.",
         intro="Lighting is what makes an outdoor space usable after sunset and makes the house look right from the street. We plan it with the build so wires are hidden and fixtures land where they should.",
         includes=["Landscape and architectural lighting", "Patio, step and wall lighting", "Ceiling fans and heaters", "Outdoor speakers and TV mounting", "Smart controls and timers", "Concealed wiring planned during construction"],
         why="Wiring is easy when the walls and ceilings are still open. We plan it on day one, so you never see a cord."),
]

AREAS = [
    dict(slug="highland-park", name="Highland Park", full="Highland Park, TX", zips="75205",
         intro="Highland Park homes set a high bar. Mature trees, deep lots, classic architecture and neighbors who notice details. An outdoor space here has to look like it was always part of the house.",
         body=[
             ("Built to match the house", "We design covers, pergolas and kitchens around your home's existing roofline, brick, stone and trim, so the addition reads as original. On older homes that means matching materials and proportions, not dropping in a catalog product."),
             ("Permits and inspections handled", "The Town of Highland Park runs its own permitting and inspections, separate from the City of Dallas. We prepare the drawings, file the permits and meet the inspectors. You approve the design; we handle the paperwork."),
             ("Respect for the property", "Tight side yards, mature trees and finished landscaping are the norm here. We plan access, protect what's there and clean the site every day."),
             ("One team, start to finish", "Design, structure, roofing, masonry, gas, electrical and lighting all run through one project manager. No juggling trades, no finger-pointing."),
         ],
         faqs=[
             ("Do you build outdoor living spaces in Highland Park?", "Yes. Highland Park and University Park are core service areas for us. We design and build covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and lighting throughout the Park Cities."),
             ("Do you handle permits with the Town of Highland Park?", "Yes. Permits are part of our turnkey service. We prepare the drawings, file with the Town and schedule the inspections."),
             ("Can a new patio cover match my existing roof?", "Yes. We started in roofing. We match shingles, metal or flat roofing and tie the cover into your existing roofline so it looks original and stays dry."),
             ("Do you do both design and construction?", "Yes. We design it, price it, build it and walk it with you at the end. One contract, one project manager."),
         ]),
    dict(slug="university-park", name="University Park", full="University Park, TX", zips="75205, 75225",
         intro="University Park homes range from classic Tudors near SMU to new builds on rebuilt lots. Either way, the backyard deserves the same level of finish as the front of the house.",
         body=[
             ("Designed for how you live", "Game days, family dinners, quiet evenings. We lay out the space around how you'll use it, then size the cover, kitchen and fire feature to fit."),
             ("Permits with the City of University Park", "University Park has its own building department. We handle the drawings, permits and inspections from start to finish."),
             ("Clean, organized jobsites", "Close neighbors and busy streets mean the jobsite matters. We plan deliveries, keep the site clean and keep you informed."),
             ("One team, start to finish", "Design, structure, roofing, masonry, gas, electrical and lighting all run through one project manager."),
         ],
         faqs=[
             ("Do you build in University Park?", "Yes. University Park and Highland Park are core service areas for us."),
             ("Do you handle permits with the City of University Park?", "Yes. Permits are part of our turnkey service."),
             ("Can you build on a small or tight lot?", "Yes. We design to the lot you have, including tight side yards and limited access, and plan the build around them."),
         ]),
]
OTHER_AREAS = ["Preston Hollow", "Lakewood", "Bluffview", "North Dallas", "Lake Highlands", "Dallas"]

PROMISES = [
    ("One project manager", "One name, one number, start to finish."),
    ("Design approved before we build", "Drawings, materials and price locked before a shovel hits dirt."),
    ("Permits handled", "We file it, track it and pass the inspections."),
    ("Clean site, every day", "Your home stays your home while we work."),
    ("Final walkthrough", "We don't call it done until you do."),
]
STEPS = [
    ("Consult", "We walk the yard, hear what you want and talk budget honestly."),
    ("Design", "Plan, materials and fixed price. You approve it before anything starts."),
    ("Build", "Our crews, on schedule, with updates from your project manager."),
    ("Walkthrough", "We review every detail together and hand it over finished."),
]
CHECK = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#C9CED6" stroke-width="2.5"><path d="M4 12l5 5L20 6"/></svg>'
LIGHT_CHECK = CHECK.replace("#C9CED6", "#0045AA")

C = CONFIG
def url(path): return C["site_url"].rstrip("/") + path
def tel(): return "tel:+1" + "".join(ch for ch in C["phone"] if ch.isdigit())[-10:]


def business_schema():
    d = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": url("/#business"),
         "name": C["name"], "legalName": C["legal_name"], "url": url("/"), "logo": url("/assets/logo.png"),
         "image": url("/assets/og-image.jpg"), "slogan": "Design | Build | Elevate",
         "description": "Turnkey, white-glove outdoor living design and construction in Dallas, Highland Park and University Park: covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and lighting.",
         "areaServed": [{"@type": "City", "name": a["full"]} for a in AREAS] + [{"@type": "City", "name": "Dallas, TX"}],
         "knowsAbout": [s["title"] for s in SERVICES]}
    if C["phone"]: d["telephone"] = C["phone"]
    if C["email"]: d["email"] = C["email"]
    addr = {"@type": "PostalAddress", "addressLocality": C["city"], "addressRegion": C["region"], "addressCountry": "US"}
    if C["street"]: addr["streetAddress"] = C["street"]
    if C["zip"]: addr["postalCode"] = C["zip"]
    d["address"] = addr
    if C["social"]: d["sameAs"] = C["social"]
    return d


def jsonld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def page(path, title, desc, body, current="", schema=()):
    nav = [("Services", "/services/"), ("Highland Park", "/highland-park/"), ("University Park", "/university-park/"), ("Process", "/#process"), ("Contact", "/contact/")]
    navhtml = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{n}</a>' for n, h in nav)
    telhtml = f'<a class="tel" href="{tel()}">{E(C["phone"])}</a>' if C["phone"] else ""
    sticky = ""
    if C["phone"]:
        sticky = f'<div class="sticky-call"><a href="{tel()}">Call now</a><a href="/contact/">Get a consult</a></div>'
    contact_lines = []
    if C["phone"]: contact_lines.append(f'<li><a href="{tel()}">{E(C["phone"])}</a></li>')
    if C["email"]: contact_lines.append(f'<li><a href="mailto:{E(C["email"])}">{E(C["email"])}</a></li>')
    if C["hours"]: contact_lines.append(f'<li>{E(C["hours"])}</li>')
    contact_lines.append('<li><a href="/contact/">Book a design consult</a></li>')
    schemas = "".join(jsonld(s) for s in (business_schema(),) + tuple(schema))
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url(path)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0C0F14">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(C['name'])}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url(path)}">
<meta property="og:image" content="{url('/assets/og-image.jpg')}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="US-TX">
<meta name="geo.placename" content="Dallas">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,700..800&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/site.css">
{schemas}
</head>
<body>
<a href="#main" class="eb" style="position:absolute;left:-9999px" onfocus="this.style.left='8px'">Skip to content</a>
<header class="site-header"><div class="wrap">
<a href="/" aria-label="{E(C['name'])} home"><img src="/assets/logo-reversed.png" alt="{E(C['name'])}" width="487" height="160"></a>
<nav class="nav" id="nav" aria-label="Main">{navhtml}</nav>
<div class="head-cta">{telhtml}<a class="btn" href="/contact/">Book a consult</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button></div>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><img src="/assets/logo-reversed.png" alt="{E(C['name'])}" width="183" height="60" loading="lazy"><p>Turnkey outdoor living design and construction for Dallas, Highland Park and University Park. Design | Build | Elevate.</p></div>
<div><h2>Services</h2><ul>{''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["title"])}</a></li>' for s in SERVICES)}</ul></div>
<div><h2>Service areas</h2><ul>{''.join(f'<li><a href="/{a["slug"]}/">{E(a["name"])}</a></li>' for a in AREAS)}<li><a href="/service-areas/">All areas</a></li></ul></div>
<div><h2>Contact</h2><ul>{''.join(contact_lines)}</ul></div>
</div>
<p class="legal">© {datetime.date.today().year} {E(C['legal_name'])}.{(' ' + E(C['license_line'])) if C['license_line'] else ''}</p>
</div></footer>
{sticky}
</body>
</html>
"""


def cta_band(heading="Tell us what you want. We'll tell you what it takes."):
    return f"""<section class="band"><div class="wrap split" style="align-items:center">
<div><p class="eb" style="color:#C9CED6">Start here</p><h2 class="hd">{E(heading)}</h2></div>
<div><p class="lead" style="color:#D6DEEE">Straight answers on scope, timeline and budget at the first meeting.</p><div class="cta-row"><a class="btn" href="/contact/" style="background:#fff;color:#002779;border-color:#fff">Book a design consult</a>{f'<a class="btn ghost" href="{tel()}">Call {E(C["phone"])}</a>' if C['phone'] else ''}</div></div>
</div></section>"""


def service_cards(link=True):
    out = []
    for i, s in enumerate(SERVICES):
        out.append(f'<a class="card" href="/services/{s["slug"]}/"><span class="num">{i+1:02d}</span><h3 class="hd">{E(s["title"])}</h3><p>{E(s["short"])}</p><span class="more">{E(s["title"])} details →</span></a>')
    return '<div class="cards">' + "".join(out) + "</div>"


def checks(items, light=False):
    ic = LIGHT_CHECK if light else CHECK
    return '<ul class="checks">' + "".join(f"<li>{ic}<div><strong>{E(t)}</strong>{f'<span>{E(b)}</span>' if b else ''}</div></li>" for t, b in items) + "</ul>"


def steps_html():
    return '<ol class="steps">' + "".join(f'<li><span class="n">{i+1:02d}</span><h3 class="hd">{E(t)}</h3><p>{E(b)}</p></li>' for i, (t, b) in enumerate(STEPS)) + "</ol>"


def home():
    hero_img = f'<img class="bg" src="{C["hero_image"]}" alt="" fetchpriority="high">' if C["hero_image"] else ""
    body = f"""<section class="hero">{hero_img}<div class="wrap">
<p class="eb" style="color:#C9CED6">Design &nbsp;|&nbsp; Build &nbsp;|&nbsp; Elevate</p>
<h1 class="hd">Outdoor living in Dallas &amp; Highland Park.<br><span class="accent">Designed. Built. Done.</span></h1>
<p class="lead">Turnkey, white-glove outdoor living for homeowners who want it done right the first time. Covered patios, pergolas, outdoor kitchens and fireplaces. One team. One point of contact. From first sketch to final walkthrough.</p>
<div class="cta-row"><a class="btn" href="/contact/">Book a design consult</a><a class="btn ghost" href="/services/">See services</a></div>
</div></section>
<section class="light"><div class="wrap grid">
<div class="pillar"><h2 class="hd">Design</h2><p>You see the finished space before we break ground. Layout, materials and budget settled up front. No guessing.</p></div>
<div class="pillar"><h2 class="hd">Build</h2><p>Our crews, our schedule, our responsibility. Permits, trades and inspections run through us, not you.</p></div>
<div class="pillar"><h2 class="hd">Elevate</h2><p>A backyard that works like another room of the house. Built to be used every week, not looked at once a year.</p></div>
</div></section>
<section id="services"><div class="wrap">
<div class="sec-head"><div><p class="eb">Services</p><h2 class="hd">Everything outside.<br>One contract.</h2></div><p>Pick one piece or the whole yard. Either way you deal with one company from start to finish.</p></div>
{service_cards()}
</div></section>
<section class="band" id="turnkey"><div class="wrap split">
<div><p class="eb" style="color:#C9CED6">White-glove, turnkey</p><h2 class="hd">You make decisions. We handle the rest.</h2><p class="lead" style="color:#D6DEEE;margin-top:22px">Turnkey means you hand us the backyard and get it back finished. Here is what that covers.</p></div>
{checks(PROMISES)}
</div></section>
<section id="areas"><div class="wrap split">
<div><p class="eb">Where we build</p><h2 class="hd">Highland Park, University Park and Dallas.</h2></div>
<div><p class="lead">We focus on the Park Cities and the Dallas neighborhoods around them, where homes and expectations are built to a higher standard.</p>
<ul class="areas">{''.join(f'<li><a href="/{a["slug"]}/">{E(a["name"])}</a></li>' for a in AREAS)}{''.join(f'<li><span>{E(n)}</span></li>' for n in OTHER_AREAS)}</ul></div>
</div></section>
<section class="light" id="process"><div class="wrap">
<p class="eb">Process</p><h2 class="hd" style="margin-bottom:48px">Four steps. No surprises.</h2>
{steps_html()}
</div></section>
{cta_band()}"""
    return page("/", "Outdoor Living Builder in Dallas & Highland Park, TX | New Image Outdoor Living",
                "Turnkey outdoor living design and construction in Dallas, Highland Park and University Park. Covered patios, pergolas, outdoor kitchens, fireplaces and hardscape. One team, start to finish.",
                body, "/")


def services_index():
    body = f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Services</nav>
<p class="eb">Services</p><h1 class="hd">Outdoor living services in Dallas and the Park Cities</h1>
<p class="lead">Every service below can be one project or part of a whole backyard. Either way, it's designed, permitted, built and finished by one team.</p>
</div></section>
<section><div class="wrap">{service_cards()}</div></section>
{cta_band()}"""
    return page("/services/", "Outdoor Living Services in Dallas & Highland Park | New Image Outdoor Living",
                "Covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and outdoor lighting, designed and built turnkey in Dallas, Highland Park and University Park, TX.",
                body, "/services/", (crumbs_schema([("Home", "/"), ("Services", "/services/")]),))


def service_page(s):
    path = f"/services/{s['slug']}/"
    others = "".join(f'<li><a href="/services/{o["slug"]}/">{E(o["title"])}</a></li>' for o in SERVICES if o is not s)
    body = f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/services/">Services</a> / {E(s['title'])}</nav>
<p class="eb">Dallas · Highland Park · University Park</p><h1 class="hd">{E(s['title'])} in Dallas &amp; Highland Park</h1>
<p class="lead">{E(s['intro'])}</p>
<div class="cta-row"><a class="btn" href="/contact/" style="background:#fff;color:#002779;border-color:#fff">Book a design consult</a></div>
</div></section>
<section><div class="wrap split">
<div class="prose"><h2 class="hd">What's included</h2><p>Every {E(s['title'].lower())} project is turnkey: design, permits, construction and cleanup, managed by one project manager.</p>
<h2 class="hd">Why New Image</h2><p>{E(s['why'])}</p>
<h2 class="hd">Serving the Park Cities</h2><p>We build {E(s['title'].lower())} throughout <a href="/highland-park/">Highland Park</a>, <a href="/university-park/">University Park</a> and Dallas, and we handle permits with each city's building department.</p></div>
<div>{checks([(x, '') for x in s['includes']])}</div>
</div></section>
<section class="light"><div class="wrap"><p class="eb">Process</p><h2 class="hd" style="margin-bottom:48px">Four steps. No surprises.</h2>{steps_html()}</div></section>
<section><div class="wrap"><p class="eb">Related services</p><ul class="areas">{others}</ul></div></section>
{cta_band()}"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": f"{s['title']} design and construction",
           "serviceType": s["kw"], "provider": {"@id": url("/#business")}, "url": url(path), "description": s["intro"],
           "areaServed": [{"@type": "City", "name": n} for n in ("Highland Park, TX", "University Park, TX", "Dallas, TX")]}
    return page(path, f"{s['kw']} in Dallas & Highland Park, TX | New Image",
                f"{s['short']} Turnkey design and build in Dallas, Highland Park and University Park. Book a design consult.",
                body, "/services/", (svc, crumbs_schema([("Home", "/"), ("Services", "/services/"), (s["title"], path)])))


def area_page(a):
    path = f"/{a['slug']}/"
    sections = "".join(f"<h2 class=\"hd\">{E(h)}</h2><p>{E(p)}</p>" for h, p in a["body"])
    svc_links = "".join(f'<li><a href="/services/{s["slug"]}/">{E(s["title"])} in {E(a["name"])}</a></li>' for s in SERVICES)
    faqs = "".join(f"<details><summary>{E(q)}</summary><p>{E(ans)}</p></details>" for q, ans in a["faqs"])
    body = f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/service-areas/">Service areas</a> / {E(a['name'])}</nav>
<p class="eb">{E(a['full'])} · {E(a['zips'])}</p><h1 class="hd">Outdoor living builder in {E(a['full'])}</h1>
<p class="lead">{E(a['intro'])}</p>
<div class="cta-row"><a class="btn" href="/contact/" style="background:#fff;color:#002779;border-color:#fff">Book a design consult</a>{f'<a class="btn ghost" href="{tel()}">Call {E(C["phone"])}</a>' if C['phone'] else ''}</div>
</div></section>
<section><div class="wrap split"><div class="prose">{sections}</div>
<div><p class="eb">What we build in {E(a['name'])}</p><ul class="checks">{''.join(f'<li>{CHECK}<div><strong><a href="/services/{s["slug"]}/" style="color:#fff">{E(s["title"])}</a></strong><span>{E(s["short"])}</span></div></li>' for s in SERVICES)}</ul></div>
</div></section>
<section class="band"><div class="wrap split"><div><p class="eb" style="color:#C9CED6">White-glove, turnkey</p><h2 class="hd">You make decisions. We handle the rest.</h2></div>{checks(PROMISES)}</div></section>
<section><div class="wrap split"><div><p class="eb">Questions</p><h2 class="hd">{E(a['name'])} FAQ</h2></div><div class="faq">{faqs}</div></div></section>
{cta_band(f"Planning a backyard in {a['name']}? Let's walk it.")}"""
    return page(path, f"Outdoor Living Builder in {a['full']} | Patios, Kitchens, Pergolas",
                f"Turnkey outdoor living in {a['full']}: covered patios, pergolas, outdoor kitchens, fireplaces and hardscape. Designed to match your home. Permits handled. One team, start to finish.",
                body, path, (faq_schema(a["faqs"]), crumbs_schema([("Home", "/"), ("Service areas", "/service-areas/"), (a["name"], path)])))


def areas_index():
    body = f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Service areas</nav>
<p class="eb">Service areas</p><h1 class="hd">Where we build</h1>
<p class="lead">We focus on Highland Park, University Park and the Dallas neighborhoods around them.</p>
</div></section>
<section><div class="wrap"><div class="cards">{''.join(f'<a class="card" href="/{a["slug"]}/"><span class="num">{E(a["zips"])}</span><h3 class="hd">{E(a["full"])}</h3><p>{E(a["intro"])}</p><span class="more">{E(a["name"])} outdoor living →</span></a>' for a in AREAS)}</div>
<p class="eb" style="margin-top:56px">Also serving</p><ul class="areas">{''.join(f'<li><span>{E(n)}</span></li>' for n in OTHER_AREAS)}</ul></div></section>
{cta_band()}"""
    return page("/service-areas/", "Service Areas: Highland Park, University Park & Dallas | New Image Outdoor Living",
                "New Image Outdoor Living builds covered patios, pergolas, outdoor kitchens and fireplaces in Highland Park, University Park, Preston Hollow and across Dallas.",
                body, "", (crumbs_schema([("Home", "/"), ("Service areas", "/service-areas/")]),))


def contact():
    if C["email"]:
        form = f"""<form class="contact-form" action="https://formsubmit.co/{E(C['email'])}" method="POST">
<input type="hidden" name="_subject" value="New website lead"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{url('/thanks/')}">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input type="text" name="name" autocomplete="name" required></label>
<label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
<label class="full">Email<input type="email" name="email" autocomplete="email"></label>
<label class="full">Neighborhood<select name="neighborhood"><option>Highland Park</option><option>University Park</option>{''.join(f'<option>{E(n)}</option>' for n in OTHER_AREAS)}<option>Other</option></select></label>
<label class="full">What do you want built?<textarea name="project" rows="5"></textarea></label>
<button class="btn" type="submit">Book a design consult</button>
</form>"""
    else:
        form = '<div class="contact-form"><p class="full" style="margin:0;color:#C9CED6">Online booking is being set up. Call or email us directly in the meantime.</p></div>'
    info = []
    if C["phone"]: info.append(f'<a href="{tel()}">{E(C["phone"])}</a>')
    if C["email"]: info.append(f'<a href="mailto:{E(C["email"])}">{E(C["email"])}</a>')
    if C["hours"]: info.append(E(C["hours"]))
    info.append("Serving Highland Park, University Park and Dallas")
    body = f"""<section class="page-hero"><div class="wrap">
<p class="eb">Contact</p><h1 class="hd">Book a design consult</h1>
<p class="lead">Tell us what you want. We'll walk the yard, give you straight answers on scope, timeline and budget, and tell you exactly what it takes.</p>
</div></section>
<section><div class="wrap split" style="align-items:flex-start">
<div><h2 class="hd" style="font-size:28px">Talk to us directly</h2><p class="contact-info">{'<br>'.join(info)}</p></div>
{form}
</div></section>"""
    return page("/contact/", "Contact | Book an Outdoor Living Design Consult in Dallas | New Image",
                "Book a design consult with New Image Outdoor Living. Covered patios, pergolas, outdoor kitchens and fireplaces in Highland Park, University Park and Dallas.",
                body, "/contact/")


def thanks():
    body = '<section class="page-hero"><div class="wrap"><p class="eb">Got it</p><h1 class="hd">Thanks. We\'ll be in touch.</h1><p class="lead">Your request is in. Expect a call from us to set up your consult.</p><div class="cta-row"><a class="btn ghost" href="/">Back to home</a></div></div></section>'
    return page("/thanks/", "Thanks | New Image Outdoor Living", "Thanks for contacting New Image Outdoor Living.", body).replace('content="index, follow, max-image-preview:large"', 'content="noindex"')


def notfound():
    body = '<section class="page-hero"><div class="wrap"><p class="eb">404</p><h1 class="hd">That page isn\'t here.</h1><div class="cta-row"><a class="btn" href="/">Go home</a><a class="btn ghost" href="/services/">See services</a></div></div></section>'
    return page("/404.html", "Page not found | New Image Outdoor Living", "Page not found.", body).replace('content="index, follow, max-image-preview:large"', 'content="noindex"')


def write(rel, text):
    p = os.path.join(DIST, rel.lstrip("/"))
    if rel.endswith("/"): p = os.path.join(p, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(text)


def main():
    if os.path.isdir(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(DIST, "assets"))
    pages = {"/": home(), "/services/": services_index(), "/service-areas/": areas_index(), "/contact/": contact(), "/thanks/": thanks()}
    for s in SERVICES: pages[f"/services/{s['slug']}/"] = service_page(s)
    for a in AREAS: pages[f"/{a['slug']}/"] = area_page(a)
    for k, v in pages.items(): write(k, v)
    write("/404.html", notfound())
    prio = {"/": "1.0", "/highland-park/": "0.9", "/university-park/": "0.9"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for k in pages:
        if k == "/thanks/": continue
        sm.append(f"<url><loc>{url(k)}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(k, '0.7')}</priority></url>")
    sm.append("</urlset>")
    write("/sitemap.xml", "\n".join(sm) + "\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thanks/\nSitemap: {url('/sitemap.xml')}\n")
    write("/.nojekyll", "")
    if C["custom_domain"]: write("/CNAME", C["custom_domain"] + "\n")
    missing = [k for k in ("phone", "email", "zip", "hours") if not C[k]]
    print(f"Built {len(pages) + 1} pages into {os.path.normpath(DIST)}")
    if missing: print("Not set yet (left off the site):", ", ".join(missing))


if __name__ == "__main__":
    main()
