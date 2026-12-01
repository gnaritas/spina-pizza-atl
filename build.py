#!/usr/bin/env python3
"""build.py — Spina Pizza (Reynoldstown, Atlanta GA) template-v2 site.
Hand-rolled unique design (hot-pink Reynoldstown pizzeria identity), 8 pages.
All facts from grounding.json (press-sourced); no invented menu items.
Run: python3 build.py  -> public/*.html + css + sitemap/robots
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
CSS_DIR = os.path.join(PUB, "css")
os.makedirs(CSS_DIR, exist_ok=True)

ORIGIN = "https://spina-pizza-atl-demo.up.railway.app"
NAME = "Spina Pizza"
ADDR1 = "777 Memorial Dr SE, Suite B102"
CITYST = "Atlanta, GA 30316"
TEL_RAW = "tel:+140****7594"
TEL_TXT = "(404) 824-7594"
EMAIL = "admin@spinapizza.com"
MAPQ = "https://www.google.com/maps?q=777+Memorial+Dr+SE+Suite+B102,+Atlanta,+GA+30316&amp;output=embed"
UBER = "https://bit.ly/spinapizzaubereats"
IG = "https://www.instagram.com/spinapizza/"

HOURS_LINES = ("Monday — closed<br>"
               "Tuesday–Thursday — 4–10 PM<br>"
               "Friday–Saturday — 4 PM–midnight<br>"
               "Sunday — 4–10 PM")
HOURS_ONELINE = "Tue–Thu 4–10 PM · Fri–Sat 4 PM–midnight · Sun 4–10 PM · Mon closed"

NAV = [("/menu", "Menu"),
       ("/wood-fired-pizza-reynoldstown", "Wood-Fired Pies"),
       ("/late-night-slices", "Late Night"),
       ("/contact", "Visit")]

def head(title, desc, path, og_title=None, og_desc=None):
    canon = ORIGIN + path
    og_t = og_title or title
    og_d = og_desc or desc
    links = [
        '<link rel="icon" type="image/png" href="/favicon.png">',
        '<link rel="stylesheet" href="/css/site.css">',
        f'<link rel="canonical" href="{canon}">',
    ]
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:title" content="{og_t}">
<meta property="og:description" content="{og_d}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og_t}">
<meta name="twitter:description" content="{og_d}">
{os.linesep.join(links)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="wordmark" href="/">{NAME}<span>pizza · vino</span></a>
  <nav aria-label="Main">{''.join(f'<a href="{p}">{t}</a>' for p, t in NAV)}</nav>
  <a class="callpill" href="{TEL_RAW}">Call {TEL_TXT}</a>
</header>
"""

FOOTER = f"""<footer>
  <div class="footgrid">
    <div>
      <p class="flabel">Spina Pizza</p>
      <p>{ADDR1}<br>{CITYST}</p>
      <p><a href="{TEL_RAW}">{TEL_TXT}</a></p>
      <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <p class="flabel">Hours</p>
      <p>{HOURS_LINES}</p>
    </div>
    <div>
      <p class="flabel">Explore</p>
      <p><a href="/menu">Menu</a><br><a href="/wood-fired-pizza-reynoldstown">Wood-Fired Pies</a><br><a href="/late-night-slices">Late Night</a><br><a href="/contact">Visit &amp; Contact</a></p>
      <p><a href="{UBER}" rel="noopener">Order on Uber Eats</a></p>
    </div>
  </div>
  <p class="footline">{NAME} · Atlanta Dairies · Reynoldstown · Georgia</p>
</footer>
</body>
</html>
"""

def ld(blocks):
    return "\n".join(f'<script type="application/ld+json">\n{json.dumps(b, ensure_ascii=False)}\n</script>' for b in blocks)

