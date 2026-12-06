# -*- coding: utf-8 -*-
"""Mayur Brass site generator.  Edit _build/data.py, then run:  python3 _build/build.py
Writes every page, sitemap.xml, robots.txt and llms.txt into the repository root."""
import os, json, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from data import *
S = SITE; D = S["domain"]
CODES = json.load(open(os.path.join(HERE, "codes.json"), encoding="utf-8"))
VIEWS = json.load(open(os.path.join(HERE, "product_views.json"), encoding="utf-8"))
SIZES = json.load(open(os.path.join(HERE, "imgsizes.json")))
esc = lambda s: html.escape(str(s), quote=True)
CAT = {c[0]: dict(slug=c[0], name=c[1], menu=c[2], hero=c[3], desc=c[4], intro=c[5]) for c in CATS}
PR = []
for p in PRODUCTS:
    cat, slug, short, imgs, mat, fin, intro, uses, extra = p
    codes = []
    for i in imgs:
        src = CODE_OVERRIDE.get(i, CODES.get(i, {}).get("codes", []))
        for c in src:
            if c not in codes and c not in CODE_DROP: codes.append(c)
    PR.append(dict(cat=cat, slug=slug, short=short, imgs=imgs, mat=mat, fin=fin, intro=intro, uses=uses, codes=codes,
                   url=f"/{cat}/{slug}/", key=f"{cat}/{slug}"))
BY_CAT = {}
for p in PR: BY_CAT.setdefault(p["cat"], []).append(p)

def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(content)

