#!/usr/bin/env python3
"""Builds the whole site into the repo root. Usage: python3 build.py [outdir] [--preview]
--preview writes relative links so the site can be opened from any folder."""
import json,os,re,sys,glob,html,shutil,datetime
from config import *
from photos import PHOTOS
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.dirname(HERE)
args=[a for a in sys.argv[1:] if a[0]!='-'];PREVIEW='--preview' in sys.argv
OUT=os.path.abspath(args[0]) if args else ROOT
J=lambda n:json.load(open(f'{HERE}/content/{n}.json'))
SVC,CIT,BLOG,PM=J('services'),J('cities'),J('blog'),J('photos')
VLOG=sorted([dict(json.load(open(f)),slug=os.path.basename(f)[11:-5]) for f in glob.glob(f'{HERE}/content/vlog/*.json')],key=lambda v:(v['date'],v['slug']),reverse=True)
E=html.escape
VER=str(int(max(os.path.getmtime(f'{HERE}/{f}') for f in('site.css','site.js'))))
pages={}
nice=lambda d:datetime.date.fromisoformat(d).strftime('%B %-d, %Y')

def img(k,sizes='(max-width:760px) 100vw, 50vw',cls='',eager=False):
    m=PM[k];alt=PHOTOS[k][1];ws=m['sizes'];w=ws[-1];h=round(m['h']*w/m['w'])
    ss=', '.join(f'/assets/img/{k}-{x}.webp {x}w' for x in ws)
    return f'<img src="/assets/img/{k}-{ws[min(1,len(ws)-1)]}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}"'+(f' class="{cls}"' if cls else '')+(' fetchpriority="high">' if eager else ' loading="lazy" decoding="async">')
def btn(label='Book a design visit',href='/book/',cls=''): return f'<a class="btn {cls}" href="{href}">{label}</a>'
CALL=f'<a class="btn ghost" href="tel:{TEL}">Call {PHONE}</a>'
def rating(): return f'<a class="rating" href="{MAPS}"><b>{RATING[0]}</b><span class="stars" role="img" aria-label="5 out of 5 stars">★★★★★</span><span>{RATING[1]} Google reviews</span></a>'

BIZ={"@type":"HomeAndConstructionBusiness","@id":SITE+"/#business","name":NAME,"url":SITE+"/","telephone":TEL,"email":EMAIL,"logo":SITE+"/assets/icon-512.png","image":[SITE+"/assets/og-image.jpg"],
 "description":"Outdoor living design and construction in Dallas–Fort Worth: pergolas, covered patios, outdoor kitchens, decks, concrete, turf, fences and lighting.",
 "address":{"@type":"PostalAddress","addressLocality":"Dallas","addressRegion":"TX","addressCountry":"US"},
 "areaServed":[{"@type":"City" if s!='preston-hollow' else "Place","name":v[0]+", TX"} for s,v in CITIES.items()],
 "openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"},
 "sameAs":list(SOCIAL.values()),"hasMap":MAPS,
 "potentialAction":{"@type":"ReserveAction","target":SITE+"/book/","name":"Book a design visit"},
 "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"url":SITE+S+s[0]+"/"}} for s in SERVICES]}
def faq_ld(f): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in f]}
def video_ld(v): return {"@type":"VideoObject","name":v['title'],"description":v['summary'],"thumbnailUrl":SITE+v['poster'],"uploadDate":v['date']+"T08:00:00-06:00","contentUrl":SITE+v['video'],"duration":v['duration']}