RESTO = {
    "@context": "https://schema.org",
    "@type": "Restaurant",
    "name": NAME,
    "image": f"{ORIGIN}/og.png",
    "url": ORIGIN + "/",
    "telephone": "+1-404-824-7594",
    "email": EMAIL,
    "servesCuisine": ["Pizza", "Italian-American"],
    "priceRange": "$15-$40",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                "addressLocality": "Atlanta", "addressRegion": "GA",
                "postalCode": "30316", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": 33.74624, "longitude": -84.36034},
    "hasMap": "https://www.google.com/maps?q=777+Memorial+Dr+SE+Suite+B102,+Atlanta,+GA+30316",
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday"], "opens": "16:00", "closes": "22:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Friday", "Saturday"], "opens": "16:00", "closes": "24:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "16:00", "closes": "22:00"},
    ],
    "sameAs": [IG],
}

def faq(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}

def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1,
                                 "name": n, "item": ORIGIN + p} for i, (n, p) in enumerate(items)]}

def service(name, desc, path):
    return {"@context": "https://schema.org", "@type": "FoodService",
            "name": name, "description": desc,
            "serviceType": name, "url": ORIGIN + path,
            "provider": {"@type": "Restaurant", "name": NAME,
                         "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                                     "addressLocality": "Atlanta", "addressRegion": "GA",
                                     "postalCode": "30316", "addressCountry": "US"}},
            "areaServed": [{"@type": "AdministrativeArea", "name": "Reynoldstown, Atlanta"},
                           {"@type": "City", "name": "Atlanta"}]}

# ---------------- HOME ----------------
HOME_FAQ = [
    ("What are your hours?", "Tuesday–Thursday 4–10 PM, Friday–Saturday 4 PM–midnight, Sunday 4–10 PM. Monday we're closed."),
    ("Do you serve late-night?", "Yes — late-night slices run Friday and Saturday from 10 PM to midnight."),
    ("Can I get pizza delivered?", "Delivery runs through Uber Eats."),
    ("Do you pour wine?", "Natural wine is the core of the bar — white, red, sparkling and orange by the glass, plus amari and spritzes. No hard liquor."),
    ("What style of pizza do you make?", "Long-fermented 12-inch pies baked to order in two custom wood-fire ovens — soft, foldable crusts, red-sauce toppings, from a family that has run pizzerias for two decades."),
]