def jd(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + "</script>"
ADDR = dict(streetAddress=S["street"], addressLocality=S["city"], addressRegion=S["state"], postalCode=S["pin"], addressCountry="IN")
ORG = {"@context": "https://schema.org", "@type": ["Organization", "LocalBusiness"], "@id": D + "/#org", "name": "Mayur Products (India)",
       "alternateName": ["MayurBrass", "Mayur Brass"], "url": D + "/", "logo": D + "/assets/img/logo.png", "image": D + "/assets/img/og-image.jpg",
       "description": "Manufacturer and exporter of premium architectural and builders’ hardware, including brass hardware, stainless steel fittings and metal artware, in Hathras, India.",
       "email": S["email"], "address": {"@type": "PostalAddress", **ADDR}, "areaServed": "Worldwide",
       "sameAs": [S["facebook"]], "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "email": S["email"], "availableLanguage": ["English", "Hindi"]}],
       "knowsAbout": ["Brass door hardware", "Brass hinges", "Cabinet hardware", "Stainless steel hardware", "Staircase railings and balusters", "Metal artware", "Electroplating and metal finishing"]}

# ---------------------------------------------------------------- layout
def svg_wa(): return '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3C9 3 3.3 8.600 3.300 15.600c0 2.400.7 4.700 1.900 6.600L3 29l7-1.800c1.900 1 4 1.600 6 1.600 7 0 12.700-5.700 12.700-12.700S23 3 16 3zm0 23.200c-1.900 0-3.700-.5-5.300-1.500l-.4-.2-4.100 1.100 1.100-4-.3-.4a10.400 10.400 0 1 1 9 5zm5.700-7.800c-.3-.2-1.900-.9-2.200-1s-.5-.2-.7.200-.8 1-1 1.200-.4.200-.7.100a8.500 8.500 0 0 1-4.200-3.700c-.3-.6.300-.5.900-1.700.1-.2 0-.4 0-.5l-1-2.300c-.2-.6-.5-.5-.7-.5h-.6a1.200 1.200 0 0 0-.9.400 3.600 3.600 0 0 0-1.100 2.700c0 1.600 1.200 3.200 1.300 3.400s2.300 3.500 5.600 4.900c2 .9 2.800.9 3.800.8.600-.1 1.900-.8 2.200-1.600s.3-1.400.2-1.600-.3-.2-.6-.4z"/></svg>'
def unused_svg_call(): return '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#111" d="M6.600 10.800a15.100 15.100 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.2 11.400 11.400 0 0 0 3.600.6 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.300.2 2.500.6 3.600a1 1 0 0 1-.2 1z"/></svg>'

def wa_link(text): return f"https://wa.me/{S['wa']}?text=" + __import__("urllib.parse").parse.quote(text)

def nav_html(cur=""):
    g = ""
    for c in CATS:
        items = BY_CAT.get(c[0], [])
        sub = "".join(f'<a class="s" href="/{c[0]}/{p["slug"]}/">{esc(p["short"])}</a>' for p in items)
        g += f'<div class="g"><a href="/{c[0]}/">{esc(c[1])}</a><button class="group-toggle" type="button" aria-label="Expand {esc(c[1])}" aria-expanded="false">+</button><div class="group-links">{sub}</div></div>'
    def a(h, t, k): return f'<li><a href="{h}"' + (' aria-current="page"' if cur == k else "") + f'>{t}</a></li>'
    return ('<header class="hdr"><div class="wrap"><a class="logo" href="/" aria-label="Mayur Brass home"><img src="/assets/img/logo.png" alt="Mayur Brass logo" width="108" height="46"></a>'
            '<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>'
            '<ul class="nav" id="nav"><li class="dd"><button aria-expanded="false" aria-controls="product-menu">Products &#9662;</button><div class="dd-panel" id="product-menu">' + '<a class="all-range" href="/products/">Browse all products &amp; search models →</a>' + g + '</div></li>'
            + a("/", "Home", "home") + a("/about/", "About", "about") + a("/manufacturing/", "Capabilities", "manufacturing") + a("/contact/", "Contact Us", "contact")
            + f'<li><a class="cta" href="/contact/">Request a quote</a></li></ul></div></header>')

def footer_html():
    cats = "".join(f'<li><a href="/{c[0]}/">{esc(c[1])}</a></li>' for c in CATS[:6])
    cats2 = "".join(f'<li><a href="/{c[0]}/">{esc(c[1])}</a></li>' for c in CATS[6:])
    return (f'<section class="sosh"><div class="wrap"><strong>Follow us:</strong> <a href="{S["facebook"]}" rel="noopener" target="_blank">Facebook</a></div></section>'
            '<footer class="ftr"><div class="wrap fg">'
            f'<div><img src="/assets/img/logo.png" alt="Mayur Brass" width="108" height="46" loading="lazy"><p style="margin-top:12px">Manufacturer &amp; Exporter of Premium Architectural and Builders&#39; Hardware.</p><p>Brass hardware, stainless steel fittings and metal artware.</p></div>'
            f'<div><h3>Products</h3><ul>{cats}</ul></div><div><h3>More</h3><ul>{cats2}<li><a href="/products/">All products</a></li><li><a href="/about/">About us</a></li><li><a href="/manufacturing/">Manufacturing &amp; finishing</a></li><li><a href="/custom-manufacturing/">Custom development</a></li><li><a href="/contact/">Contact</a></li></ul></div>'
            f'<div><h3>Contact</h3><p>{esc(S["name"])}<br>{esc(S["street"])},<br>{esc(S["city"])} - {S["pin"]}, {esc(S["state"])}, {S["country"]}</p>'
            f'<p>WhatsApp: <a href="https://wa.me/{S["wa"]}" target="_blank" rel="noopener">{S["phone_display"]}</a><br>Email: <a href="mailto:{S["email"]}">{S["email"]}</a><br><a href="mailto:{S["email2"]}">{S["email2"]}</a></p></div></div>'
            f'<div class="copy">&copy; {S["year"]} {esc(S["name"])}. All rights reserved.</div></footer>'
            f'<div class="float"><a class="w" href="{wa_link("Hello Mayur Products, I would like to enquire about your hardware range.")}" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">{svg_wa()}</a>'
            '</div>'
            '<script src="/assets/js/main.js" defer></script>')

def page(path, title, desc, body, schema=(), cur="", og="/assets/img/og-image.jpg", preload=None, noindex=False):
    url = D + path
    if len(desc) > 165: desc = desc[:162].rsplit(" ", 1)[0].rstrip(".,;:") + "."
    head = (f'<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">'
            + ('<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">')
            + f'<meta name="theme-color" content="#292929"><meta property="og:type" content="website"><meta property="og:site_name" content="Mayur Brass">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{D}{og}"><meta property="og:locale" content="en_IN"><meta name="twitter:card" content="summary_large_image">'
            f'<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap">'
            '<link rel="stylesheet" href="/assets/css/style.css">'
            + (f'<link rel="preload" as="image" href="{preload}" fetchpriority="high">' if preload else "")
            + "".join(jd(s) for s in schema) + (jd(ORG) if not noindex and not any(x.get("@id")==D+"/#org" for x in schema) else "")
            + f'<script async src="https://www.googletagmanager.com/gtag/js?id={S["ga"]}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{S["ga"]}");</script>'
            '</head><body><a class="skip" href="#main">Skip to content</a>')
    return head + nav_html(cur) + f'<main id="main">{body}</main>' + footer_html() + "</body></html>"

def crumbs(items):
    """items: [(name,url)] ; last has no link"""
    h = '<nav class="crumbs" aria-label="Breadcrumb">'
    for i, (n, u) in enumerate(items):
        h += (f'<a href="{u}">{esc(n)}</a><span>/</span>' if i < len(items) - 1 else f"{esc(n)}")
    sch = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": D + (u if u else "")} for i, (n, u) in enumerate(items[:-1])] +
        [{"@type": "ListItem", "position": len(items), "name": items[-1][0]}]}
    return h + "</nav>", sch

def faq_html(faqs):
    return "".join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in faqs)
def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in faqs]}

def cta_band(text="Tell us what you need and we will send a quote."):
    return (f'<section class="cta-band"><div class="wrap"><h2>{esc(text)}</h2><p>Share your requirement, drawing or sample. Connect with our team by WhatsApp or email.</p>'
            f'<div class="btns"><a class="b wa" href="{wa_link("Hello Mayur Products, I would like a quote.")}" target="_blank" rel="noopener">WhatsApp us</a>'
            f'<a class="b dk" href="mailto:{S["email"]}">Email us</a><a class="b dk" href="/contact/">Send an enquiry</a></div></div></section>')

GLOBAL_FAQ = [
 ("Who is Mayur Products (India)?", "Mayur Products (India), known as MayurBrass, is a manufacturer, retailer and exporter of brass builders hardware, stainless steel hardware, artware and architectural fittings. Our factory is in Hathras, Uttar Pradesh, India."),
 ("Do you export?", "Yes. We export builders hardware and have trade relationships with customers in Europe, South East Asia and the USA. We pack each product separately and can follow your packaging and labelling requirements."),
 ("Can you make products to my design or specification?", "Yes. Custom design and development is one of our main strengths. Send us a drawing, photo or sample on WhatsApp or email and we will tell you if we can make it, and in which finishes."),
 ("Which finishes do you offer?", "Our standard brass finishes are Polished Brass, Antique Brass, Satin Nickel, Satin Chrome and Polished Chrome. Some products are also offered in powder coating or anodised finishes. We have our own polishing, painting, lacquering and electroplating plants, so we can also plate in gold, silver, brass, copper, nickel chrome and satin."),
 ("How do I get a quote?", f'Message us on WhatsApp ({S["phone_display"]}), email <a href="mailto:{S["email"]}">{S["email"]}</a> or use the <a href="/contact/">enquiry form</a>. Tell us the product, model number, finish and quantity, and we will respond with prices and delivery time.'),
 ("Where are you located?", f'We are at {S["street"]}, {S["city"]} - {S["pin"]}, {S["state"]}, India.'),
]