NAV=[('Projects','/past-work/'),('Reviews','/reviews/'),('Vlog','/vlog/'),('Areas','/service-areas/'),('About','/about/')]
def logo(dark=False): return f'<a class="logo" href="/" aria-label="{NAME}, home"><img src="{BRAND["mark_dark" if dark else "mark"]}" alt="" width="46" height="46"><span><b>{BRAND["name"]}</b><i>{BRAND["sub"]}</i></span></a>'
def page(path,title,desc,body,ld=None,crumbs=None,index=True,og=None,overlay=False,bar=True,extra=''):
    assert path not in pages,path
    g=[BIZ if path in('/','/about/','/contact/') else {"@type":"HomeAndConstructionBusiness","@id":SITE+"/#business","name":NAME,"url":SITE+"/","telephone":TEL,"address":BIZ["address"],"image":BIZ["image"]}]
    if path=='/': g.append({"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":NAME,"publisher":{"@id":SITE+"/#business"}})
    if crumbs:
        cs=[('Home','/')]+crumbs+[(None,path)]
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n or re.sub('<.*?>','',crumb_name.get(path,title.split('|')[0].strip())),"item":SITE+u} for i,(n,u) in enumerate(cs)]})
    g+=ld or []
    t=title if 'New Image' in title else f'{title} | New Image'
    svc=''.join(f'<li><a href="{S}{s[0]}/">{s[1]}</a></li>' for s in SERVICES)
    nav=f'<details class="drop"><summary>Services</summary><ul>{svc}</ul></details>'+''.join(f'<a href="{u}"{" aria-current=page" if path.startswith(u) else ""}>{n}</a>' for n,u in NAV)
    b=BRAND;vars=f":root{{--ink:{b['ink']};--deep:{b['deep']};--deep2:{b['deep2']};--stone:{b['stone']};--line:{b['line']};--muted:{b['muted']};--accent:{b['accent']};--accent2:{b['accent_dark']};--night:{b['night']};--gold:{b['gold']};--font:'{b['font']}';--head:'{b['head']}'}}@font-face{{font-family:'{b['font']}';src:url(/assets/fonts/{b['font_file']}) format('woff2');font-weight:400 700;font-display:swap}}@font-face{{font-family:'{b['head']}';src:url(/assets/fonts/{b['head_file']}) format('woff2');font-weight:400 600;font-display:swap}}"
    im=SITE+(og or '/assets/og-image.jpg')
    pages[path]=(f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{path}">{'' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{im}"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="alternate" type="application/rss+xml" title="New Image vlog" href="/vlog/feed.xml">
<link rel="preload" href="/assets/fonts/{b['head_file']}" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/{b['font_file']}" as="font" type="font/woff2" crossorigin>
<style>{vars}</style><link rel="stylesheet" href="/assets/site.css?v={VER}">{extra}
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)}</script></head>
<body{' class="over"' if overlay else ''}><a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">{logo()}<button class="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav" aria-label="Main">{nav}<a class="navtel" href="tel:{TEL}">{PHONE}</a>{btn('Book a visit')}</nav></div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap foot"><div>{logo(True)}<p>Outdoor living contractor for Dallas–Fort Worth.</p><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{HOURS}</p><p>{' · '.join(f'<a href="{u}">{n}</a>' for n,u in SOCIAL.items())}</p></div>
<div><h2>Services</h2><ul>{svc}</ul></div>
<div><h2>Areas</h2><ul class="two">{''.join(f'<li><a href="{AR}{s}/">{v[0]}</a></li>' for s,v in CITIES.items())}</ul></div>
<div><h2>Company</h2><ul><li><a href="/past-work/">Projects</a></li><li><a href="/reviews/">Reviews</a></li><li><a href="/our-process/">Process and warranty</a></li><li><a href="/vlog/">Vlog</a></li><li><a href="/blog/">Guides</a></li><li><a href="/faq/">Questions</a></li><li><a href="/about/">About</a></li><li><a href="/contact/">Contact</a></li></ul></div></div>
<div class="wrap legal"><span>© {datetime.date.today().year} {NAME}, Dallas, Texas</span><span><a href="/privacy-policy/">Privacy</a> <a href="/terms-of-service/">Terms</a></span></div></footer>
{f'<div class="bar"><a href="tel:{TEL}">Call</a><a href="sms:{TEL}">Text</a><a class="on" href="/book/">Book a visit</a></div>' if bar else ''}
<script src="/assets/site.js?v={VER}" defer></script></body></html>''',index)
crumb_name={}

def crumb(items,here): return '<nav class="crumb" aria-label="Breadcrumb">'+''.join(f'<a href="{u}">{n}</a><span>/</span>' for n,u in [('Home','/')]+items)+f'<span aria-current="page">{here}</span></nav>'
def blocks(bs,skip=()):
    o=[]
    for t,c in bs:
        if c=='ASK': c=ASK
        if t in('h2','h3','h4'): o.append(f'<{t}>{c}</{t}>')
        elif t=='p': o.append(f'<p>{c}</p>')
        elif t in('ul','ol'): o.append(f'<{t}>'+''.join(f'<li>{x}</li>' for x in c)+f'</{t}>')
        elif t=='cards': o.append('<dl class="pairs">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c)+'</dl>')
        elif t=='table': o.append(f'<div class="scroll"><table{" class=t4" if len(c[0])>3 else ""}><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in c[0])+'</tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row">{r[0]}</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in c[1:])+'</tbody></table></div>')
    return '\n'.join(o)
def faqs(f,h='Common questions'): return f'<section class="wrap faq"><h2>{h}</h2><div>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in f)+'</div></section>' if f else ''
CHIP=[('pergola','Pergola or patio cover'),('kitchen','Outdoor kitchen'),('patio','Patio or stonework'),('deck','Deck'),('turf','Turf'),('fence','Fence'),('lighting','Lighting'),('whole-yard','The whole yard')]
def chips(): return ''.join(f'<a href="/book/?p={k}">{n}</a>' for k,n in CHIP)
def cta(h='Tell us what you want built.'): return f'<section class="cta"><div class="wrap"><h2>{h}</h2><p>Pick a project to start. Four short questions, then choose a day for your free design visit.</p><div class="chips">{chips()}</div><p class="or">Or call <a href="tel:{TEL}">{PHONE}</a>, {HOURS}.</p></div></section>'
def quote(r): return f'<figure class="quote"><blockquote>{E(r[2])}</blockquote><figcaption>{r[0]}{", "+r[3].lower() if r[3] else ""}<span>Google review, {r[1]}</span></figcaption></figure>'
def hero(h,sub,photo,cr='',acts=True,tag=''): return f'<section class="head"><div class="wrap"><div>{cr}<h1>{h}</h1><p class="sub">{sub}</p>{f"<div class=acts>{btn()}{CALL}</div>{rating()}" if acts else ""}</div></div><div class="headpic">{img(photo,"(max-width:900px) 100vw, 55vw",eager=True)}</div></section>'
def strip(ps): return '<div class="strip wrap">'+''.join(f'<figure>{img(p,"(max-width:760px) 80vw, 33vw")}<figcaption>{PHOTOS[p][1]}</figcaption></figure>' for p in ps)+'</div>' if ps else ''
def vcard(v,lead=False): return f'<article class="vcard{" lead" if lead else ""}"><a href="/vlog/{v["slug"]}/"><span class="poster"><img src="{v["poster"]}" alt="" loading="lazy" width="{v["width"]}" height="{v["height"]}">{"<i class=play aria-hidden=true></i>" if v.get("video") else ""}</span><time datetime="{v["date"]}">{nice(v["date"])}</time><h3>{v["title"]}</h3><p>{v["summary"]}</p></a></article>'

STEPS=[('Design visit','We walk the yard with you, measure, and check drainage, utilities, setbacks and HOA rules.'),('Drawing and line-item price','You get a drawing and a written price that lists footings, materials, labor and permits separately.'),('Permits and HOA','We prepare the drawings, submit them, answer questions and schedule inspections.'),('Build','Footings and base first, then structure, then finishes. One point of contact and daily cleanup.'),('Final walkthrough','We walk the project together, finish any punch-list items, and hand over warranty paperwork.')]
ASK=[('How will the posts be anchored?','Concrete footings below grade, sized for the structure. Surface brackets on an old slab loosen in our wind and clay.'),('What is under the patio or turf?','Excavation depth, base material and compaction should all be written down.'),('Where does the water go?','Every slab and roof should send water away from your foundation.'),('Who pulls the permit?','The contractor should, and the permit should be posted before work starts.'),('Is the price itemized?','Line items let you compare two bids and drop what you do not need.')]
steps='<ol class="steps">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in STEPS)+'</ol>'
areas='<ul class="areas">'+''.join(f'<li><a href="{AR}{s}/">{v[0]}</a></li>' for s,v in CITIES.items())+'</ul>'
partners=f'<section class="wrap partners"><h2>Companies we work with</h2><ul>'+''.join(f'<li><a href="{u}">{n}</a><span>{w}</span></li>' for n,u,w in PARTNERS)+'</ul></section>' if PARTNERS else ''
HOMEFAQ=[('What does an outdoor living contractor do?','An outdoor living contractor designs and builds the parts of your yard you live in: covered patios, pergolas, outdoor kitchens, decks, stonework, lighting, turf and fences. Hiring one company for all of it means one schedule, and gas, power and drainage go in before the concrete.'),
('Which parts of Dallas–Fort Worth do you serve?','We work across Dallas, the Park Cities and Preston Hollow, plus Plano, McKinney, Southlake, Westlake, Rockwall, Rowlett, Wylie, Sachse, Sunnyvale, Addison and Farmers Branch. If you are close to one of those, ask us.'),
('Do I need a permit for a patio cover or pergola?','Often, but the rules change at every city line. Dallas exempts some patio covers under 200 square feet. Plano and Frisco require a permit for patio covers. We check your address and handle the paperwork.'),
('How long does a project take?','Most residential pergolas go up in 3 to 7 days once permits are approved, and most fences take 2 to 4 days. A covered outdoor kitchen usually takes 3 to 5 weeks. Your quote includes a written timeline.'),
('Can I build in phases?','Yes. We draw the whole yard first, then set conduit, gas stubs and footings now so later phases connect without tearing anything out.')]

# ---- Home
big=['patio-covers','pergolas-patio-covers','outdoor-kitchens','decks-patios','concrete-hardscaping','turf-putting-greens','fencing']
bys={s[0]:s for s in SERVICES};tile={'patio-covers':'covered-patio-cedar-posts','pergolas-patio-covers':'pergola-dining-kitchen','outdoor-kitchens':'grill-island-limestone','decks-patios':'composite-deck-stone-wall','concrete-hardscaping':'pergola-path-turf','turf-putting-greens':'turf-pool-sunset','fencing':'fence-corner-cap'}
small=[s for s in SERVICES if s[0] not in big]
p0=PROJECTS[0]
STG=[('pool-yard-before','Before','A pool, a bare slab and grass that had given up under the trees.'),('pergola-build-posts','Footings and posts','Each post gets its own concrete footing, set before the patio is poured.'),('pergola-build-frame','Frame','Cedar beams and rafters go up while the ground is still open for walkway forms.'),('poolside-pergola-kitchen','Finished','Pergola, limestone kitchen, stamped patio and turf, built as one project.')]
COST=[('Patio cover','$10,000 to $30,000+','Custom, Dallas'),('Deck, 20 by 20 ft','$16,000 to $24,000','Dallas'),('Outdoor kitchen','$10,000 to $35,000','Custom, national'),('Stamped concrete','$10 to $18 per sq ft','Dallas'),('Cedar fence','$18.50 to $46.50 per ft','National')]
home=f'''<section class="front"><div class="wrap fronthead"><h1>Outdoor living contractors in Dallas–Fort Worth</h1><div><p>Patio covers, pergolas, outdoor kitchens, decks, stonework, turf and fences. One team, one contract, one written price.</p>{rating()}</div></div>
<div class="frontpic"><picture><source media="(max-width:760px)" srcset="/assets/img/pergola-path-turf-960.webp" width="960" height="1280"><img src="/assets/img/pergola-kitchen-pasture-1600.webp" srcset="/assets/img/pergola-kitchen-pasture-960.webp 960w, /assets/img/pergola-kitchen-pasture-1600.webp 1600w" sizes="100vw" width="1600" height="1102" alt="Attached pergola with a stone outdoor kitchen and seating, looking out over open pasture" fetchpriority="high"></picture>
<div class="wrap"><div class="pick"><h2>What are you building?</h2><ul>{''.join(f'<li><a href="/book/?p={k}">{n}</a></li>' for k,n in CHIP)}</ul><p>Pick one to book a free design visit, or call <a class="nb" href="tel:{TEL}">{PHONE}</a>.</p></div></div></div></section>
<section class="wrap build"><div class="buildtext"><h2>One backyard, start to finish</h2><ol class="stagelist">{''.join(f'<li><button type="button" data-i="{i}" aria-pressed="{"true" if i==3 else "false"}"><b>{b}</b><span>{c}</span></button></li>' for i,(a,b,c) in enumerate(STG))}</ol><a class="more" href="/past-work/{p0[0]}/">See the whole build</a></div>
<div class="stagepics">{''.join(f'<figure{" class=on" if i==3 else ""}>{img(a,"(max-width:900px) 100vw, 60vw")}<figcaption>{b}</figcaption></figure>' for i,(a,b,c) in enumerate(STG))}</div></section>
<section class="svc"><div class="wrap"><h2>What we build</h2><div class="mix">{''.join(f'<a href="{S}{k}/">{img(tile[k],"(max-width:760px) 100vw, 55vw")}<span><b>{bys[k][1]}</b>{bys[k][4]}</span></a>' for k in big)}</div><ul class="also">{''.join(f'<li><a href="{S}{s[0]}/"><b>{s[1]}</b><span>{s[4]}</span></a></li>' for s in small)}</ul></div></section>
<section class="rev"><div class="wrap"><div class="revhead"><h2>{RATING[0]} on Google, from {RATING[1]} reviews</h2><a class="more" href="/reviews/">Read more reviews</a></div><div class="quotes">{''.join(quote(r) for r in REVIEWS[:3])}</div></div></section>
<section class="wrap cost"><div><h2>What it costs in Dallas</h2><p>You should have a rough number before you call anyone. These are ranges published by Angi and HomeGuide, not our quotes. Ours comes as line items after we see the yard.</p><a class="btn" href="/blog/outdoor-living-cost-dallas/">Read the cost guide</a></div><dl>{''.join(f'<div><dt>{a}<span>{c}</span></dt><dd>{b}</dd></div>' for a,b,c in COST)}</dl></section>
<section class="dark run"><div class="runpic">{img('covered-patio-cedar-side',"(max-width:900px) 100vw, 45vw")}</div><div class="runtext"><h2>How a project runs</h2>{steps}<a class="more" href="/our-process/">Process and warranty</a></div></section>
<section class="wrap vlogs"><div class="revhead"><h2>From the vlog</h2><a class="more" href="/vlog/">All videos</a></div><div class="vgrid n{min(3,len(VLOG))}">{''.join(vcard(v) for v in VLOG[:3])}</div></section>
{partners}
<section class="where"><div class="wrap"><div><h2>Where we work</h2><p>Every city has its own permit desk, soil and HOA habits. Pick yours to see what that means for your yard.</p></div>{areas}</div></section>
{faqs(HOMEFAQ)}{cta()}'''
page('/','Outdoor Living Contractors in Dallas–Fort Worth | New Image',f'Patio covers, pergolas, outdoor kitchens, decks, turf and fences across DFW. {RATING[0]} on Google. Book a free design visit with New Image Outdoor Living.',home,[faq_ld(HOMEFAQ)],extra='<link rel="preload" as="image" href="/assets/img/pergola-path-turf-960.webp" media="(max-width:760px)" fetchpriority="high"><link rel="preload" as="image" imagesrcset="/assets/img/pergola-kitchen-pasture-960.webp 960w, /assets/img/pergola-kitchen-pasture-1600.webp 1600w" imagesizes="100vw" media="(min-width:761px)" fetchpriority="high">')

# ---- Services
hub=SVC and J('services')
page(S,'Outdoor Living Services in Dallas–Fort Worth | New Image','Pergolas, patio covers, outdoor kitchens, concrete, decks, turf, fences, lighting and fire features across DFW, designed and built by one team.',
 hero('Outdoor living services in Dallas–Fort Worth','Most clients start with one project and add to it. We draw the whole yard first, so later pieces connect without tearing anything out.','pergola-stone-path',crumb([],'Services'))+
 f'<section class="svc plain"><div class="wrap"><div class="tiles">{"".join(f"""<a href="{S}{k}/">{img(tile[k],"(max-width:760px) 100vw, 33vw")}<span><b>{bys[k][1]}</b>{bys[k][4]}</span></a>""" for k in big)}</div><ul class="also">{"".join(f"""<li><a href="{S}{s[0]}/"><b>{s[1]}</b><span>{s[4]}</span></a></li>""" for s in small)}</ul></div></section>'+cta(),crumbs=[])
for slug,nav,h1,title,line,ph,gal in SERVICES:
    d=SVC[slug];crumb_name[S+slug+'/']=nav;path=S+slug+'/'
    rel=[p for p in PROJECTS if {'patio-covers':0,'pergolas-patio-covers':0,'outdoor-kitchens':0,'turf-putting-greens':0,'decks-patios':1,'concrete-hardscaping':2,'outdoor-lighting':2}.get(slug)==PROJECTS.index(p)]
    others=[s for s in SERVICES if s[0]!=slug][:6]
    note='<p class="note">We do not have finished photos of a fire feature to show here yet, so we have left the space empty. Ask us about recent work.</p>' if slug=='fire-pits-features' else ''
    body=hero(h1,d['lede'],ph,crumb([('Services',S)],nav))+strip(gal)+f'<section class="wrap cols"><article class="prose">{blocks(d["blocks"])}{note}</article><aside>'+(f'<a class="proj" href="/past-work/{rel[0][0]}/">{img(rel[0][3],"(max-width:900px) 100vw, 30vw")}<b>{rel[0][1]}</b><span>{rel[0][2]}</span></a>' if rel else '')+f'<h2>Often built together</h2><ul>{"".join(f"""<li><a href="{S}{o[0]}/">{o[1]}</a></li>""" for o in others)}</ul></aside></section>'+faqs(d['faq'])+cta()
    page(path,title,d['desc'],body,[{"@type":"Service","name":nav,"serviceType":nav,"description":d['desc'],"url":SITE+path,"provider":{"@id":SITE+"/#business"},"areaServed":"Dallas–Fort Worth, TX"}]+([faq_ld(d['faq'])] if d['faq'] else []),crumbs=[('Services',S)])

# ---- Cities
page(AR,'Outdoor Living Contractor Service Areas in DFW | New Image','New Image builds pergolas, patios, outdoor kitchens, decks and fences across Dallas, the Park Cities, Plano, McKinney, Southlake, Rockwall and more.',
 hero('Where we build in Dallas–Fort Worth','Permits, soil and HOA rules change from one city to the next. Pick yours for the details.','attached-pergola-patio',crumb([],'Service areas'))+f'<section class="wrap citylist">'+''.join(f'<a href="{AR}{s}/"><b>{v[0]}</b><span>{CIT[s]["h1"]}</span></a>' for s,v in CITIES.items())+f'</section><section class="wrap prose narrow"><h2>Somewhere else in DFW?</h2><p>Ask us. If your city is not listed but you are near one that is, we can usually help. Call <a href="tel:{TEL}">{PHONE}</a> with your address.</p><p>Building it yourself, or comparing bids? Read <a href="/blog/dfw-patio-cover-pergola-fence-permits/">which DFW cities require a permit</a>.</p></section>'+cta(),crumbs=[])
for s,(n,ph,near) in CITIES.items():
    d=CIT[s];path=AR+s+'/';crumb_name[path]=n
    where=f'{n}, Dallas' if s=='preston-hollow' else f'{n}, Texas'
    body=hero(f'Outdoor living contractor in {where}',d['lede'],ph[0],crumb([('Service areas',AR)],n))+f'<section class="wrap cols"><article class="prose"><p class="pull">{d["h1"]}</p>{blocks(d["blocks"])}</article><aside>{"".join(f"""<figure>{img(p,"(max-width:900px) 100vw, 30vw")}<figcaption>{PHOTOS[p][1]}</figcaption></figure>""" for p in ph[1:])}<h2>Nearby</h2><ul>{"".join(f"""<li><a href="{AR}{x}/">{CITIES[x][0]}</a></li>""" for x in near)}</ul></aside></section>'+faqs(d['faq'],f'{n} questions')+f'<section class="wrap svclinks"><h2>What we build in {n}</h2><ul class="areas">{"".join(f"""<li><a href="{S}{x[0]}/">{x[1]}</a></li>""" for x in SERVICES)}</ul></section>'+cta(f'Planning something in {n}?')
    page(path,f'Outdoor Living Contractor in {n}, TX | New Image',d['desc'],body,[{"@type":"Service","serviceType":"Outdoor living contractor","name":f"Outdoor living design and construction in {n}","url":SITE+path,"provider":{"@id":SITE+"/#business"},"areaServed":{"@type":"Place","name":n+", TX"}}]+[faq_ld(d['faq'])],crumbs=[('Service areas',AR)])

# ---- Projects
gallery=[k for k,v in PHOTOS.items() if v[2]!='Build'];groups=list(dict.fromkeys(PHOTOS[k][2] for k in gallery))
page('/past-work/','Outdoor Living Projects in DFW | Photos | New Image','Real New Image jobs across Dallas–Fort Worth: cedar pergolas, patio covers, stone kitchens, composite decks, turf, fences and lighting. No stock photos.',
 f'<section class="wrap title">{crumb([],"Projects")}<h1>Projects</h1><p class="sub">Every photo here is a job we worked on.</p></section><section class="wrap cases">'+''.join(f'<a href="/past-work/{p[0]}/">{img(p[3],"(max-width:760px) 100vw, 50vw",eager=i==0)}<h2>{p[1]}</h2><p>{p[2]}</p></a>' for i,p in enumerate(PROJECTS))+f'</section><section class="wrap"><div class="filter" role="group" aria-label="Filter photos"><button aria-pressed="true" data-g="">All</button>{"".join(f"""<button aria-pressed="false" data-g="{g}">{g}</button>""" for g in groups)}</div><div class="mosaic">{"".join(f"""<figure data-g="{PHOTOS[k][2]}">{img(k,"(max-width:600px) 50vw, (max-width:1000px) 33vw, 25vw")}</figure>""" for k in gallery)}</div></section>'+cta('Want one of these at your house?'),crumbs=[])
for s,t,sm,hp,facts,secs in PROJECTS:
    path=f'/past-work/{s}/';crumb_name[path]=t
    vid=[v for v in VLOG if hp in v.get('photos',[])]
    page(path,f'{t} in DFW',sm+' Photos from start to finish.',f'<section class="wrap title">{crumb([("Projects","/past-work/")],t)}<h1>{t}</h1><p class="sub">{sm}</p></section><div class="wide wrap">{img(hp,"100vw",eager=True)}</div><section class="wrap cols"><article class="prose">'+''.join(f'<h2>{h}</h2><p>{x}</p><div class="pics">{"".join(img(p,"(max-width:900px) 100vw, 60vw") for p in ph)}</div>' for h,x,ph in secs)+f'</article><aside><h2>What we built</h2><ul>{"".join(f"<li>{f}</li>" for f in facts)}</ul>{vcard(vid[0]) if vid else ""}</aside></section>'+cta('Have a yard like this one?'),[{"@type":"ImageGallery","name":t,"description":sm,"url":SITE+path,"image":[f"{SITE}/assets/img/{p}-{PM[p]['sizes'][-1]}.webp" for p in [hp]+[q for x in secs for q in x[2]]]}],crumbs=[('Projects','/past-work/')],og=f'/assets/img/{hp}-960.webp')

# ---- Reviews (no rating markup on purpose: Google does not allow it for a business's own site)
page('/reviews/','New Image Outdoor Living Reviews | Dallas–Fort Worth',f'Read what DFW homeowners say on Google about New Image Outdoor Living: fences, pergolas, covered patios and concrete.',
 f'<section class="wrap title">{crumb([],"Reviews")}<h1>What homeowners say on Google</h1><p class="sub">{RATING[0]} out of 5 from {RATING[1]} Google reviews, as of {RATING[2]}.</p><div class="acts"><a class="btn" href="{MAPS}">Read them all on Google</a><a class="btn line" href="{WRITE_REVIEW}">Leave a review</a></div></section><section class="wrap quotes all">{"".join(quote(r) for r in REVIEWS)}</section><p class="wrap note">These are selected reviews, quoted word for word. Some are shortened to full sentences from a longer review. Last names are shortened for privacy.</p>'+cta(),crumbs=[])

# ---- Vlog
page('/vlog/','Backyard Building Vlog | Dallas–Fort Worth | New Image','Short videos and jobsite notes from New Image: pergolas, outdoor kitchens, stone, decks and fences being built around Dallas–Fort Worth.',
 f'<section class="wrap title">{crumb([],"Vlog")}<h1>The jobsite vlog</h1><p class="sub">Short clips from real jobs, and what to look for in them. More on <a href="{SOCIAL["TikTok"]}">TikTok</a> and <a href="{SOCIAL["Instagram"]}">Instagram</a>.</p></section><section class="wrap vgrid big n{min(3,len(VLOG))}">{"".join(vcard(v) for v in VLOG)}</section>'+cta(),crumbs=[])
for v in VLOG:
    path=f'/vlog/{v["slug"]}/';crumb_name[path]=v['title']
    media=f'<video class="{"tall" if v["height"]>v["width"] else ""}" controls playsinline preload="metadata" poster="{v["poster"]}" width="{v["width"]}" height="{v["height"]}"><source src="{v["video"]}" type="video/mp4"></video>' if v.get('video') else f'<img src="{v["poster"]}" alt="" width="{v["width"]}" height="{v["height"]}">'
    page(path,v['title']+' | New Image Vlog',v['summary'],f'<section class="wrap title">{crumb([("Vlog","/vlog/")],v["title"])}<h1>{v["title"]}</h1><p class="sub"><time datetime="{v["date"]}">{nice(v["date"])}</time></p></section><section class="wrap vpost"><div>{media}</div><article class="prose">{"".join(f"<p>{x}</p>" for x in v["body"])}<div class="pics">{"".join(img(p,"(max-width:900px) 100vw, 45vw") for p in v.get("photos",[]))}</div></article></section>'+cta(),([video_ld(v)] if v.get('video') else [])+[{"@type":"BlogPosting","headline":v['title'],"datePublished":v['date'],"image":SITE+v['poster'],"author":{"@id":SITE+"/#business"},"publisher":{"@id":SITE+"/#business"},"mainEntityOfPage":SITE+path}],crumbs=[('Vlog','/vlog/')],og=v['poster'])

# ---- Guides (blog)
posts=sorted(BLOG.items(),key=lambda x:x[1]['date'],reverse=True)
page('/blog/','Backyard Building Guides for North Texas | New Image','Plain answers on permits, pergola footings, turf base and roofline lighting for Dallas–Fort Worth homeowners.',f'<section class="wrap title">{crumb([],"Guides")}<h1>Guides for North Texas backyards</h1></section><section class="wrap citylist">'+''.join(f'<a href="/blog/{s}/"><b>{p["h1"]}</b><span>{p["desc"]}</span></a>' for s,p in posts)+'</section>'+cta(),crumbs=[])
for s,p in posts:
    path=f'/blog/{s}/';crumb_name[path]=p['h1']
    person=p['author']!=NAME
    page(path,p['title'].split(' | ')[0],p['desc'],f'<section class="wrap title">{crumb([("Guides","/blog/")],p["cat"])}<h1>{p["h1"]}</h1><p class="sub">{p["author"]}, <time datetime="{p["date"]}">{nice(p["date"])}</time></p></section><section class="wrap prose narrow">{blocks(p["blocks"])}</section>'+cta(),[{"@type":"BlogPosting","headline":p['h1'],"description":p['desc'],"datePublished":p['date'],"dateModified":p['date'],"image":SITE+"/assets/og-image.jpg","author":{"@type":"Person","name":p['author'],"url":SITE+"/about/"} if person else {"@id":SITE+"/#business"},"publisher":{"@id":SITE+"/#business"},"mainEntityOfPage":SITE+path}],crumbs=[('Guides','/blog/')])

# ---- Company pages
page('/our-process/','Our Process and Warranty','How New Image runs an outdoor living project: design visit, line-item price, permits and HOA, build, and a written warranty at the final walkthrough.',
 hero('How we build, start to finish','Five steps, one point of contact, and paperwork you can keep.','pergola-build-frame',crumb([],'Process'))+f'<section class="dark"><div class="wrap"><h2>The five steps</h2>{steps}</div></section><section class="wrap cols"><article class="prose"><h2>What your written price includes</h2><ul><li>Dimensioned drawing</li><li>Materials and labor, line by line</li><li>Footing, base and drainage specifications</li><li>Who handles permits and HOA submissions</li><li>Estimated timeline and start window</li><li>Payment schedule tied to milestones</li><li>Warranty terms for each part</li></ul><h2>Warranty</h2><p>You get two kinds of coverage in writing. Our workmanship warranty covers how we built it: footings, framing, fastening, base prep and installation. Manufacturer warranties cover products such as turf, composite decking and lighting. The exact terms depend on the product and scope, and they are written into your quote.</p></article><aside><figure>{img("walkway-forms","(max-width:900px) 100vw, 30vw")}<figcaption>Walkway forms set before the pour</figcaption></figure></aside></section>'+cta(),crumbs=[])
page('/about/','About New Image | Dallas Outdoor Living Contractor','New Image Outdoor Living is a Dallas company led by Caine Robbins, building pergolas, patios, kitchens, decks and fences across DFW.',
 hero('A Dallas company that builds backyards','New Image is led by owner Caine Robbins, who is involved in design and quality on site. Call the office and there is a good chance Caine answers.','pergola-build-posts',crumb([],'About'))+f'<section class="wrap cols"><article class="prose"><h2>What we care about</h2><p>Most of what decides whether a backyard lasts is buried before anyone sees it. Footings, base, drainage and flashing get the same attention as the stain color.</p><p>We would rather show you line items than a range. You should be able to see what the footings cost, what the lumber costs, and what happens to the price if you drop the fire pit.</p><h2>What we build</h2><p>Pergolas, covered patios, outdoor kitchens, concrete and stone, decks, turf, fences and lighting. Homeowners usually start with one and plan the rest at the same time.</p></article><aside>{quote(REVIEWS[0])}<p><a class="more" href="/reviews/">More reviews</a></p></aside></section>'+cta(),crumbs=[])
FAQ=[]
for h,ks in [('Price and planning',None),('Patio covers','patio-covers'),('Pergolas','pergolas-patio-covers'),('Kitchens','outdoor-kitchens'),('Concrete','concrete-hardscaping'),('Decks','decks-patios'),('Turf','turf-putting-greens'),('Fences','fencing'),('Lighting','permanent-lighting')]:
    FAQ.append((h,SVC[ks]['faq'] if ks else [('How do I get a price?',f'Book a free design visit online or call {PHONE}. We measure, talk through options and send a written, line-item price.'),('What does a project like this cost?','Published guides put a custom patio cover in Dallas at $10,000 to $30,000 or more, and decks at $16,000 to $24,000 for 20 by 20 feet. Our <a href="/blog/outdoor-living-cost-dallas/">cost guide</a> lists the rest with sources. Your own price comes as line items after a visit.'),HOMEFAQ[4],('Will I need to be home during the build?','Not usually. We need access to the yard, and sometimes water or power. Your point of contact keeps you updated.')]))
page('/faq/','Outdoor Living Questions, Answered','Straight answers on price, permits, timelines, turf heat, composite decks, cedar fences and roofline lighting for DFW homeowners.',f'<section class="wrap title">{crumb([],"Questions")}<h1>Straight answers before you build</h1><p class="sub">Not here? Call <a href="tel:{TEL}">{PHONE}</a> or <a href="sms:{TEL}">send a text</a>.</p></section>'+''.join(faqs(f,h) for h,f in FAQ)+cta(),[faq_ld([q for _,f in FAQ for q in f])],crumbs=[])
page('/contact/','Contact New Image Outdoor Living | Dallas, TX',f'Call or text {PHONE}, or book a free design visit online. {HOURS}. Serving Dallas–Fort Worth.',f'<section class="wrap title">{crumb([],"Contact")}<h1>Talk to us</h1><p class="sub">The fastest way to get started is to book a design visit. It takes about a minute.</p><div class="acts">{btn()}</div></section><section class="wrap contact"><div><h2>Call or text</h2><p><a class="big" href="tel:{TEL}">{PHONE}</a></p><p><a class="more" href="sms:{TEL}">Send a text</a></p></div><div><h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div><div><h2>Hours</h2><p>{HOURS}</p></div><div><h2>Service area</h2><p>We come to you, across Dallas–Fort Worth. <a href="/service-areas/">See the cities</a></p></div></section>',crumbs=[])
D='December 31, 2026'
page('/privacy-policy/','Privacy Policy','How New Image Outdoor Living handles the information you send us.',f'<section class="wrap title"><h1>Privacy policy</h1><p class="sub">Updated {D}</p></section><section class="wrap prose narrow"><h2>What we collect</h2><p>When you book a visit or contact us, we receive what you type: name, phone, email, city and project details. This site does not use advertising trackers.</p><h2>How we use it</h2><p>To answer you, schedule visits, prepare quotes and talk with you about your project by phone, text or email.</p><h2>Text messages</h2><p>If you give us your phone number, we may text you about your request. Message and data rates may apply. Reply STOP to opt out.</p><h2>Sharing</h2><p>We do not sell your information. Form entries are delivered to our email by a form service (FormSubmit). We share information only with services that help us run the business, or when the law requires it.</p><h2>Your choices</h2><p>To see, correct or delete what we have, call {PHONE} or email {EMAIL}.</p></section>')
page('/terms-of-service/','Terms of Service','Terms for using the New Image Outdoor Living website.',f'<section class="wrap title"><h1>Terms of service</h1><p class="sub">Updated {D}</p></section><section class="wrap prose narrow"><h2>General information</h2><p>This website describes our services. Prices, scope, schedules and warranties are binding only in a written contract signed by both parties.</p><h2>Booking requests</h2><p>Choosing a day online is a request. Your visit is set once we confirm it with you.</p><h2>Photos</h2><p>Photos show work by New Image. They and the text on this site may not be reused without permission.</p><h2>Contact</h2><p>Questions? Call {PHONE}.</p></section>')

# ---- Booking
opts=lambda name,items,typ:''.join(f'<label class="opt"><input type="{typ}" name="{name}" value="{E(v)}" data-k="{k}"><span>{v}</span></label>' for k,v in items)
P=[('pergola','Pergola or patio cover'),('kitchen','Outdoor kitchen'),('patio','Patio, concrete or stone'),('deck','Deck'),('turf','Turf or putting green'),('fence','Fence or gate'),('lighting','Lighting'),('fire','Fire or water feature'),('whole-yard','The whole yard'),('unsure','Not sure yet')]
page('/book/','Book a Free Design Visit','Book a free on-site design visit with New Image Outdoor Living. Four short questions, pick a day and time. Dallas–Fort Worth.',f'''<section class="book"><div class="wrap"><div class="bookside"><h1>Book a free design visit</h1><p>Four short questions, then pick a time. We come to you, measure, and follow up with a written price.</p>{rating()}<p class="bookcall">Rather talk? <a href="tel:{TEL}">{PHONE}</a></p></div>
<form id="book" action="https://formsubmit.co/{EMAIL}" method="POST" data-ajax="https://formsubmit.co/ajax/{EMAIL}" data-tel="{TEL}" data-cal="{BOOKING_URL}">
<input type="hidden" name="_subject" value="New design visit request"><input type="hidden" name="_template" value="table"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="prog" role="progressbar" aria-label="Progress" aria-valuemin="0" aria-valuemax="5" aria-valuenow="0"><i></i></div>
<fieldset><legend>What do you want built?</legend><p class="hint">Pick as many as you like.</p><div class="opts two">{opts('Project',P,'checkbox')}</div></fieldset>
<fieldset><legend>Where is the house?</legend><label class="f">City or ZIP code<input id="b-city" name="City" autocomplete="postal-code" required></label><p class="hint">Do you have an HOA?</p><div class="opts three">{opts('HOA',[('y','Yes'),('n','No'),('u','Not sure')],'radio')}</div></fieldset>
<fieldset><legend>When would you like it done?</legend><div class="opts">{opts('Timeline',[('asap','As soon as possible'),('3','In 1 to 3 months'),('6','In 3 to 6 months'),('later','Just planning')],'radio')}</div></fieldset>
<fieldset><legend>What budget feels right?</legend><p class="hint">A rough idea helps us bring the right options.</p><div class="opts">{opts('Budget',[('10','Under $10,000'),('25','$10,000 to $25,000'),('50','$25,000 to $50,000'),('100','$50,000 to $100,000'),('100p','Over $100,000'),('u','Not sure yet')],'radio')}</div></fieldset>
<fieldset class="when"><legend>Pick a day and time for your visit</legend><div class="days" role="group" aria-label="Day"></div><div class="opts" id="times">{opts('Time window',[('8','8 to 10 AM'),('10','10 AM to noon'),('1','1 to 3 PM'),('3','3 to 5 PM')],'radio')}</div></fieldset>
<fieldset><legend>Who should we ask for?</legend><label class="f">Name<input id="b-name" name="Name" autocomplete="name" required></label><label class="f">Mobile number<input id="b-tel" name="Phone" type="tel" autocomplete="tel" inputmode="tel" required></label><label class="f">Email <small>optional</small><input id="b-email" name="Email" type="email" autocomplete="email"></label><label class="f">Anything else? <small>optional</small><textarea id="b-notes" name="Notes" rows="3"></textarea></label><p class="hint">We'll call or text you about this visit. We don't sell your information. <a href="/privacy-policy/">Privacy</a></p></fieldset>
<p class="err" role="alert"></p><div class="ctl"><button type="button" class="btn line back">Back</button><button type="button" class="btn next">Next</button><button type="submit" class="btn send">Request this visit</button></div></form>
<div id="done" hidden tabindex="-1"></div></div></section>''',crumbs=[],bar=False)
page('/404.html','Page not found','That page has moved.',f'<section class="wrap title"><h1>That page has moved.</h1><p class="sub">We rebuilt this site. Try one of these.</p><div class="acts">{btn()}</div></section><section class="wrap svclinks"><ul class="areas"><li><a href="{S}">Services</a></li><li><a href="/past-work/">Projects</a></li><li><a href="{AR}">Service areas</a></li><li><a href="/contact/">Contact</a></li></ul></section>',index=False)

# ---- Write
def rel(t,path):
    d=path.strip('/').count('/')+1 if path.strip('/') and not path.endswith('.html') else 0
    up='../'*d or './'
    def f(m):
        u=m[2];q=''
        if '?' in u and not u.startswith('/assets'): return m[0]
        if '?' in u: u,q=u.split('?',1)
        return m[1]+up+u.lstrip('/')+('index.html' if u.endswith('/') else '')
    t=re.sub(r'((?:href|src|data-src|poster)=["\'])(/(?!/)[^"\']*)',lambda m:m[1]+up+(lambda u:(u.split('?')[0].lstrip('/')+('index.html' if u.split('?')[0].endswith('/') else '')+('#'+u.split('p=')[1] if '/book/?p=' in u else '')))(m[2]),t)
    t=re.sub(r'(srcset=")([^"]+)',lambda m:m[1]+re.sub(r'(^|, )/',lambda k:k[1]+up,m[2]),t)
    return t.replace('url(/assets',f'url({up}assets')
def write(p,t):
    f=OUT+(p if '.' in p.split('/')[-1] else p+'index.html');os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'w').write(t)
known=set(pages)|set(REDIRECTS)
for p,(t,_) in pages.items():
    for u in re.findall(r'href="(/[^"#?]*)',t):
        if not u.startswith('/assets') and u!='/vlog/feed.xml': assert u in pages,(p,u)
    write(p,rel(t,p) if PREVIEW else t)
for f in('site.css','site.js'): os.makedirs(OUT+'/assets',exist_ok=True);shutil.copy(f'{HERE}/{f}',OUT+'/assets/'+f)
if not PREVIEW:
    for a,b in REDIRECTS.items():
        assert a not in pages and b in pages,(a,b)
        write(a,f'<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{b}"><meta http-equiv="refresh" content="0; url={b}"></head><body><a href="{b}">This page moved here</a></body></html>')
    today=datetime.date.today().isoformat();lm=lambda p:next((v['date'] for v in VLOG if p==f"/vlog/{v['slug']}/"),BLOG[p.split('/')[2]]['date'] if p.startswith('/blog/') and len(p)>6 else VLOG[0]['date'] if p in('/','/vlog/') else '2026-12-31')
    write('/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+'\n'.join(f'<url><loc>{SITE}{p}</loc><lastmod>{lm(p)}</lastmod></url>' for p,(t,i) in pages.items() if i)+'\n</urlset>\n')
    write('/robots.txt',f'User-agent: *\nDisallow: /_src/\n\nSitemap: {SITE}/sitemap.xml\n')
    write('/vlog/feed.xml',f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>New Image vlog</title><link>{SITE}/vlog/</link><description>Jobsite clips from Dallas–Fort Worth</description>'+''.join(f'<item><title>{E(v["title"])}</title><link>{SITE}/vlog/{v["slug"]}/</link><guid>{SITE}/vlog/{v["slug"]}/</guid><pubDate>{datetime.datetime.fromisoformat(v["date"]).strftime("%a, %d %b %Y 14:00:00 GMT")}</pubDate><description>{E(v["summary"])}</description></item>' for v in VLOG)+'</channel></rss>\n')
    write('/llms.txt',f'# {NAME}\n\n> Outdoor living contractor in Dallas–Fort Worth, Texas. Designs and builds pergolas, covered patios, outdoor kitchens, decks, concrete and stone, turf, fences and lighting under one contract.\n\n- Phone: {PHONE}\n- Hours: {HOURS}\n- Book a free design visit: {SITE}/book/\n- Reviews: {RATING[0]} from {RATING[1]} Google reviews ({RATING[2]})\n\n## Services\n'+'\n'.join(f'- {s[1]}: {s[4]} {SITE}{S}{s[0]}/' for s in SERVICES)+'\n\n## Service areas\n'+'\n'.join(f'- {v[0]}: {SITE}{AR}{k}/' for k,v in CITIES.items())+'\n\n## Guides\n'+'\n'.join(f'- {p["h1"]} {SITE}/blog/{s}/' for s,p in posts)+f'\n\n## Projects\n'+'\n'.join(f'- {p[1]}: {SITE}/past-work/{p[0]}/' for p in PROJECTS)+'\n')
print(len(pages),'pages',0 if PREVIEW else len(REDIRECTS),'redirects ->',OUT)
for p,(t,i) in pages.items():
    ti=html.unescape(re.search('<title>(.*?)</title>',t)[1]);de=html.unescape(re.search('name="description" content="(.*?)"',t)[1])
    if len(ti)>65 or len(de)>165 or t.count('<h1')!=1: print('  check',p,len(ti),len(de),t.count('<h1'))