home = head(
    "Spina Pizza — Wood-Fired Pies &amp; Italian-American Kitchen in Reynoldstown, Atlanta",
    "Spina Pizza serves seven 12-inch wood-fired pies, Italian-American plates, natural wine and late-night slices at Atlanta Dairies, Reynoldstown. Open Tuesday through Sunday.",
    "/") + f"""<main id="main">
<section class="hero">
  <p class="kick">Reynoldstown · Atlanta Dairies · Atlanta, GA</p>
  <h1>Wood-fired pies,<br><span class="swipe">red sauce</span>, and a<br>lot of pink.</h1>
  <p class="sub">A neighborhood pizzeria from Anthony Spina Jr. — son of O4W Pizza's founder — serving seven 12-inch pies, Italian-American comfort plates, natural wine and spritzes inside the Atlanta Dairies campus.</p>
  <p class="ctarow"><a class="btn" href="/menu">See the menu</a> <a class="btn ghost" href="{TEL_RAW}">Call {TEL_TXT}</a></p>
</section>

<section class="infoband">
  <div><p class="flabel">Find us</p><p>{ADDR1}<br>{CITYST}</p><p><a href="https://www.google.com/maps?q=777+Memorial+Dr+SE+Suite+B102,+Atlanta,+GA+30316" rel="noopener">Get directions</a></p></div>
  <div><p class="flabel">Hours</p><p>{HOURS_LINES}</p></div>
  <div><p class="flabel">Order</p><p><a href="{UBER}" rel="noopener">Delivery on Uber Eats</a></p><p>Late-night slices Fri &amp; Sat, 10 PM–midnight</p></div>
</section>

<section class="wrap">
  <iframe title="Map showing Spina Pizza at 777 Memorial Dr SE, Atlanta, GA" src="https://www.google.com/maps?q=777+Memorial+Dr+SE+Suite+B102,+Atlanta,+GA+30316&amp;output=embed" width="100%" height="340" loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe>
</section>

<section class="wrap">
  <p class="kick">The pies</p>
  <h2>Seven 12-inch pies, two wood-fire ovens</h2>
  <p class="lead">Baked to order with softer, foldable crusts — priced $20–$28, with rotating specials. These are the ones Atlanta Magazine's November 2026 feature singled out:</p>
  <div class="cards">
    <article class="card"><h3>La Rossa</h3><p>Jersey tomato, garlic, oregano — the simple red that the Spina family grew up on.</p></article>
    <article class="card"><h3>Funghi</h3><p>Crème fraîche, roasted garlic, pecorino, mozzarella, rosemary and oyster mushrooms.</p></article>
    <article class="card"><h3>The throwbacks</h3><p>The pop-up lineup — margherita, funghi and the pepperoni-and-hot-honey Hot Boy — carries forward in evolved form.</p></article>
  </div>
  <p class="moreline"><a href="/wood-fired-pizza-reynoldstown">More on the wood-fire kitchen →</a> · <a href="/menu">Full menu →</a></p>
</section>

<section class="wrap alt">
  <p class="kick">Not just pizza</p>
  <h2>Red-sauce comfort, cooked in the brick oven too</h2>
  <ul class="menulist">
    <li><span>Steak pizzaiola — “pizza man's steak” — with broccoli rabe</span></li>
    <li><span>Potato croquettes with red sauce</span></li>
    <li><span>Classic chopped salad</span></li>
    <li><span>Wood-roasted lasagna · Lasagna for Two, $40 — beef and pork Bolognese</span></li>
    <li><span>Long hot peppers, stuffed with sausage, provolone, Sunday gravy and crisp focaccia, $15</span></li>
    <li><span>Dolci: cassata al forno, a Sicilian baked pastry the chef calls a forgotten dessert, and a spumoni pavlova</span></li>
  </ul>
</section>

<section class="wrap">
  <p class="kick">The bar</p>
  <h2>Natural wine, amari, spritzes — no hard liquor</h2>
  <p class="lead">House pours run white, red, sparkling and orange, with bottles and extra glasses rotating daily. Beer stays short: an Italian pick plus a local from Three Taverns, right here on the BeltLine.</p>
</section>

<section class="lategate wrap">
  <div class="lateinner">
    <p class="kick">Friday &amp; Saturday</p>
    <h2>Late-night slices, 10 PM to midnight</h2>
    <p>A nod to the chef's Jersey childhood — the room is open until midnight on weekend nights.</p>
    <p><a class="btn" href="/late-night-slices">Late night at Spina</a></p>
  </div>
</section>

<section class="wrap alt">
  <p class="kick">The room</p>
  <h2>Warehouse bones, flamingo-pink heart</h2>
  <p class="lead">Brick walls, an L-shaped banquette, vintage china and hot pink everywhere — from the neon to the pizza boxes to the bathrooms. A hundred seats, built for messy, joyful Italian-American dining.</p>
  <div class="cards">
    <blockquote class="card quote"><p>“Spina sets a high bar for your neighborhood pizzeria” — 8.7, The Infatuation</p><a href="https://www.theinfatuation.com/atlanta/reviews/spina-pizza" rel="noopener">Read the review</a></blockquote>
    <blockquote class="card quote"><p>“Part Jersey and part Italian-American red-sauce comfort” — Atlanta Magazine, November 2026</p><a href="https://www.atlantamagazine.com/dining-news/after-five-years-of-delays-spina-pizza-is-finally-opening-at-atlanta-dairies/" rel="noopener">Read the feature</a></blockquote>
    <blockquote class="card quote"><p>“A minimalist dining room trimmed in hot pink and vintage china” — Hoodline</p><a href="https://hoodline.com/2026/11/spina-pizza-opens-in-reynoldstown-after-roughly-five-years-of-delays-dad-s-legacy-intact/" rel="noopener">Read the report</a></blockquote>
  </div>
</section>

<section class="wrap">
  <p class="kick">The name behind the pie</p>
  <h2>Two decades in the pizza business, one new address</h2>
  <p class="lead">Anthony Spina Jr. grew up stretching dough at his father's pizzerias — first in Red Bank, New Jersey, then at O4W Pizza in Atlanta, where he worked until 2020. Spina Pizza started as a pop-up at 8Arm, found a home at Atlanta Dairies, and after roughly five years of building, delays and restarts, opened in August 2026. Next door at the Dairies, he's also chef and partner at Small Fry. This is his own place.</p>
  <p class="moreline"><a href="/contact">Visit &amp; contact →</a></p>
</section>

{ld([RESTO, faq(HOME_FAQ)])}
</main>
{FOOTER}"""