# ---------------------------------------------------------------- pages
def card(href, img, title, text, alt):
    return f'<a class="card" href="{href}"><img src="{img}" alt="{esc(alt)}" loading="lazy" width="520" height="390"><div class="c"><h3>{esc(title)}</h3><p>{esc(text)}</p><span class="more">View range &rarr;</span></div></a>'

def home():
    slides = []
    SL = [("door-hardware","Door Hardware",["aldrops","aldrop-sets","hinges","mortice-lock-key-sets","door-chains","door-knockers"]),
          ("door-hardware-collections","Door Hardware Collections",["modern-series","vintage-series"]),
          ("window-hardware","Window Hardware",["window-stays-fanlight-catch","casement-fasteners"]),
          ("bathroom-accessories","Bathroom Accessories",["towel-holders"]),
          ("hooks","Hooks",["hooks","coat-hat-hooks","hook-racks"]),
          ("alphabets-numerals","Alphabets & Numerals",["brass-alphabets-numerals"]),
          ("cabinet-hardware","Cabinet Hardware",["cabinet-pull-handles","cabinet-drop-pulls","cabinet-knobs-cup-handles"]),
          ("curtain-carpet-accessories","Curtain & Carpet Accessories",["curtain-rod-holders-ties-cylinder-pulls","carpet-rod-holders"]),
          ("shelf-brackets","Shelf Brackets",["brass-aluminium-shelf-brackets"]),
          ("stainless-steel-hardware","Stainless Steel Hardware",["solid-cast-lever-handles","hinges","tower-bolts"]),
          ("staircase-railings-balusters","Staircase Railings & Balusters",["starting-pillars","balusters","railings","railing-accessories"]),
          ("artware","Artware",["collectables","figurines","wall-hangings","lamps-candle-stands"])]
    pm = {(p["cat"], p["slug"]): p for p in PR}
    for k, (c, t, sl) in enumerate(SL):
        btns = "".join(f'<a class="b" href="/{c}/{s}/">{esc(pm[(c,s)]["short"].replace("Brass ","").replace("Staircase ","").replace("Stainless Steel ",""))}</a>' for s in sl)
        btns += f'<a class="b fill" href="/{c}/">All {esc(CAT[c]["menu"])}</a>' if len(sl) > 1 else ""
        alt = f'{t} by Mayur Brass'
        slides.append(f'<div class="slide{" on" if k==0 else ""}"><img src="/assets/img/hero/{CAT[c]["hero"]}.webp" alt="{esc(alt)}" {"fetchpriority=high" if k==0 else "loading=lazy"} width="1920" height="900">'
                      f'<div class="slide-in"><div class="slide-box"><h2 class="t">{esc(t)}</h2><div class="btns">{btns}</div></div></div></div>')
    hero = ('<section class="hero" aria-roledescription="carousel" aria-label="Featured product ranges">' + "".join(slides) +
            '<button class="arr p" aria-label="Previous slide">&#8249;</button><button class="arr n" aria-label="Next slide">&#8250;</button><div class="dots"></div><button class="pause" aria-label="Pause carousel" type="button">Pause</button></section>')
    cards = "".join(card(f'/{c[0]}/', f'/assets/img/cards/{c[3]}.webp', c[1], c[4].split(".")[0] + ".", f"{c[1]} from Mayur Brass") for c in CATS)
    feats = [("Manufacturing network", "Our manufacturing network is supported by two sister concerns and eight ancillary units."),
             ("In-house metal finishing", "Polishing shop, paint shop, lacquering plant and electroplating plant (gold, silver, brass, copper, nickel chrome and satin) support a coordinated range of surface finishes."),
             ("Custom design and development", "We make products to your drawing, sample or specification, in the sizes, patterns and finishes you need."),
             ("Export-ready packing", "Every item is packed separately in cushioned boxes. Skin, blister and fully customised packaging are also available."),
             ("Serving buyers worldwide", "We have trade relationships in Europe, South East Asia and the USA, and supply builders, distributors, architects and retailers.")]
    fh = "".join(f"<div><h3>{esc(a)}</h3><p>{esc(b)}</p></div>" for a, b in feats)
    body = (hero + f'<section class="sec"><div class="wrap center"><p class="brand-tagline">Five Decades of Craftsmanship.<br>Trusted Worldwide.</p><h1 class="brand-descriptor">Manufacturer &amp; Exporter of Premium Architectural and Builders&#39; Hardware.</h1>'
            '<p class="lead">Mayur Products (India) manufactures and exports architectural hardware, brass fittings, stainless steel hardware and decorative metal artware. Based in Hathras, India, we serve distributors, importers, retailers, architects and project buyers with coordinated product ranges, in-house metal finishing and custom development.</p>'
            f'<div class="btns" style="margin-top:18px"><a class="b fill" href="/products/">Browse all products</a><a class="b wa" href="{wa_link("Hello Mayur Products, I would like a quote.")}" target="_blank" rel="noopener">Get a quote on WhatsApp</a><a class="b dk" href="/contact/">Contact us</a></div></div></section>'
            '<section class="trust"><div class="wrap trust-grid"><div><strong>Made in India</strong><span>Manufacturing network</span></div><div><strong>In-house</strong><span>Metal finishing</span></div><div><strong>Custom</strong><span>Product development</span></div><div><strong>Global</strong><span>Export relationships</span></div></div></section>'
            f'<section class="sec alt"><div class="wrap"><h2 class="center">Our product range</h2><p class="center lead">Door, window and cabinet hardware, stainless steel fittings, bathroom accessories, staircase railings and artware.</p><div class="cards" style="margin-top:26px">{cards}</div></div></section>'
            f'<section class="sec dark"><div class="wrap"><h2 class="center">Why buyers choose Mayur</h2><div class="feat" style="margin-top:26px">{fh}</div></div></section>'
            '<section class="sec"><div class="wrap capability-grid"><article><p class="eyebrow">MANUFACTURING</p><h2>From metal finishing to export packaging</h2><p>Our in-house polishing, painting, lacquering and electroplating facilities support a coordinated range of finishes.</p><a class="b dk" href="/manufacturing/">Explore capabilities →</a></article><article><p class="eyebrow">CUSTOM DEVELOPMENT</p><h2>Built around your specification</h2><p>Share your drawing, sample, dimensions, finish and packaging requirements. We review feasibility and prepare a quotation.</p><a class="b dk" href="/custom-manufacturing/">Custom manufacturing →</a></article></div></section>'
            '<section class="sec"><div class="wrap"><h2 class="center">How to order</h2><ol class="steps" style="margin-top:22px">'
            '<li><h3>Choose</h3><p>Browse the catalogue pages and note the model number and finish.</p></li>'
            '<li><h3>Enquire</h3><p>Message us on WhatsApp, email or use the enquiry form with your quantity and destination.</p></li>'
            '<li><h3>Quote &amp; sample</h3><p>We send prices, lead time and, where needed, samples or a custom design proposal.</p></li>'
            '<li><h3>Delivery</h3><p>Finished, packed and shipped in India or overseas.</p></li></ol></div></section>'
            f'<section class="sec alt"><div class="wrap" style="max-width:860px"><h2 class="center">Frequently asked questions</h2>{faq_html(GLOBAL_FAQ)}</div></section>'
            + cta_band())
    return page("/", "Brass Builders Hardware Manufacturer & Exporter, India | Mayur Brass",
                "Manufacturer and exporter of premium architectural and builders hardware in India, offering brass and stainless steel fittings, custom development and export supply.",
                body, [ {"@context": "https://schema.org", "@type": "WebSite", "name": "Mayur Brass", "url": D + "/", "publisher": {"@id": D + "/#org"}}, ORG],
                cur="home", preload="/assets/img/hero/spl01-img1-2000x950.webp")

