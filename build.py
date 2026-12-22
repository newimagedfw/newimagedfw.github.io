#!/usr/bin/env python3
"""Builds the New Image Outdoor Living static site into ../dist.

Edit CONFIG below, then run:  python3 build.py
Any CONFIG value left empty is simply left off the site (no placeholders go live).
"""
import html, json, os, shutil, datetime

CONFIG = {
    "site_url": "https://www.newimagedfw.com",
    "custom_domain": "www.newimagedfw.com",   # writes the CNAME file for GitHub Pages
    "name": "New Image Outdoor Living",
    "legal_name": "New Image Roofing and Outdoor Living",
    "phone": "(469) 952-9426",                # e.g. "(214) 555-0123"
    "email": "caine.robbins@newimagedfw.com",                # lead email; also turns on the contact form via FormSubmit
    "street": "", "city": "Dallas", "region": "TX", "zip": "",
    "hours": "",                  # e.g. "Mon–Sat 7am–6pm"
    "license_line": "",           # e.g. "Fully insured. TX registration #..."
    "social": [],                 # e.g. ["https://www.facebook.com/...", "https://www.instagram.com/..."]
    "hero_image": "/assets/photos/terrace-lighting.jpg",             # e.g. "/assets/photos/hero.jpg" (also the video's poster frame)
    "hero_video": "",             # e.g. "/assets/video/hero.mp4": muted, looping jobsite/drone clip, under ~8 MB
    "reviews": [],                # real reviews only, e.g. [{"name": "Sarah M.", "area": "Highland Park", "text": "..."}]
    "projects": [
        {"title": "Terraced stone walls, step lighting and putting green", "photo": "/assets/photos/terrace-lighting.jpg", "tag": "Hardscape · Lighting · Turf"},
        {"title": "Pool surround and turf", "photo": "/assets/photos/pool-turf-after.jpg", "before": "/assets/photos/pool-turf-before.jpg", "tag": "Hardscape · Turf"},
        {"title": "Composite deck with aluminum rail", "photo": "/assets/photos/composite-deck-after.jpg", "before": "/assets/photos/composite-deck-before.jpg", "tag": "Decks"},
        {"title": "Cedar deck built around a live oak", "photo": "/assets/photos/cedar-deck-after.jpg", "before": "/assets/photos/cedar-deck-before.jpg", "tag": "Decks"},
        {"title": "Board-on-board cedar fence, stained", "photo": "/assets/photos/fence-corner-after.jpg", "before": "/assets/photos/fence-before.jpg", "tag": "Fences"},
        {"title": "Stepped cedar fence with cap and trim", "photo": "/assets/photos/fence-stepped-cap.jpg", "tag": "Fences"},
    ],               # e.g. [{"title": "Highland Park covered patio + kitchen", "photo": "/assets/photos/hp-1.jpg", "tag": "Design & Build"}]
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
    dict(slug="hardscape", photo="/assets/photos/terrace-lighting.jpg", title="Hardscape and walls", kw="Hardscape and paver contractor",
         short="Stone walls, steps, pavers and turf, built on a base that drains right and stays level.",
         intro="Everything else sits on the hardscape. Patios, walkways, steps and seating walls, built on a base that won't heave in Dallas clay.",
         includes=["Paver, natural stone and concrete patios", "Walkways, steps and landings", "Seating and retaining walls", "Base prep for expansive clay soils", "Grading and drainage", "Pool deck extensions"],
         why="Most hardscape failures happen under the surface. We dig, compact and drain it right so what you see stays flat."),
    dict(slug="lighting-and-audio", photo="/assets/photos/hero-poster.jpg", title="Lighting and audio", kw="Outdoor lighting and audio installer",
         short="Low-voltage lighting, fans and sound, wired in during the build, not bolted on after.",
         intro="Lighting is what makes an outdoor space usable after sunset and makes the house look right from the street. We plan it with the build so wires are hidden and fixtures land where they should.",
         includes=["Landscape and architectural lighting", "Patio, step and wall lighting", "Ceiling fans and heaters", "Outdoor speakers and TV mounting", "Smart controls and timers", "Concealed wiring planned during construction"],
         why="Wiring is easy when the walls and ceilings are still open. We plan it on day one, so you never see a cord."),
    dict(slug="decks", photo="/assets/photos/composite-deck-after.jpg", title="Decks", kw="Deck builder",
         short="Composite and cedar decks on new framing, with rails and steps built to last.",
         intro="A rotted or sagging deck drags down the whole yard. We tear it out to the ground, rebuild the framing right and finish it in low-maintenance composite or real cedar.",
         includes=["Full tear-out and haul-off of old decking", "New pressure-treated framing with proper hangers and spacing", "Composite decking or cedar", "Aluminum, cable or wood railings", "Steps, landings and built-in borders", "Decks built around trees and tied into patios"],
         why="Most deck problems start in the frame. We rebuild the structure first, so the boards on top stay flat and solid."),
    dict(slug="fences", photo="/assets/photos/fence-stepped-cap.jpg", title="Fences", kw="Cedar fence builder",
         short="Board-on-board cedar fences with cap and trim, stained and built straight.",
         intro="A good fence is privacy, security and curb appeal in one. We build cedar fences on steel posts, finished with cap and trim and stained to last.",
         includes=["Board-on-board and side-by-side cedar", "Steel posts set in concrete", "Cap and trim, stepped tops on slopes", "Stain and seal", "Matching gates and hardware", "Old fence removal and haul-off"],
         why="We set every post plumb and every top line straight, even on a slope. The difference shows from the street."),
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

# ---- More areas (each gets its own page) ----
AREAS += [
    dict(slug="preston-hollow", name="Preston Hollow", full="Preston Hollow, Dallas, TX", zips="75225, 75229, 75230",
         intro="Preston Hollow estates have the room for a real outdoor program: covered living, a full kitchen, fire and a pool deck that ties it together. The job is making it feel like one design, not six projects bolted together.",
         body=[
             ("One plan for the whole yard", "Large lots invite piecemeal projects. We plan the full outdoor program up front, then build it in one phase or in stages that still fit together."),
             ("Structure that matches the house", "Covered patios and pavilions with roofing, columns and trim matched to the main house, engineered for the span."),
             ("City of Dallas permits handled", "Preston Hollow is in the City of Dallas. We prepare the drawings, pull the permits and meet the inspectors."),
             ("Estate-level finish", "Stone, lighting, audio and fire planned together, so every wire and gas line is hidden before the finishes go on."),
         ],
         faqs=[
             ("Do you build in Preston Hollow?", "Yes. Preston Hollow is a core service area, along with Highland Park and University Park."),
             ("Can you build an outdoor kitchen and covered patio as one project?", "Yes. That is what turnkey means for us: one design, one contract, one project manager."),
             ("Do you handle City of Dallas permits?", "Yes. Permits and inspections are part of every project."),
         ]),
    dict(slug="dallas", name="Dallas", full="Dallas, TX", zips="Dallas County",
         intro="New Image designs and builds outdoor living spaces across Dallas: covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and lighting. One team from first sketch to final walkthrough.",
         body=[
             ("Built for North Texas weather", "Hundred-degree summers, hail, wind and expansive clay soil. We engineer covers, footings and hardscape for the conditions here."),
             ("Roofing roots", "We started in roofing. Patio covers tie into your roof the right way, so they stay dry and look original."),
             ("Permits handled", "We pull permits with the City of Dallas and surrounding cities and manage every inspection."),
             ("One point of contact", "One project manager runs your job from design approval to final walkthrough."),
         ],
         faqs=[
             ("What areas of Dallas do you serve?", "We focus on Highland Park, University Park, Preston Hollow and the neighborhoods around them, and take select projects across Dallas."),
             ("Do you design and build?", "Yes. Design, permits, construction and cleanup are all handled by us."),
         ]),
]
OTHER_AREAS = ["Bluffview", "Lakewood", "North Dallas", "Lake Highlands", "Devonshire", "Greenway Parks"]

SERVICES.sort(key=lambda x: 'photo' not in x)

COMPARE = [
    ("Who you call", "One project manager, start to finish", "A different sub for every trade"),
    ("Price", "Locked in writing before we build", "Change orders once work starts"),
    ("Permits", "We pull them and pass inspections", "Often left to the homeowner"),
    ("Patio cover tie-in", "Roofing crew flashes and seals it", "Framer guesses at the roofline"),
    ("Jobsite", "Cleaned every day", "Cleaned at the end, maybe"),
]

HOME_FAQS = [
    ("What does turnkey outdoor living mean?", "We handle everything: design, engineering, permits, every trade, cleanup and the final walkthrough. You approve the design and price, and we deliver the finished space."),
    ("Where do you build?", "Highland Park, University Park, Preston Hollow and the surrounding Dallas neighborhoods."),
    ("Do you handle permits?", "Yes. We prepare the drawings, file with your city and manage every inspection."),
    ("Can you match a new patio cover to my existing roof?", "Yes. We started in roofing, so we tie the cover into your roofline and match materials so it looks original."),
    ("How do I get started?", "Call or book a design consultation. We walk the yard, hear what you want and give you straight answers on scope and budget."),
]

CHECK = '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#111214" stroke-width="1.6"><path d="M4 12l5 5L20 6"/></svg>'

C = CONFIG
def url(path): return C["site_url"].rstrip("/") + path
def tel(): return "tel:+1" + "".join(ch for ch in C["phone"] if ch.isdigit())[-10:]
def jsonld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def business_schema():
    d = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": url("/#business"),
         "name": C["name"], "legalName": C["legal_name"], "url": url("/"), "logo": url("/assets/logo.png"),
         "image": url("/assets/og-image.jpg"), "slogan": "Design | Build | Elevate",
         "description": "Turnkey luxury outdoor living design and construction in Highland Park, University Park, Preston Hollow and Dallas: covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and lighting.",
         "areaServed": [{"@type": "Place", "name": a["full"]} for a in AREAS],
         "knowsAbout": [s["title"] for s in SERVICES]}
    if C["phone"]: d["telephone"] = C["phone"]
    if C["email"]: d["email"] = C["email"]
    addr = {"@type": "PostalAddress", "addressLocality": C["city"], "addressRegion": C["region"], "addressCountry": "US"}
    if C["street"]: addr["streetAddress"] = C["street"]
    if C["zip"]: addr["postalCode"] = C["zip"]
    d["address"] = addr
    if C["social"]: d["sameAs"] = C["social"]
    return d