# ---------------- MENU ----------------
MENU_LD = {
    "@context": "https://schema.org",
    "@type": "Menu",
    "name": "Spina Pizza Menu",
    "inLanguage": "en",
    "hasMenuSection": [
        {"@type": "MenuSection", "name": "Pizza", "description": "Seven 12-inch wood-fired pies, $20–$28, with rotating specials."},
        {"@type": "MenuSection", "name": "Antipasti e Piatti", "description": "Italian-American plates and starters."},
        {"@type": "MenuSection", "name": "Dolci", "description": "Desserts."},
        {"@type": "MenuSection", "name": "Vino, Birra e Spritz", "description": "Natural wine, amari, spritzes, Italian and local beer."},
    ],
}

menu = head(
    "The Menu — Spina Pizza, Atlanta GA",
    "Wood-fired 12-inch pies ($20–$28), steak pizzaiola, lasagna for two, cassata al forno, natural wine and spritzes — the Spina Pizza menu in Reynoldstown, Atlanta.",
    "/menu") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">{NAME} · Reynoldstown</p>
  <h1>The menu</h1>
  <p class="sub">Short lineup, cooked to order. Pies rotate specials weekly; the plates below are the ones the press has called out. Menu changes with the seasons — call {TEL_TXT} to confirm the night's lineup.</p>
</section>

<section class="wrap">
  <p class="kick">Pizza</p>
  <h2>Seven 12-inch pies · $20–$28</h2>
  <ul class="menulist">
    <li><span>La Rossa — Jersey tomato, garlic, oregano</span></li>
    <li><span>Funghi — crème fraîche, roasted garlic, pecorino, mozzarella, rosemary, oyster mushrooms</span></li>
    <li><span>Pop-up throwbacks — margherita and the Hot Boy (pepperoni, hot honey) in evolved form</span></li>
    <li><span>Rotating specials — ask what the ovens are doing tonight</span></li>
  </ul>
  <p class="fineprint">Every pie baked in one of two custom wood-fire ovens. Soft, foldable Neapolitan-leaning crust, 12 inches.</p>
  <p class="moreline"><a href="/wood-fired-pizza-reynoldstown">How the pies are made →</a></p>
</section>

<section class="wrap alt">
  <p class="kick">Antipasti e Piatti</p>
  <h2>Starters and plates</h2>
  <ul class="menulist">
    <li><span>Long hot peppers</span><em>$15</em></li>
    <li class="note"><span>stuffed with sausage, provolone, Sunday gravy and crisped focaccia</span></li>
    <li><span>Steak pizzaiola with broccoli rabe</span></li>
    <li><span>Potato croquettes with red sauce</span></li>
    <li><span>Classic chopped salad</span></li>
    <li><span>Lasagna for Two</span><em>$40</em></li>
    <li class="note"><span>wood-roasted, beef and pork Bolognese — a whole wood-roasted lasagna is on the plates list too</span></li>
  </ul>
</section>

<section class="wrap">
  <p class="kick">Dolci</p>
  <h2>Something sweet to end on</h2>
  <ul class="menulist">
    <li><span>Cassata al forno — a Sicilian-style baked pastry the chef calls a forgotten dessert</span></li>
    <li><span>Spumoni pavlova — meringue, cream, nuts and cherry ice cream, gloriously nostalgic</span></li>
  </ul>
</section>

<section class="wrap alt">
  <p class="kick">Vino, Birra e Spritz</p>
  <h2>The bar program</h2>
  <ul class="menulist">
    <li><span>Natural wine — white, red, sparkling and orange by the glass, plus a rotating bottle list</span></li>
    <li><span>Amary and spritzes; playful cocktails. No hard liquor.</span></li>
    <li><span>Beer: one Italian pick, one local from Three Taverns</span></li>
  </ul>