def product_page(p):
    c=CAT[p["cat"]]; name=p["short"]
    cr,crs=crumbs([("Home","/"),("Products","/products/"),(c["name"],f"/{c['slug']}/"),(name,None)])
    from urllib.parse import quote
    views=[]; figures=[]; cards=[]; items=[]
    for sheet in p['imgs']:
        w,h=SIZES[sheet]
        figures.append(f'<figure class="cat-fig"><a href="/assets/img/catalogue/{sheet}.webp" target="_blank" rel="noopener"><img src="/assets/img/catalogue/{sheet}.webp" alt="{esc(name)} original catalogue sheet {sheet}" width="{w}" height="{h}" loading="lazy"></a><figcaption>Original catalogue sheet {sheet} · Select to open at full size</figcaption></figure>')
        for v in VIEWS[sheet]:
            ref=v['ref']; model=v['model']; image='/assets/img/products/'+v['file']; label=model or 'Catalogue view '+ref
            href=f'/contact/?product={quote(p["key"])}&amp;model={quote(label)}'
            cards.append(f'<article class="product-card" id="view-{ref}" data-search="{esc(name+" "+label)}"><a class="product-image" href="{image}" data-zoom="{esc(name+" — "+label)}"><img src="{image}" width="{v["width"]}" height="{v["height"]}" alt="{esc(name+" — "+label)}" loading="lazy" decoding="async"><span class="zoom-label">Enlarge ↗</span></a><div class="product-info"><h3>{esc(label)}</h3><p>{esc(name)}</p><div class="product-actions"><a href="{href}" class="b fill">Enquire</a></div></div></article>')
            if model:
                items.append({"@type":"ListItem","position":len(items)+1,"item":{"@type":"Product","name":name+" — "+model,"sku":model,"url":D+p['url']+'#view-'+ref,"image":D+image,"brand":{"@type":"Brand","name":"Mayur"},"manufacturer":{"@id":D+"/#org"}}})
            views.append(v)
    allcodes=p['codes']
    chips=f'<details class="model-index"><summary>Model references from the original catalogue</summary><div class="a"><p>Use the original sheet to confirm the exact reference before ordering.</p><ul class="chips">'+''.join(f'<li>{esc(x)}</li>' for x in allcodes)+'</ul></div></details>' if allcodes else ''
    fact=[('Material / range',p['mat']),('Finish options across range',p['fin']),('Custom development','Subject to design, material and manufacturing feasibility'),('Supply','Domestic and export enquiries; customised packing available')]
    ft=''.join(f'<tr><th scope="row">{esc(a)}</th><td>{esc(b)}</td></tr>' for a,b in fact)
    enq=f'Hello Mayur Products, I would like a quote for {name}.'
    related=[q for q in BY_CAT[p['cat']] if q is not p][:4]
    rel=''.join(card(q['url'],'/assets/img/products/'+VIEWS[q['imgs'][0]][0]['file'],q['short'],q['intro'].split('.')[0]+'.',q['short']) for q in related)
    faqs=[(f'Which finishes are available for {name}?',esc(p['fin'])+'. Options vary by design; confirm with our team.'),('Can I request a custom design?', 'Share your drawing, sample, specifications and quantity for a feasibility review.'),('How do I request pricing and lead time?', 'Send the model number or catalogue view reference, finish, quantity and delivery destination by WhatsApp or email.')]
    body=f'<section class="ph"><div class="wrap">{cr}<p class="eyebrow">MAYUR PRODUCT CATALOGUE</p><h1>{esc(name)}</h1><p>{esc(p["intro"])}</p><div class="btns start"><a class="b fill" href="#range">Explore designs ↓</a><a class="b" href="/contact/?product={p["key"]}">Request a quote</a></div></div></section>'
    body+=f'<section class="sec alt" id="range"><div class="wrap"><div class="section-heading"><div><p class="eyebrow">PRODUCT SELECTION</p><h2>Explore the range</h2><p>Original catalogue photography. Select a design to enlarge or enquire.</p></div><a href="#original">View full catalogue ↓</a></div><div class="catalogue-filter" hidden><label for="range-search">Find a design or model</label><input id="range-search" type="search" placeholder="Search model or catalogue reference"><p class="filter-status" aria-live="polite"></p></div><div class="product-grid">{"".join(cards)}</div>{chips}<p class="note">Catalogue view references identify images, not manufacturer model numbers. Dimensions, materials, finishes and availability must be confirmed for the selected model.</p></div></section>'
    body+=f'<section class="sec"><div class="wrap two"><div><h2>Product specifications</h2><table class="facts"><tbody>{ft}</tbody></table><h2 class="spaced">Applications</h2><ul class="tick">'+''.join(f'<li>{esc(x)}</li>' for x in p['uses'])+'</ul></div>'+f'<aside class="quote"><h2>Planning a project or bulk order?</h2><p>Share the model, quantity, finish, size and delivery destination. Our team will review your requirements.</p><div class="btns"><a class="b wa" href="{wa_link(enq)}" target="_blank" rel="noopener">WhatsApp enquiry</a><a class="b dk" href="mailto:{S["email"]}?subject={quote("Enquiry: "+name)}">Email us</a><a class="b fill" href="/custom-manufacturing/">Custom development</a></div></aside></div></section>'
    body+=f'<section class="sec alt" id="original"><div class="wrap"><details><summary>View original catalogue sheets ({len(figures)})</summary><div class="a catalogue-original">{"".join(figures)}</div></details></div></section><section class="sec"><div class="wrap narrow"><h2>Product enquiries</h2>{faq_html(faqs)}</div></section>'
    if related:body+=f'<section class="sec alt"><div class="wrap"><h2>Related ranges</h2><div class="cards">{rel}</div></div></section>'
    body+=cta_band('Discuss your hardware requirements')
    schema=[crs,{"@context":"https://schema.org","@type":"CollectionPage","name":name,"url":D+p['url'],"description":p['intro'],"about":{"@id":D+"/#org"},**({"mainEntity":{"@type":"ItemList","itemListElement":items}} if items else {})}]
    title=f'{name} | Manufacturer & Exporter | Mayur Brass'
    if len(title)>69:title=f'{name} | Mayur Brass'
    desc=f'{name} from Mayur Products, India. Explore catalogue designs, model references and finish options. Request a quote for domestic or export supply.'
    return page(p['url'],title,desc,body,schema,og='/assets/img/products/'+views[0]['file'])