def crumbs_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def phone_link(cls="tel"):
    return f'<a class="{cls}" href="{tel()}">{E(C["phone"])}</a>' if C["phone"] else ""


def page(path, title, desc, body, current="", schema=(), noindex=False):
    nav = [("Services", "/services/"), ("Highland Park", "/highland-park/"), ("Areas we serve", "/service-areas/"), ("Process", "/#process"), ("Contact", "/contact/")]
    navhtml = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == current else ""}>{n}</a>' for n, h in nav)
    sticky = f'<div class="sticky-call"><a href="{tel()}">Call now</a><a href="/contact/">Book a consult</a></div>' if C["phone"] else ""
    contact_lines = []
    if C["phone"]: contact_lines.append(f'<li><a href="{tel()}">{E(C["phone"])}</a></li>')
    if C["email"]: contact_lines.append(f'<li><a href="mailto:{E(C["email"])}">{E(C["email"])}</a></li>')
    if C["hours"]: contact_lines.append(f'<li>{E(C["hours"])}</li>')
    contact_lines.append('<li><a href="/contact/">Schedule a design consultation</a></li>')
    schemas = "".join(jsonld(s) for s in (business_schema(),) + tuple(schema))
    robots = "noindex" if noindex else "index, follow, max-image-preview:large"
    top = f'<div class="topbar"><div class="wrap"><span class="hide-sm">Luxury outdoor living · Highland Park · University Park · Preston Hollow</span><span>Call {phone_link("")}</span></div></div>' if C["phone"] else ""
    return f"""<!doctype html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url(path)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#111214">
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600&family=Inter:wght@400;500&display=swap">
<link rel="stylesheet" href="/assets/site.css">
{schemas}
</head>
<body>
<a href="#main" class="label" style="position:absolute;left:-9999px" onfocus="this.style.left='8px'">Skip to content</a>
{top}
<header class="site-header"><div class="wrap">
<a class="logo" href="/" aria-label="{E(C['name'])} home"><span class="wm"><img class="wm-mark" src="/assets/mark-ink.png" alt="" width="34" height="35"><span class="wm-name">New Image</span><span class="wm-sub">Outdoor Living</span></span></a>
<nav class="nav" id="nav" aria-label="Main">{navhtml}</nav>
<div class="head-cta">{phone_link()}<a class="btn" href="/contact/">Schedule a consult</a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button></div>
</div></header>
<script>(function(){{var h=document.querySelector(".site-header");function f(){{h.classList.toggle("scrolled",window.scrollY>40)}}f();addEventListener("scroll",f,{{passive:true}})}})()</script>
<main id="main">
{body}
</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-grid">
<div><a class="logo" href="/" aria-label="New Image Outdoor Living home"><span class="wm"><img class="wm-mark" src="/assets/mark-white.png" alt="" width="34" height="35"><span class="wm-name">New Image</span><span class="wm-sub">Outdoor Living</span></span></a><p>Turnkey luxury outdoor living for Highland Park, University Park, Preston Hollow and Dallas. Design | Build | Elevate.</p></div>
<div><h2>Services</h2><ul>{''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["title"])}</a></li>' for s in SERVICES)}</ul></div>
<div><h2>Areas we serve</h2><ul>{''.join(f'<li><a href="/{a["slug"]}/">{E(a["name"])}</a></li>' for a in AREAS)}</ul></div>
<div><h2>Contact</h2><ul>{''.join(contact_lines)}</ul></div>
</div>
<p class="legal">© {datetime.date.today().year} {E(C['legal_name'])}.{(' ' + E(C['license_line'])) if C['license_line'] else ''}</p>
</div></footer>
{sticky}
</body>
</html>
"""