</section>

{ld([MENU_LD, breadcrumb([("Home", "/"), ("Menu", "/menu")])])}
</main>
{FOOTER}"""

# ---------------- WOOD-FIRED DETAIL ----------------
wood = head(
    "Wood-Fired Pizza — Spina Pizza, Reynoldstown, Atlanta GA",
    "Two custom wood-fire ovens, long-fermented 12-inch dough, soft foldable crusts and red-sauce toppings — wood-fired pizza in Reynoldstown, Atlanta.",
    "/wood-fired-pizza-reynoldstown") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Wood-fired · Reynoldstown</p>
  <h1>Two ovens, one obsession</h1>
  <p class="sub">Everything the kitchen can touch, it touches with fire: every pie plus the wood-roasted lasagna come out of two custom-built wood-fire ovens at the center of the room.</p>
  <p class="ctarow"><a class="btn" href="{TEL_RAW}">Call {TEL_TXT}</a> <a class="btn ghost" href="/contact">Find the ovens</a></p>
</section>

<section class="wrap">
  <h2>The crust</h2>
  <p class="lead">Long-fermented, 12-inch dough baked to order. The crust is soft and foldable — a deliberate evolution from the stricter Neapolitan style the pop-up years were known for. Edges for tearing, centers for finishing.</p>
  <h2>The toppings</h2>
  <p class="lead">Red-sauce logic: Jersey tomato, garlic, oregano, pecorino, mozzarella, mushrooms, hot honey. The lineup stays at seven pies plus rotating specials — tight enough that everything ships at its best.</p>
  <h2>The lineage</h2>
  <p class="lead">Anthony Spina Jr. learned the trade at his father's O4W Pizza — Atlanta's Old Fourth Ward stall famous for square Grandma pies — before splitting off in 2020. The pies at {NAME} carry that family's handling with a lighter, newer hand on the flavors.</p>
  <p class="moreline"><a href="/menu">See the full pie lineup →</a></p>
</section>

{ld([service("Wood-Fired Pizza", "12-inch wood-fired pies baked to order in two custom ovens, Reynoldstown, Atlanta.", "/wood-fired-pizza-reynoldstown"), breadcrumb([("Home", "/"), ("Wood-Fired Pies", "/wood-fired-pizza-reynoldstown")])])}
</main>
{FOOTER}"""

# ---------------- LATE NIGHT DETAIL ----------------
late = head(
    "Late-Night Slices (Fri &amp; Sat) — Spina Pizza, Atlanta GA",
    "Late-night pizza slices Friday and Saturday from 10 PM to midnight at Spina Pizza, Atlanta Dairies, Reynoldstown. The room is open until midnight on weekend nights.",
    "/late-night-slices") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Friday &amp; Saturday nights</p>
  <h1>Late-night slices,<br>10 PM to midnight</h1>
  <p class="sub">When the dinner rush thins, the ovens stay lit. Slices come out from ten until close — a nod to the chef's childhood nights in New Jersey.</p>
  <p class="ctarow"><a class="btn" href="{TEL_RAW}">Call {TEL_TXT}</a> <a class="btn ghost" href="/contact">Get directions</a></p>
</section>

<section class="wrap">
  <h2>How the night runs</h2>
  <p class="lead">Friday and Saturday the room is open from 4 PM until midnight, with full dinner service early in the evening and late-night slices from 10. The bar keeps pouring natural wine, spritzes and amari as long as the room is open.</p>
  <p class="lead">Other nights: Tuesday through Thursday and Sunday we close at 10 PM, and Monday is the oven's day off.</p>
  <p class="moreline"><a href="/menu">Menu →</a> · <a href="{UBER}" rel="noopener">Order on Uber Eats →</a></p>
</section>