def cat_page(c):
    items = BY_CAT[c["slug"]]
    cr, crs = crumbs([("Home", "/"), ("Products", "/products/"), (c["name"], None)])
    cards = "".join(card(q["url"], '/assets/img/products/'+VIEWS[q['imgs'][0]][0]['file'], q["short"], q["intro"].split(".")[0] + ".", f'{q["short"]} catalogue preview') for q in items)
    allcodes = sum((q["codes"] for q in items), [])
    faqs = [(f"Do you make custom {c['name'].lower()}?", "Yes. We design and develop products to your drawing, sample or specification. Send details on WhatsApp or email."),
            (f"Do you export {c['name'].lower()}?", "Yes. We export from India and have trade relationships in Europe, South East Asia and the USA."),
            ("How do I order?", f'Message us on WhatsApp ({S["phone_display"]}) or use the <a href="/contact/">enquiry form</a> with the model number, finish and quantity.')]
    body = (f'<section class="ph"><div class="wrap">{cr}<h1>{esc(c["name"])}: Manufacturer &amp; Exporter, India</h1><p>{esc(c["intro"])}</p>'
            f'<div class="btns" style="justify-content:flex-start"><a class="b fill" href="/contact/">Request a quote</a><a class="b wa" href="{wa_link("Hello Mayur Products, I would like a quote for "+c["name"]+".")}" target="_blank" rel="noopener">WhatsApp</a></div></div></section>'
            f'<section class="sec alt"><div class="wrap"><h2>{esc(c["name"])} range</h2><div class="cards">{cards}</div></div></section>'
            f'<section class="sec"><div class="wrap" style="max-width:860px"><h2>Questions about {esc(c["name"])}</h2>{faq_html(faqs)}</div></section>' + cta_band())
    sch = [crs, {"@context": "https://schema.org", "@type": "CollectionPage", "name": c["name"], "url": D + f"/{c['slug']}/", "description": c["desc"],
                 "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": k + 1, "url": D + q["url"], "name": q["short"]} for k, q in enumerate(items)]}}]
    return page(f"/{c['slug']}/", (f"{c['name']} Manufacturer & Exporter, India | Mayur Brass" if len(c["name"]) < 24 else f"{c['name']} Manufacturer, India | Mayur Brass"), c["desc"], body, sch, og=f"/assets/img/cards/{c['hero']}.webp")