def page_hero(crumbs, label, h1, lead, ctas=True):
    cr = " / ".join((f'<a href="{p}">{E(n)}</a>' if p else E(n)) for n, p in crumbs)
    cta = f'<div class="cta-row"><a class="btn" href="/contact/">Schedule a design consultation</a>{f"<a class=\"btn line\" href=\"{tel()}\">Call {E(C["phone"])}</a>" if C["phone"] else ""}</div>' if ctas else ""
    return f"""<section class="page-hero"><div class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{cr}</nav>
<span class="label">{E(label)}</span><h1 class="serif">{h1}</h1>
<p class="lead" style="margin-top:24px">{E(lead)}</p>{cta}
</div></section>"""


def cta_band(heading="Ready to make the backyard the best room in the house?"):
    return f"""<section class="band"><div class="wrap split" style="align-items:center">
<div><span class="label">Start here</span><h2 class="serif">{E(heading)}</h2></div>
<div><p class="lead" style="color:#CFCAC1">We walk the yard, hear what you want and give you straight answers on scope, timeline and budget.</p><div class="cta-row"><a class="btn white" href="/contact/">Schedule a design consultation</a>{f'<a class="btn clear" href="{tel()}">Call {E(C["phone"])}</a>' if C['phone'] else ''}</div></div>
</div></section>"""