{ld([service("Late-Night Pizza Slices", "Slice service from 10 PM to midnight, Friday and Saturday, in Reynoldstown, Atlanta.", "/late-night-slices"), breadcrumb([("Home", "/"), ("Late Night", "/late-night-slices")])])}
</main>
{FOOTER}"""

# ---------------- CONTACT ----------------
contact = head(
    "Visit &amp; Contact — Spina Pizza, Atlanta GA",
    "Spina Pizza at Atlanta Dairies, 777 Memorial Dr SE Suite B102, Atlanta GA 30316. Hours, directions, phone (404) 824-7594, email and a message form.",
    "/contact") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Atlanta Dairies · Reynoldstown</p>
  <h1>Visit Spina Pizza</h1>
  <p class="sub">Inside the Atlanta Dairies campus on Memorial Drive SE, between Reynoldstown and Cabbagetown — look for the pink.</p>
</section>

<section class="wrap">
  <div class="visitgrid">
    <div>
      <p class="flabel">Address</p>
      <p>{ADDR1}<br>{CITYST}</p>
      <p><a href="https://www.google.com/maps?q=777+Memorial+Dr+SE+Suite+B102,+Atlanta,+GA+30316" rel="noopener">Open in Google Maps</a></p>
      <p class="flabel">Hours</p>
      <p>{HOURS_LINES}</p>
      <p class="flabel">Contact</p>
      <p><a href="{TEL_RAW}">{TEL_TXT}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p class="flabel">Delivery</p>
      <p><a href="{UBER}" rel="noopener">Order on Uber Eats</a></p>
    </div>
    <form class="cform" method="post" action="/contact">
      <p class="flabel">Send a note</p>
      <label for="f-name">Your name</label>
      <input id="f-name" name="name" type="text" autocomplete="name" required>
      <label for="f-contact">Email or phone</label>
      <input id="f-contact" name="contact" type="text" autocomplete="email" required>
      <label for="f-message">Message</label>
      <textarea id="f-message" name="message" rows="5" required></textarea>
      <button class="btn" type="submit">Send message</button>
      <p class="fineprint">Big group, takeout order or press? This form lands with the restaurant, and {TEL_TXT} reaches the floor fastest.</p>
    </form>
  </div>
  <div class="mapbox">
    <iframe title="Map showing Spina Pizza at 777 Memorial Dr SE, Atlanta, GA" src="{MAPQ}" width="100%" height="340" loading="eager" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</section>

{ld([{"@context": "https://schema.org", "@type": "ContactPage", "name": "Visit & Contact — " + NAME, "url": ORIGIN + "/contact"}, breadcrumb([("Home", "/"), ("Visit", "/contact")])])}
</main>
{FOOTER}"""

# ---------------- PRIVACY ----------------
privacy = head(
    "Privacy — Spina Pizza, Atlanta GA",
    "How Spina Pizza handles the details you send through the contact form: no trackers, no third-party scripts, no cookies, no selling of your information.",
    "/privacy") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Spina Pizza</p>
  <h1>Privacy</h1>
</section>

<section class="wrap">
  <h2>What this site collects</h2>
  <p class="lead">This site sets no cookies and runs no third-party scripts or trackers. Pages are plain HTML and one stylesheet.</p>
  <h2>The contact form</h2>
  <p class="lead">If you send a note through the contact form, the name, email or phone, and message you enter are sent to {NAME} so the team can reply. They're used for that reply — not for marketing lists, and not sold or shared.</p>
  <h2>Visiting in person</h2>
  <p class="lead">Call {TEL_TXT} or write {EMAIL} any time with a privacy question.</p>
</section>

{ld([{"@context": "https://schema.org", "@type": "WebPage", "name": "Privacy — " + NAME, "url": ORIGIN + "/privacy"}, breadcrumb([("Home", "/"), ("Privacy", "/privacy")])])}
</main>
{FOOTER}"""

# ---------------- 404 / THANKS ----------------
nf = head(
    "Page Not Found — Spina Pizza, Atlanta GA",
    "That page isn't on the Spina Pizza site — head back to the menu, the wood-fire story, late-night slices, or the visit page.",
    "/404") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Oven's cold</p>
  <h1>404 — that page doesn't exist</h1>
  <p class="sub">Try one of these instead:</p>
  <p class="ctarow"><a class="btn" href="/menu">Menu</a> <a class="btn ghost" href="/contact">Visit</a> <a class="btn ghost" href="/late-night-slices">Late night</a></p>
</section>
</main>
{FOOTER}"""