def products_index():
    cr, crs = crumbs([("Home", "/"), ("Products", None)])
    blocks = ""
    for c in CATS:
        its = BY_CAT[c[0]]
        blocks += f'<h2><a href="/{c[0]}/" style="color:inherit;text-decoration:none">{esc(c[1])}</a></h2><p>{esc(c[5])}</p><ul class="links" style="margin-bottom:30px">' + "".join(f'<li><a href="{q["url"]}">{esc(q["short"])}</a></li>' for q in its) + "</ul>"
    body = (f'<section class="ph"><div class="wrap">{cr}<h1>All Products: Brass &amp; Stainless Steel Builders Hardware</h1><p>Browse every Mayur product range. Each page lists materials, finishes, model numbers and the full catalogue pages, and you can request a quote on any of them.</p></div></section>'
            f'<section class="sec"><div class="wrap"><div class="catalogue-filter" id="global-search" hidden><label for="catalogue-search">Search the full catalogue</label><input id="catalogue-search" type="search" placeholder="Product name or model number"><p class="filter-status" aria-live="polite"></p><div id="search-results"></div></div><div id="all-ranges">{blocks}</div></div></section>' + cta_band())
    return page("/products/", "All Products: Brass, Stainless Steel Hardware & Artware | Mayur Brass", "Complete product list from Mayur Brass: door, window and cabinet hardware, stainless steel fittings, hooks, brackets, railings and artware.", body, [crs])

def about():
    cr, crs = crumbs([("Home", "/"), ("About us", None)])
    body = (f'<section class="ph"><div class="wrap">{cr}<h1>About Mayur Products (India)</h1><p>Manufacturer &amp; Exporter of Premium Architectural and Builders&#39; Hardware.</p></div></section>'
            '<section class="sec"><div class="wrap two" style="grid-template-columns:2fr 1fr"><div>'
            '<h2>Five Decades of Craftsmanship.<br>Trusted Worldwide.</h2><p>Based in Hathras, India, Mayur Products (India) brings over five decades of industry experience to the manufacture and export of brass builders’ hardware, stainless steel fittings, architectural accessories and metal artware. Our approach combines manufacturing expertise and coordinated product development to support domestic and international customers.</p>'
            '<p>We have two sister concerns and eight ancillary units. Quality assurance and project management procedures are followed on every order so that quality and delivery dates are kept.</p>'
            '<h2>In-house manufacturing and finishing</h2><p>We have our own facilities for all metal finishing work: a polishing shop, a paint shop, a lacquering plant and an electroplating plant offering gold, silver, brass, copper, nickel chrome and satin plating. Automated machines for surface finishing and electroplating give our products an even, excellent finish.</p>'
            '<h2>Custom solutions for buyers</h2><h3>1. Customised design and development</h3><p>Our clients are spread across the world and always need new designs. With our infrastructure and modern machinery we make products to the specifications our clients give us.</p>'
            '<h3>2. Customised packaging</h3><p>We pay special attention to packaging for safe delivery. Products are packed in cushioned, sturdy boxes that are easy to handle and transport, and each item is packed separately so it does not touch other items. We also offer retail packaging such as skin and blister packs, and packaging to your requirements.</p>'
            '<h3>3. Finishes</h3><p>Standard finishes are Polished Brass, Antique Brass, Satin Nickel, Satin Chrome and Polished Chrome, with powder coating and anodising on selected products.</p>'
            '<h2>Where we supply</h2><p>We serve customers across India and maintain trade relationships in Europe, Southeast Asia and the USA. We work with distributors, retailers, importers and project buyers to align product selection, specifications and packing with their requirements.</p></div>'
            f'<aside class="quote"><h2>Discuss your requirements</h2><p>{esc(S["name"])}<br>{esc(S["street"])},<br>{esc(S["city"])} - {S["pin"]}, {esc(S["state"])}, India</p><div class="btns"><a class="b wa" href="{wa_link("Hello Mayur Products, I would like to know more.")}" target="_blank" rel="noopener">WhatsApp</a><a class="b dk" href="mailto:{S["email"]}">Email us</a><a class="b fill" href="/contact/">Enquiry form</a></div></aside></div></section>'
            + cta_band("Discuss your next hardware requirement"))
    sch = [crs, {"@context": "https://schema.org", "@type": "AboutPage", "name": "About Mayur Products (India)", "url": D + "/about/", "about": {"@id": D + "/#org"}}]
    return page("/about/", "About Mayur Brass: Builders Hardware Manufacturer in Hathras, India", "About Mayur Products (India): over five decades making brass builders hardware, with in-house polishing, painting, lacquering and electroplating, custom design and export packing.", body, sch, cur="about")