def tiles(items=None):
    out, rest = [], []
    for s in items or SERVICES:
        if s.get("photo"):
            out.append(f'<a class="tile" href="/services/{s["slug"]}/"><div class="ph"><img src="{s["photo"]}" alt="{E(s["title"])} by New Image Outdoor Living" loading="lazy"></div><div class="tx"><h3 class="serif">{E(s["title"])}</h3><p>{E(s["short"])}</p><span class="more">Explore {E(s["title"].lower())}</span></div></a>')
        else:
            rest.append(f'<a class="svc-row" href="/services/{s["slug"]}/"><h3 class="serif">{E(s["title"])}</h3><p>{E(s["short"])}</p><span aria-hidden="true">→</span></a>')
    more = f'<div class="svc-list">{"".join(rest)}</div>' if rest else ""
    return '<div class="tiles">' + "".join(out) + "</div>" + more


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{CHECK}<div><strong>{t}</strong>{f'<span>{E(b)}</span>' if b else ''}</div></li>" for t, b in items) + "</ul>"


def steps_html():
    return '<ol class="steps">' + "".join(f'<li><span class="n">{i+1:02d}</span><h3 class="serif">{E(t)}</h3><p>{E(b)}</p></li>' for i, (t, b) in enumerate(STEPS)) + "</ol>"


def compare_html():
    rows = "".join(f'<tr><th scope="row">{E(a)}</th><td class="us">{E(b)}</td><td>{E(c)}</td></tr>' for a, b, c in COMPARE)
    return f'<div class="compare-box"><table class="compare"><thead><tr><th scope="col"></th><th scope="col" class="us">New Image</th><th scope="col">Typical contractor</th></tr></thead><tbody>{rows}</tbody></table></div>'


def faq_html(faqs):
    return '<div class="faq">' + "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in faqs) + "</div>"


def reviews_html():
    if not C["reviews"]: return ""
    cards = "".join(f'<figure class="review"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{E(r["text"])}”</blockquote><figcaption>{E(r["name"])}{(" · " + E(r["area"])) if r.get("area") else ""}</figcaption></figure>' for r in C["reviews"])
    return f'<section class="stone" id="reviews"><div class="wrap"><div class="sec-head"><div><span class="label">Reviews</span><h2 class="serif">What homeowners say</h2></div></div><div class="reviews">{cards}</div></div></section>'