th = head(
    "Thanks — We Got Your Message | Spina Pizza, Atlanta GA",
    "Your message is on its way to Spina Pizza in Reynoldstown, Atlanta. The team will get back to you soon.",
    "/thanks") + f"""<main id="main">
<section class="pagehead">
  <p class="kick">Message sent</p>
  <h1>Thanks — we'll get back to you</h1>
  <p class="sub">Your note is on its way to the restaurant. In a hurry? Call {TEL_TXT} — the floor answers fastest. Or keep browsing:</p>
  <p class="ctarow"><a class="btn" href="/menu">See the menu</a> <a class="btn ghost" href="/">Home</a></p>
</section>
</main>
{FOOTER}"""

# ---------------- CSS ----------------
CSS = """
:root{--pink:#ff5c9e;--pinksoft:#ffd9e7;--ink:#22191d;--red:#a4243b;--cream:#fff6f1;--paper:#fffdfb;--line:#ead7cf;--muted:#7d6a70}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--cream);color:var(--ink);font:17px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
h1,h2,h3{font-family:Georgia,"Times New Roman",serif;line-height:1.08;margin:0 0 .6rem;letter-spacing:-.01em}
h1{font-size:clamp(2.3rem,6vw,4rem)}
h2{font-size:clamp(1.7rem,4vw,2.5rem)}
h3{font-size:1.25rem}
p{margin:0 0 1rem}
a{color:var(--red);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--pink);text-decoration:none}
.skip{position:absolute;left:-9999px}
.skip:focus{left:1rem;top:1rem;background:var(--ink);color:#fff;padding:.6rem 1rem;border-radius:4px}
header.site{display:flex;align-items:center;gap:1.4rem;flex-wrap:wrap;padding:.9rem clamp(1rem,4vw,2.5rem);background:rgba(255,246,241,.96);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:9}
.wordmark{font-family:Georgia,serif;font-weight:700;font-size:1.35rem;color:var(--ink);text-decoration:none;display:flex;align-items:baseline;gap:.5rem}
.wordmark span{font-family:-apple-system,sans-serif;font-weight:600;font-size:.62rem;letter-spacing:.22em;text-transform:uppercase;color:var(--pink)}
header nav{display:flex;gap:1.1rem;flex-wrap:wrap;margin-right:auto}
header nav a{color:var(--ink);text-decoration:none;font-size:.95rem;font-weight:600;border-bottom:2px solid transparent;padding-bottom:2px}
header nav a:hover{border-color:var(--pink);color:var(--ink)}
.callpill{white-space:nowrap;background:var(--ink);color:#fff;text-decoration:none;font-size:.92rem;font-weight:600;padding:.55rem .95rem;border-radius:999px}
.callpill:hover{background:var(--pink);color:var(--ink)}
.hero{padding:clamp(3.5rem,9vw,7rem) clamp(1rem,4vw,2.5rem) clamp(2.5rem,6vw,4.5rem);max-width:1080px}
.kick{font-size:.78rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--pink);margin-bottom:.7rem}
.swipe{box-shadow:inset 0 -.18em var(--pink)}
.sub{max-width:38rem;font-size:1.08rem;color:#4a3d42}
.ctarow{display:flex;gap:.8rem;flex-wrap:wrap}
.btn{display:inline-block;background:var(--pink);color:var(--ink);font-weight:700;text-decoration:none;padding:.8rem 1.4rem;border-radius:4px;border:2px solid var(--ink)}
.btn:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.btn.ghost{background:transparent;color:var(--ink)}
.btn.ghost:hover{background:var(--ink);color:#fff;border-color:var(--ink)}
.infoband{background:var(--ink);color:#f3e8e4;padding:2.4rem clamp(1rem,4vw,2.5rem);display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:2rem}
.infoband .flabel{color:var(--pink)}
.infoband a{color:#ffd9e7}
.infoband p:last-child{margin-bottom:0}
.wrap{max-width:1080px;padding:clamp(2.4rem,6vw,4rem) clamp(1rem,4vw,2.5rem)}
.wrap.alt{background:var(--pinksoft);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.lead{max-width:46rem;font-size:1.02rem}
.moreline{margin-top:1.4rem;font-weight:700}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:1.2rem;margin-top:1.6rem}
.card{background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--pink);border-radius:8px;padding:1.4rem 1.4rem 1.1rem;box-shadow:0 12px 26px rgba(34,25,29,.07)}
.card p:last-of-type{margin-bottom:.4rem}
.quote{font-family:Georgia,serif;font-size:1.05rem}
.menulist{list-style:none;margin:0;padding:0;max-width:46rem}
.menulist li{display:flex;justify-content:space-between;gap:1.2rem;align-items:baseline;padding:.7rem 0;border-bottom:1px dashed var(--line)}
.menulist li em{font-family:Georgia,serif;font-style:normal;font-weight:700;color:var(--red);white-space:nowrap}
.menulist li.note{border-bottom:none;padding:.15rem 0 .9rem;display:block}
.menulist li.note span{font-size:.92rem;color:var(--muted)}
.fineprint{font-size:.86rem;color:var(--muted);margin-top:.9rem}
.pagehead{padding:clamp(2.8rem,7vw,5rem) clamp(1rem,4vw,2.5rem) 1.8rem;max-width:1080px}
.lategate{background:var(--pink);border-radius:14px;margin-inline:clamp(1rem,4vw,2.5rem);padding:0}
.lateinner{padding:clamp(2.2rem,5vw,3.4rem)}
.lategate .kick{color:var(--ink);opacity:.75}
.lategate .btn{background:var(--ink);color:#fff;border-color:var(--ink)}
.visitgrid{display:grid;grid-template-columns:1fr 1.2fr;gap:2.6rem;margin-bottom:2.2rem}
.cform{background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--pink);border-radius:8px;padding:1.6rem;box-shadow:0 12px 26px rgba(34,25,29,.07)}
.cform label{display:block;font-size:.82rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;margin:.9rem 0 .3rem}
.cform label:first-of-type{margin-top:0}
.cform input,.cform textarea{width:100%;font:inherit;padding:.65rem .8rem;border:1px solid var(--line);border-radius:6px;background:#fff}
.cform .btn{margin-top:1.1rem}
.mapbox iframe{border:0;border-radius:12px;display:block;box-shadow:0 12px 26px rgba(34,25,29,.12)}
footer{background:var(--ink);color:#efe2de;padding:2.8rem clamp(1rem,4vw,2.5rem) 2rem;margin-top:2rem}
.footgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:2rem;max-width:1080px}
.flabel{font-size:.76rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:var(--pink);margin-bottom:.5rem}
footer a{color:#ffd9e7}
.footline{max-width:1080px;margin:2rem 0 0;padding-top:1.2rem;border-top:1px solid #3a2d33;font-size:.84rem;color:#b99aa6}
@media (max-width:760px){.visitgrid{grid-template-columns:1fr}header.site{gap:.8rem}.hero h1{letter-spacing:-.02em}}
"""

# ---------------- sitemap / robots ----------------
CORE = ["/", "/menu", "/wood-fired-pizza-reynoldstown", "/late-night-slices", "/contact", "/privacy"]
sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
""" + "".join(f"<url><loc>{ORIGIN}{p}</loc><lastmod>2026-12-01</lastmod></url>\n" for p in CORE) + "</urlset>\n"

robots = f"""User-agent: *
Allow: /

Sitemap: {ORIGIN}/sitemap.xml
"""

pages = {"index.html": home, "menu.html": menu,
         "wood-fired-pizza-reynoldstown.html": wood, "late-night-slices.html": late,
         "contact.html": contact, "privacy.html": privacy,
         "404.html": nf, "thanks.html": th}

for fn, html in pages.items():
    with open(os.path.join(PUB, fn), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"wrote {fn} {len(html)}")

with open(os.path.join(CSS_DIR, "site.css"), "w", encoding="utf-8") as f:
    f.write(CSS)
print(f"wrote css/site.css {len(CSS)}")
with open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap)
with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
    f.write(robots)
print("wrote sitemap.xml robots.txt")
print("BUILD OK")