def contact():
    cr, crs = crumbs([("Home", "/"), ("Contact us", None)])
    opts = '<option value="">Select a product (optional)</option>' + "".join(
        f'<optgroup label="{esc(c[1])}">' + "".join(f'<option value="{p["key"]}">{esc(p["short"])}</option>' for p in BY_CAT[c[0]]) + "</optgroup>" for c in CATS)
    mapq = __import__("urllib.parse").parse.quote(f"{S['street']}, {S['city']}, {S['state']} {S['pin']}, India")
    body = (f'<section class="ph"><div class="wrap">{cr}<h1>Contact Mayur Brass</h1><p>Contact us by WhatsApp or email for prices, samples, custom designs and export enquiries.</p></div></section>'
            '<section class="sec"><div class="wrap two"><div><h2>Send an enquiry</h2><p>Fill in the form and choose WhatsApp or email. Your message opens in your chosen app for review and sending.</p>'
            f'<form class="f" id="enq" data-wa="{S["wa"]}" data-mail="{S["email"]}" novalidate>'
            '<div class="fr"><div><label for="n">Your name *</label><input id="n" name="name" required autocomplete="name"></div><div><label for="co">Company</label><input id="co" name="company" autocomplete="organization"></div></div>'
            '<div class="fr"><div><label for="ph">WhatsApp number (optional)</label><input id="ph" name="phone" type="tel" autocomplete="tel"></div><div><label for="em">Email</label><input id="em" name="email" type="email" autocomplete="email"></div></div>'
            '<div class="fr"><div><label for="ct">Country / city</label><input id="ct" name="country" autocomplete="country-name"></div><div><label for="pr">Product</label><select id="pr" name="product">' + opts + '</select></div></div>'
            '<div><label for="q">Quantity / requirement</label><input id="q" name="qty" placeholder="e.g. 1000 pcs, antique brass"></div>'
            '<div><label for="m">Message</label><textarea id="m" name="message" rows="5" placeholder="Model numbers, finish, size, destination, or attach drawings on WhatsApp after sending"></textarea></div>'
            '<div class="btns" style="justify-content:flex-start"><button type="button" class="b wa" data-send="wa">Send on WhatsApp</button><button type="button" class="b dk" data-send="mail">Send by email</button></div>'
            '<small>Opens WhatsApp or your email app with the message ready to send. You can attach photos or drawings there.</small></form></div>'
            f'<aside class="quote cinfo"><h2>Details</h2><p><strong>Address</strong>{esc(S["name"])}<br>{esc(S["street"])},<br>{esc(S["city"])} - {S["pin"]},<br>{esc(S["state"])}, {S["country"]}</p>'
            f'<p><strong>WhatsApp</strong><a href="https://wa.me/{S["wa"]}" target="_blank" rel="noopener">{S["phone_display"]}</a></p><p><strong>Email</strong><a href="mailto:{S["email"]}">{S["email"]}</a><br><a href="mailto:{S["email2"]}">{S["email2"]}</a></p>'
            f'<div class="btns"><a class="b wa" href="{wa_link("Hello Mayur Products, I would like to enquire.")}" target="_blank" rel="noopener">WhatsApp</a><a class="b dk" href="mailto:{S["email"]}">Email us</a></div></aside></div></section>'
            f'<section class="sec alt"><div class="wrap"><h2>Find us</h2><iframe class="map" title="Map of Mayur Products (India), Hathras" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={mapq}&amp;output=embed"></iframe>'
            f'<p style="margin-top:10px"><a href="https://www.google.com/maps/search/?api=1&amp;query={mapq}" target="_blank" rel="noopener">Open in Google Maps</a></p></div></section>')
    sch = [crs, {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Mayur Brass", "url": D + "/contact/", "mainEntity": {"@id": D + "/#org"}}, ORG]
    return page("/contact/", "Contact Mayur Brass: WhatsApp & Email | Hathras, India", f"Contact Mayur Products (India), C-3/13 Industrial Area, Aligarh Road, Hathras {S['pin']}. WhatsApp {S['phone_display']}, email {S['email']}.", body, sch, cur="contact")

def capabilities(custom=False):
    path='/custom-manufacturing/' if custom else '/manufacturing/'
    title='Custom hardware manufacturing & product development' if custom else 'Manufacturing & metal finishing capabilities'
    intro=('Bring your drawing, sample or specification to Mayur Products. We review design feasibility, finish requirements and packaging needs for custom architectural hardware.' if custom else 'Our manufacturing network is supported by two sister concerns, eight ancillary units and in-house metal finishing facilities in Hathras, India.')
    cr,crs=crumbs([('Home','/'),(title,None)])
    if custom:
        blocks=[('01 · Define your requirements','Share drawings or samples, intended application, dimensions, material, finish, estimated quantity and destination.'),('02 · Review feasibility','We assess the design against manufacturing and finishing capabilities and clarify any requirements that need confirmation.'),('03 · Quotation and sampling','Discuss pricing, lead time and samples or development steps as appropriate to the requirement.'),('04 · Production and packaging','Once specifications are agreed, production and packing are coordinated with the order requirements.')]
        extra='<h2>What to include in your enquiry</h2><ul class="tick"><li>Drawings, images or reference samples</li><li>Dimensions, mounting details and intended application</li><li>Material, finish and estimated quantities</li><li>Packaging, labelling and delivery destination</li></ul>'
    else:
        blocks=[('Manufacturing network','Two sister concerns and eight ancillary units support a broad catalogue and custom development.'),('Polishing and surface preparation','In-house polishing facilities prepare metal surfaces for decorative finishing.'),('Painting and lacquering','Dedicated facilities support painted and lacquered finishes as appropriate to the product.'),('Electroplating','In-house plating facilities offer gold, silver, brass, copper, nickel chrome and satin plating. Confirm suitability for each item.'),('Quality and order coordination','Quality assurance and project management procedures support manufacturing and delivery requirements.'),('Packaging and export','Individual protective packing, cushioned boxes, skin and blister retail packs, and customised packaging are available subject to the order.')]
        extra='<h2>Standard finish options</h2><p>Polished brass, antique brass, satin nickel, satin chrome and polished chrome are standard brass finish options. Powder coating and anodising are available on selected products. Confirm finish suitability by model and application.</p>'
    body=f'<section class="ph"><div class="wrap">{cr}<p class="eyebrow">MAYUR PRODUCTS (INDIA)</p><h1>{esc(title)}</h1><p>{esc(intro)}</p><div class="btns start"><a class="b fill" href="/contact/">Discuss requirements</a><a class="b" href="/products/">Browse catalogue</a></div></div></section><section class="sec alt"><div class="wrap capability-grid">'+''.join(f'<article><h2>{esc(t)}</h2><p>{esc(x)}</p></article>' for t,x in blocks)+f'</div></section><section class="sec"><div class="wrap narrow">{extra}<p><a href="{"/manufacturing/" if custom else "/custom-manufacturing/"}">{"Explore manufacturing capabilities" if custom else "Explore custom development"} →</a></p></div></section>'+cta_band('Discuss your next hardware project')
    return page(path,title.title()+' | Mayur Brass',intro,body,[crs,{"@context":"https://schema.org","@type":"WebPage","name":title,"description":intro,"url":D+path,"about":{"@id":D+"/#org"}}],cur='manufacturing')

def not_found():
    body = '<section class="sec"><div class="wrap center"><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p><div class="btns"><a class="b fill" href="/">Home</a><a class="b dk" href="/products/">All products</a><a class="b dk" href="/contact/">Contact</a></div></div></section>'
    return page("/404.html", "Page not found | Mayur Brass", "Page not found.", body, noindex=True)

# ---------------------------------------------------------------- write everything
urls = ["/", "/about/", "/contact/", "/products/", "/manufacturing/", "/custom-manufacturing/"]
write("manufacturing/index.html",capabilities()); write("custom-manufacturing/index.html",capabilities(True))
write("assets/js/search-index.json",json.dumps([{"name":p["short"],"url":p["url"],"category":CAT[p["cat"]]["name"],"codes":p["codes"],"views":[{"model":v["model"],"ref":v["ref"]} for i in p["imgs"] for v in VIEWS[i]]} for p in PR],ensure_ascii=False))
write("index.html", home()); write("about/index.html", about()); write("contact/index.html", contact()); write("products/index.html", products_index()); write("404.html", not_found())
for c in CATS: write(f"{c[0]}/index.html", cat_page(CAT[c[0]])); urls.append(f"/{c[0]}/")
for p in PR: write(f"{p['cat']}/{p['slug']}/index.html", product_page(p)); urls.append(p["url"])
# legacy redirects (old file names keep working)
for old, new in LEGACY.items():
    nu = D + ("/" + new + "/" if isinstance(new, str) else f"/{new[0]}/{new[1]}/")
    write(old, f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Page moved | Mayur Brass</title><link rel="canonical" href="{nu}"><meta http-equiv="refresh" content="0; url={nu}"><script>location.replace("{nu}")</script></head><body><p>This page has moved to <a href="{nu}">{nu}</a>.</p></body></html>')
# sitemap, robots, llms
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'<url><loc>{D}{u}</loc><lastmod>{S["lastmod"]}</lastmod><priority>{"1.0" if u=="/" else ("0.8" if u.count("/")<=2 else "0.6")}</priority></url>\n' for u in urls) + "</urlset>\n"
write("sitemap.xml", sm)
bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot", "Googlebot"]
write("robots.txt", "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in bots) + f"Sitemap: {D}/sitemap.xml\n")
ll = [f"# Mayur Products (India), MayurBrass", "",
      "> Manufacturer, retailer and exporter of brass builders hardware, stainless steel hardware, artware and architectural fittings, based in Hathras, Uttar Pradesh, India. In-house polishing, painting, lacquering and electroplating; custom design and development; exports to Europe, South East Asia and the USA.", "",
      f"- WhatsApp: {S['phone_display']}", f"- Email: {S['email']}", f"- Address: {S['street']}, {S['city']} - {S['pin']}, {S['state']}, India", f"- Website: {D}/", "",
      "## Key pages", f"- [About us]({D}/about/)", f"- [Contact and enquiries]({D}/contact/)", f"- [All products]({D}/products/)", "", f"- [Manufacturing and finishing]({D}/manufacturing/)", f"- [Custom manufacturing]({D}/custom-manufacturing/)", "", "## Product ranges"]
for c in CATS:
    ll.append(f"- [{c[1]}]({D}/{c[0]}/): " + ", ".join(p["short"] for p in BY_CAT[c[0]]))
    for p in BY_CAT[c[0]]: ll.append(f"  - [{p['short']}]({D}{p['url']})")
ll += ["", "## Standard finishes", "Polished Brass, Antique Brass, Satin Nickel, Satin Chrome, Polished Chrome; powder coating and anodised finishes on selected products.", ""]
write("llms.txt", "\n".join(ll))
write(".nojekyll", ""); write("CNAME", "mayurbrass.com")
print("pages:", len(urls), "| legacy redirects:", len(LEGACY))