def projects_html():
    if not C["projects"]: return ""
    def card(p):
        if p.get("before"):
            media = (f'<div class="ba"><figure><img src="{p["before"]}" alt="Before: {E(p["title"])}" loading="lazy" width="800" height="600"><figcaption>Before</figcaption></figure>'
                     f'<figure><img src="{p["photo"]}" alt="After: {E(p["title"])} by New Image" loading="lazy" width="800" height="600"><figcaption>After</figcaption></figure></div>')
        else:
            media = f'<img src="{p["photo"]}" alt="{E(p["title"])} by New Image Outdoor Living" loading="lazy" width="1200" height="900">'
        return f'<article class="project">{media}<span class="tag">{E(p.get("tag", "Design & Build"))}</span><h3 class="serif">{E(p["title"])}</h3></article>'
    return f'<section id="projects"><div class="wrap"><div class="sec-head"><div><span class="label">Our work</span><h2 class="serif">Real jobs. Before and after.</h2></div><p>Every photo here is a New Image project, shot by our crew on site.</p></div><div class="projects">{"".join(card(p) for p in C["projects"])}</div></div></section>'


def hero_media():
    if C["hero_video"]:
        poster = f' poster="{C["hero_image"]}"' if C["hero_image"] else ""
        return f'<video class="bg" autoplay muted loop playsinline preload="metadata"{poster} aria-hidden="true"><source src="{C["hero_video"]}" type="video/mp4"></video>'
    if C["hero_image"]:
        return f'<img class="bg kb" src="{C["hero_image"]}" alt="" fetchpriority="high">'
    return ""


def home():
    proof = ['<span><strong>Turnkey</strong> design, permits and build</span>', '<span><strong>One</strong> project manager start to finish</span>', '<span><strong>Roofing roots</strong>: covers tied in right</span>']
    body = f"""<section class="hero">{hero_media()}<div class="wrap">
<span class="label">Design · Build · Elevate</span>
<h1 class="serif">Luxury outdoor living for Highland Park &amp; Dallas.</h1>
<p class="lead">We design and build covered patios, outdoor kitchens, pergolas and fireplaces for homeowners who want it done right, once. White-glove and turnkey, from first sketch to final walkthrough.</p>
<div class="cta-row"><a class="btn white" href="/contact/">Schedule a design consultation</a>{f'<a class="btn clear" href="{tel()}">Call {E(C["phone"])}</a>' if C['phone'] else ''}</div>
<div class="hero-proof">{''.join(proof)}</div>
</div></section>
{reviews_html()}
<section><div class="wrap split">
<div><span class="label">Dallas outdoor living</span><h2 class="serif">We design everything past the back door.</h2></div>
<div><p class="lead">A great backyard should feel like it was built with the house. We plan the whole space first (structure, kitchen, fire, stone, light) and then our own team builds it.</p>
<p>No juggling subcontractors. No surprise change orders. You make the decisions; we handle permits, trades, inspections and cleanup. That's what white-glove means here.</p>
<div class="cta-row" style="margin-top:28px"><a class="btn line" href="/services/">Our services</a></div></div>
</div></section>
<section class="stone" id="services"><div class="wrap">
<div class="sec-head"><div><span class="label">Services</span><h2 class="serif">Everything outside.<br>One contract.</h2></div><p>Pick one piece or the whole yard. Either way you deal with one company from start to finish.</p></div>
{tiles()}
</div></section>
{projects_html()}
<section id="why"><div class="wrap">
<div class="sec-head"><div><span class="label">Why New Image</span><h2 class="serif">The difference is in who's accountable.</h2></div><p>Most outdoor projects go sideways in the handoffs between trades. We remove the handoffs.</p></div>
{compare_html()}
</div></section>
<section class="stone" id="process"><div class="wrap">
<span class="label">Process</span><h2 class="serif" style="margin-bottom:56px">Four steps. No surprises.</h2>
{steps_html()}
</div></section>
<section id="areas"><div class="wrap split">
<div><span class="label">Areas we serve</span><h2 class="serif">Highland Park, University Park, Preston Hollow &amp; Dallas.</h2></div>
<div><p class="lead">We focus on the Park Cities and the Dallas neighborhoods around them, where homes and expectations are built to a higher standard.</p>
<ul class="areas" style="margin-top:24px">{''.join(f'<li><a href="/{a["slug"]}/">{E(a["name"])}</a></li>' for a in AREAS)}{''.join(f'<li><span>{E(n)}</span></li>' for n in OTHER_AREAS)}</ul></div>
</div></section>
<section class="stone"><div class="wrap split">
<div><span class="label">Questions</span><h2 class="serif">Straight answers.</h2></div>
{faq_html(HOME_FAQS)}
</div></section>
{cta_band()}"""
    return page("/", "Luxury Outdoor Living in Highland Park & Dallas, TX | New Image",
                "Turnkey luxury outdoor living in Highland Park, University Park, Preston Hollow and Dallas. Covered patios, outdoor kitchens, pergolas and fireplaces, designed and built by one team.",
                body, "/", (faq_schema(HOME_FAQS),))


def services_index():
    body = page_hero([("Home", "/"), ("Services", "")], "Services", "Outdoor living services in Dallas &amp; the Park Cities",
                     "Every service below can be one project or part of a whole backyard. Either way, it's designed, permitted, built and finished by one team.")
    body += f'<section><div class="wrap">{tiles()}</div></section>{cta_band()}'
    return page("/services/", "Outdoor Living Services in Highland Park & Dallas | New Image",
                "Covered patios, pergolas, outdoor kitchens, fireplaces, hardscape and lighting, designed and built turnkey in Highland Park, University Park, Preston Hollow and Dallas.",
                body, "/services/", (crumbs_schema([("Home", "/"), ("Services", "/services/")]),))


SERVICE_TAGS = {"hardscape": "Hardscape", "lighting-and-audio": "Lighting", "decks": "Decks", "fences": "Fences"}
AREA_PHOTOS = {"highland-park": "/assets/photos/terrace-lighting.jpg", "university-park": "/assets/photos/pool-turf-after.jpg",
               "preston-hollow": "/assets/photos/composite-deck-after.jpg", "dallas": "/assets/photos/cedar-deck-after.jpg"}


def photo_band(src, alt):
    if not src:
        return ""
    return f'<section class="photo-band"><img class="kb" src="{src}" alt="{E(alt)}" loading="lazy" width="1800" height="1350"></section>'


def work_strip(tag=None, exclude=None, label="Recent work", title="Built by our crews."):
    picks = [p for p in C["projects"] if (not tag or tag in p.get("tag", "")) and p["photo"] != exclude]
    if len(picks) < 3:
        picks += [p for p in C["projects"] if p not in picks and p["photo"] != exclude]
    cards = "".join(f'<figure class="w"><img src="{p["photo"]}" alt="{E(p["title"])} by New Image Outdoor Living" loading="lazy" width="1200" height="900"><figcaption><span class="label">{E(p["tag"])}</span>{E(p["title"])}</figcaption></figure>' for p in picks[:3])
    return f'<section class="stone"><div class="wrap"><div class="sec-head"><div><span class="label">{E(label)}</span><h2 class="serif">{E(title)}</h2></div><p><a class="more" href="/#projects">See all projects →</a></p></div><div class="work">{cards}</div></div></section>'


def service_page(s):
    path = f"/services/{s['slug']}/"
    others = "".join(f'<li><a href="/services/{o["slug"]}/">{E(o["title"])}</a></li>' for o in SERVICES if o is not s)
    area_links = ", ".join(f'<a href="/{a["slug"]}/">{E(a["name"])}</a>' for a in AREAS[:-1])
    body = page_hero([("Home", "/"), ("Services", "/services/"), (s["title"], "")], "Highland Park · University Park · Dallas",
                     f"{E(s['title'])} in Highland Park &amp; Dallas", s["intro"])
    body += photo_band(s.get("photo"), f"{s['title']} by New Image Outdoor Living")
    body += f"""<section><div class="wrap split">
<div class="prose"><h2 class="serif">What's included</h2><p>Every {E(s['title'].lower())} project is turnkey: design, permits, construction and cleanup, managed by one project manager.</p>
<h2 class="serif">Why New Image</h2><p>{E(s['why'])}</p>
<h2 class="serif">Where we build</h2><p>We build {E(s['title'].lower())} throughout {area_links} and Dallas, and we handle permits with each city's building department.</p></div>
<div>{checks([(E(x), '') for x in s['includes']])}</div>
</div></section>
{work_strip(SERVICE_TAGS.get(s['slug']), s.get('photo'))}
<section><div class="wrap"><span class="label">Process</span><h2 class="serif" style="margin-bottom:56px">Four steps. No surprises.</h2>{steps_html()}</div></section>
<section class="stone"><div class="wrap"><span class="label">Related services</span><ul class="areas">{others}</ul></div></section>
{cta_band()}"""
    svc = {"@context": "https://schema.org", "@type": "Service", "name": f"{s['title']} design and construction",
           "serviceType": s["kw"], "provider": {"@id": url("/#business")}, "url": url(path), "description": s["intro"],
           "areaServed": [{"@type": "Place", "name": a["full"]} for a in AREAS]}
    return page(path, f"{s['kw']} in Highland Park & Dallas, TX | New Image",
                f"{s['short']} Turnkey design and build in Highland Park, University Park, Preston Hollow and Dallas. Schedule a design consultation.",
                body, "/services/", (svc, crumbs_schema([("Home", "/"), ("Services", "/services/"), (s["title"], path)])))


def area_page(a):
    path = f"/{a['slug']}/"
    sections = "".join(f'<h2 class="serif">{E(h)}</h2><p>{E(p)}</p>' for h, p in a["body"])
    body = page_hero([("Home", "/"), ("Areas we serve", "/service-areas/"), (a["name"], "")], f"{a['full']} · {a['zips']}",
                     f"Outdoor living builder in {E(a['full'])}", a["intro"])
    body += photo_band(AREA_PHOTOS.get(a["slug"]), "Outdoor living project by New Image Outdoor Living")
    body += f"""<section><div class="wrap split"><div class="prose">{sections}</div>
<div><span class="label">What we build in {E(a['name'])}</span>{checks([(f'<a href="/services/{s["slug"]}/">{E(s["title"])}</a>', s["short"]) for s in SERVICES])}</div>
</div></section>
{work_strip(exclude=AREA_PHOTOS.get(a["slug"]))}
<section><div class="wrap"><div class="sec-head"><div><span class="label">Why New Image</span><h2 class="serif">One team. Fully accountable.</h2></div></div>{compare_html()}</div></section>
<section class="stone"><div class="wrap split"><div><span class="label">Questions</span><h2 class="serif">{E(a['name'])} FAQ</h2></div>{faq_html(a['faqs'])}</div></section>
{cta_band(f"Planning a backyard in {a['name']}? Let's walk it.")}"""
    return page(path, f"Outdoor Living Builder in {a['full']} | Patios, Kitchens, Pergolas",
                f"Turnkey luxury outdoor living in {a['full']}: covered patios, pergolas, outdoor kitchens, fireplaces and hardscape. Designed to match your home. Permits handled. One team, start to finish.",
                body, path if a["slug"] == "highland-park" else "", (faq_schema(a["faqs"]), crumbs_schema([("Home", "/"), ("Areas we serve", "/service-areas/"), (a["name"], path)])))


def areas_index():
    cards = "".join(f'<a class="tile" href="/{a["slug"]}/"><div class="ph"><img src="{AREA_PHOTOS[a["slug"]]}" alt="New Image project" loading="lazy"></div><div class="tx"><span class="label" style="margin:0">{E(a["zips"])}</span><h3 class="serif">{E(a["full"])}</h3><p>{E(a["intro"])}</p><span class="more">{E(a["name"])} outdoor living →</span></div></a>' for a in AREAS)
    body = page_hero([("Home", "/"), ("Areas we serve", "")], "Areas we serve", "Where we build",
                     "We focus on Highland Park, University Park, Preston Hollow and the Dallas neighborhoods around them.")
    body += f'<section><div class="wrap"><div class="tiles">{cards}</div><span class="label" style="margin-top:64px">Also serving</span><ul class="areas">{"".join(f"<li><span>{E(n)}</span></li>" for n in OTHER_AREAS)}</ul></div></section>{cta_band()}'
    return page("/service-areas/", "Areas We Serve: Highland Park, University Park, Preston Hollow & Dallas | New Image",
                "New Image Outdoor Living builds covered patios, pergolas, outdoor kitchens and fireplaces in Highland Park, University Park, Preston Hollow and across Dallas.",
                body, "/service-areas/", (crumbs_schema([("Home", "/"), ("Areas we serve", "/service-areas/")]),))


def contact():
    if C["email"]:
        form = f"""<form class="contact-form" action="https://formsubmit.co/{E(C['email'])}" method="POST">
<input type="hidden" name="_subject" value="New website lead"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{url('/thanks/')}">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<label>Name<input type="text" name="name" autocomplete="name" required></label>
<label>Phone<input type="tel" name="phone" autocomplete="tel" required></label>
<label class="full">Email<input type="email" name="email" autocomplete="email"></label>
<label class="full">Neighborhood<select name="neighborhood">{''.join(f'<option>{E(a["name"])}</option>' for a in AREAS)}{''.join(f'<option>{E(n)}</option>' for n in OTHER_AREAS)}<option>Other</option></select></label>
<label class="full">What do you want built?<textarea name="project" rows="5"></textarea></label>
<button class="btn" type="submit">Schedule my design consultation</button>
<p class="note">We reply the same business day. Prefer to talk? {phone_link('')}</p>
</form>"""
    else:
        form = '<div class="contact-form"><p class="full" style="margin:0">Call or email us directly.</p></div>'
    info = []
    if C["phone"]: info.append(phone_link(""))
    if C["email"]: info.append(f'<a href="mailto:{E(C["email"])}">{E(C["email"])}</a>')
    if C["hours"]: info.append(E(C["hours"]))
    info.append("Serving Highland Park, University Park, Preston Hollow and Dallas")
    body = page_hero([("Home", "/"), ("Contact", "")], "Contact", "Schedule a design consultation",
                     "Tell us what you want. We'll walk the yard, give you straight answers on scope, timeline and budget, and tell you exactly what it takes.", ctas=False)
    body += f"""<section><div class="wrap split">
<div><h2 class="serif" style="font-size:40px">Talk to us directly</h2><p class="contact-info">{'<br>'.join(info)}</p></div>
{form}
</div></section>"""
    return page("/contact/", "Schedule a Design Consultation | New Image Outdoor Living, Dallas",
                "Schedule a design consultation with New Image Outdoor Living. Covered patios, pergolas, outdoor kitchens and fireplaces in Highland Park, University Park, Preston Hollow and Dallas.",
                body, "/contact/")


def thanks():
    body = page_hero([("Home", "/"), ("Thanks", "")], "Got it", "Thanks. We'll be in touch.", "Your request is in. Expect a call from us to set up your design consultation.", ctas=False)
    return page("/thanks/", "Thanks | New Image Outdoor Living", "Thanks for contacting New Image Outdoor Living.", body, noindex=True)


def notfound():
    body = page_hero([("Home", "/"), ("Not found", "")], "404", "That page isn't here.", "Try the services page, or call us.")
    return page("/404.html", "Page not found | New Image Outdoor Living", "Page not found.", body, noindex=True)


def write(rel, text):
    p = os.path.join(DIST, rel.lstrip("/"))
    if rel.endswith("/"): p = os.path.join(p, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(text)


def main():
    global LOGO_W
    from PIL import Image
    w, h = Image.open(os.path.join(HERE, "assets", "logo.png")).size
    LOGO_W = round(w * 160 / h)
    if os.path.isdir(DIST): shutil.rmtree(DIST)
    shutil.copytree(os.path.join(HERE, "assets"), os.path.join(DIST, "assets"))
    pages = {"/": home(), "/services/": services_index(), "/service-areas/": areas_index(), "/contact/": contact(), "/thanks/": thanks()}
    for s in SERVICES: pages[f"/services/{s['slug']}/"] = service_page(s)
    for a in AREAS: pages[f"/{a['slug']}/"] = area_page(a)
    for k, v in pages.items(): write(k, v)
    write("/404.html", notfound())
    prio = {"/": "1.0", "/highland-park/": "0.9", "/university-park/": "0.9", "/preston-hollow/": "0.9"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for k in pages:
        if k == "/thanks/": continue
        sm.append(f"<url><loc>{url(k)}</loc><lastmod>{TODAY}</lastmod><priority>{prio.get(k, '0.7')}</priority></url>")
    sm.append("</urlset>")
    write("/sitemap.xml", "\n".join(sm) + "\n")
    write("/robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thanks/\nSitemap: {url('/sitemap.xml')}\n")
    write("/.nojekyll", "")
    if C["custom_domain"]: write("/CNAME", C["custom_domain"] + "\n")
    print(f"Built {len(pages) + 1} pages into {os.path.normpath(DIST)}")
    missing = [k for k in ("hero_image", "hero_video", "reviews", "projects", "hours") if not C[k]]
    if missing: print("Not set yet (left off the site):", ", ".join(missing))


LOGO_W = 487
if __name__ == "__main__":
    main()
