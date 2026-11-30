#!/usr/bin/env python3
# Rain Drip LLC — static site generator. Edit THIS file, never the built *.html.
import os

OUT = os.path.dirname(os.path.abspath(__file__))
ASSET_VER = "6"  # bump to bust CSS/JS cache on redeploy

# ---------------------------------------------------------------- brand assets
def logo(light=False):
    # Recreated RainDrip wordmark (swap for the official PNG when supplied).
    main = "#ffffff" if light else "#071233"
    drop = "#0A5CFF"
    return f'''<svg viewBox="0 0 260 56" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rain Drip Weather Essentials">
<g font-family="Clash Display, Space Grotesk, sans-serif" font-weight="700">
<text x="0" y="34" font-size="34" fill="{main}">Rain</text>
<path d="M92 11c6 7 10 12 10 18a10 10 0 11-20 0c0-6 4-11 10-18z" fill="{drop}"/>
<circle cx="95" cy="30" r="3" fill="#7FEFE8" opacity=".9"/>
<text x="108" y="34" font-size="34" fill="{drop}">Drip</text>
</g>
<text x="2" y="50" font-family="Satoshi, Inter, sans-serif" font-weight="600" letter-spacing="4" font-size="9.5" fill="{'#9FB6EE' if light else '#5A647A'}">WEATHER ESSENTIALS</text>
</svg>'''

NAVITEMS = [
    ("index.html","Home"),
    ("shop.html","Shop Collections"),
    ("subscription.html","Subscription"),
    ("about.html","About"),
    ("back-to-school.html","Back-to-School"),
    ("faq.html","FAQ"),
    ("contact.html","Contact"),
]

def nav(active):
    lis = "".join(
        f'<li><a href="{href}" class="{"active" if href==active else ""}">{label}</a></li>'
        for href,label in NAVITEMS
    )
    return f'''<header class="nav">
  <div class="wrap nav-inner">
    <a class="nav-logo" href="index.html" aria-label="Rain Drip home">{logo()}</a>
    <nav><ul class="nav-links">{lis}</ul></nav>
    <div class="nav-cta">
      <a href="coming-soon.html" class="btn btn-primary">Join Launch List</a>
      <button class="nav-toggle" aria-label="Menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>'''

def announce():
    return ('<div class="announce"><b>COMING MAY 1, 2027</b> &nbsp;·&nbsp; '
            'Stay Dry. Stay Cool. Stay Ready. &nbsp;·&nbsp; '
            '<a href="coming-soon.html" style="text-decoration:underline">Join the launch list →</a></div>')

SOCIAL = '''<div class="socials">
  <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24"><path d="M12 2.2c3.2 0 3.6 0 4.9.1 1.2.1 1.8.3 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.1.4.3 1 .4 2.2.1 1.3.1 1.7.1 4.9s0 3.6-.1 4.9c-.1 1.2-.3 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.1-1 .3-2.2.4-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-1.2-.1-1.8-.3-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.1-.4-.3-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.9c.1-1.2.3-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.1 1-.3 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 3.2A6.6 6.6 0 1012 18.6 6.6 6.6 0 0012 5.4zm0 10.9A4.3 4.3 0 1112 7.7a4.3 4.3 0 010 8.6zM18.9 5a1.5 1.5 0 11-3 0 1.5 1.5 0 013 0z"/></svg></a>
  <a href="#" aria-label="TikTok"><svg viewBox="0 0 24 24"><path d="M16.5 3c.3 2.1 1.5 3.6 3.5 3.8V9c-1.3.1-2.5-.3-3.5-1v6.6c0 3.3-2.6 5.6-5.6 5.6A5.6 5.6 0 015.3 14a5.6 5.6 0 015.6-5.6c.3 0 .6 0 .9.1v2.6a3 3 0 00-.9-.1 3 3 0 103 3V3h2.6z"/></svg></a>
  <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24"><path d="M22 12a10 10 0 10-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.2c-1.2 0-1.6.8-1.6 1.5V12h2.7l-.4 2.9h-2.3v7A10 10 0 0022 12z"/></svg></a>
  <a href="#" aria-label="Pinterest"><svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-3.6 19.3c-.1-.8-.2-2 0-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.4 1.8-2.4.9 0 1.3.6 1.3 1.4 0 .9-.5 2.2-.8 3.4-.2 1 .5 1.8 1.5 1.8 1.8 0 3.1-1.9 3.1-4.6 0-2.4-1.7-4.1-4.2-4.1a4.3 4.3 0 00-4.5 4.3c0 .9.3 1.4.8 2 .1.1.1.2.1.4l-.3 1.1c0 .2-.2.2-.4.1-1.1-.5-1.7-1.9-1.7-3.1 0-2.5 2-5.5 6.1-5.5 3.3 0 5.4 2.4 5.4 4.9 0 3.4-1.9 5.9-4.6 5.9-.9 0-1.8-.5-2.1-1.1l-.6 2.2c-.2.8-.7 1.7-1 2.3A10 10 0 1012 2z"/></svg></a>
</div>'''

def footer():
    def col(title, items):
        lis = "".join('<li><a href="{}">{}</a></li>'.format(h, l) for h, l in items)
        return '<div><h5>{}</h5><ul>{}</ul></div>'.format(title, lis)
    shop_links = [("shop.html","Stay Cool"),("shop.html","Stay Dry"),("shop.html","Stay Ready"),("shop.html","Umbrella Queen")]
    company = [("about.html","About Rain Drip"),("back-to-school.html","Back-to-School Ready"),("coming-soon.html","Coming Soon"),("contact.html","Contact Us")]
    support = [("faq.html","FAQ"),("shipping-returns.html","Shipping & Returns"),("privacy.html","Privacy Policy")]
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        {logo(light=True)}
        <p>South Florida–born weather essentials where fashion meets preparedness. For families, students, travelers &amp; everyday go-getters.</p>
        <div class="foot-tag"><span class="d">Stay Dry.</span> <span class="c">Stay Cool.</span> <span class="r">Stay Ready.</span></div>
        {SOCIAL}
      </div>
      {col("Shop", shop_links)}
      {col("Company", company)}
      <div class="foot-news">
        <h5>Join the launch list</h5>
        <p style="font-size:.88rem;margin-bottom:12px">Be first to shop on May 1, 2027. Early-list perks + drop alerts.</p>
        <form data-capture="footer-newsletter">
          <input type="email" name="email" placeholder="your@email.com" required>
          <button type="submit" class="btn btn-pink" style="width:100%;justify-content:center">Notify Me</button>
        </form>
      </div>
    </div>
    <div class="footer-bot">
      <span>© 2026 Rain Drip LLC · A proudly family-owned South Florida company · Est. 2026 · Miami, FL, USA · Customer care: hello@raindripllc.com</span>
      <span><a href="privacy.html">Privacy</a> · <a href="shipping-returns.html">Shipping &amp; Returns</a> · <a href="faq.html">FAQ</a> · <a href="contact.html">Contact</a></span>
    </div>
  </div>
</footer>'''

def page(filename, title, active, body, desc):
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Rain Drip LLC</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title} · Rain Drip LLC">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#071233">
<link rel="preconnect" href="https://api.fontshare.com">
<link href="https://api.fontshare.com/v2/css?f[]=clash-display@600,700&f[]=satoshi@400,500,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css?v={ASSET_VER}">
</head>
<body>
{announce()}
{nav(active)}
<main>
{body}
</main>
{footer()}
<script src="assets/app.js?v={ASSET_VER}"></script>
</body>
</html>'''
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(html)
    print("wrote", filename)

# ---------------------------------------------------------------- shared blocks
def countdown_block(dark=True):
    cls = ""
    return '''<div class="countdown" data-countdown>
      <div class="cd-cell"><div class="num" data-d>00</div><div class="lab">Days</div></div>
      <div class="cd-cell"><div class="num" data-h>00</div><div class="lab">Hrs</div></div>
      <div class="cd-cell"><div class="num" data-m>00</div><div class="lab">Min</div></div>
      <div class="cd-cell"><div class="num" data-s>00</div><div class="lab">Sec</div></div>
    </div>'''

def waitlist_inline(ctype="hero-waitlist"):
    return f'''<form class="wl-form" data-capture="{ctype}">
      <input type="email" name="email" placeholder="Enter your email for early access" required>
      <button type="submit" class="btn btn-pink btn-lg">Join Launch List</button>
    </form>'''

TAGLINE_TRI = '<span class="tagline"><span class="d">Stay Dry.</span> <span class="c">Stay Cool.</span> <span class="r">Stay Ready.</span></span>'

# photo card media with a brand-tinted scrim for text legibility
def colmedia(img, tag, title, scrim):
    return (f'<div class="col-media photo" style="background-image:{scrim}, url(assets/img/{img})">'
            f'<span class="tag">{tag}</span><h3>{title}</h3></div>')
SCRIM_COOL  = 'linear-gradient(150deg,rgba(10,92,255,.55),rgba(25,211,204,.42))'
SCRIM_DRY   = 'linear-gradient(150deg,rgba(7,18,51,.62),rgba(10,92,255,.35))'
SCRIM_READY = 'linear-gradient(150deg,rgba(0,51,204,.5),rgba(236,10,141,.5))'

# ================================================================ PAGE CONTENT

# ---- HOME -------------------------------------------------------------------
HOME = f'''
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <span class="hero-eyebrow">🌴 South Florida · Weather Essentials</span>
      <h1>Rain<br>Drip</h1>
      {TAGLINE_TRI}
      <p class="lede">Your everyday destination for stylish weather essentials. From sunny days to unexpected rain, Rain Drip helps you stay prepared for whatever the forecast brings.</p>
      <div class="hero-cta">
        <a href="shop.html" class="btn btn-light btn-lg">Explore Collections</a>
        <a href="coming-soon.html" class="btn btn-ghost btn-lg" style="color:#fff;border-color:#fff">Coming May 1, 2027</a>
      </div>
      {waitlist_inline()}
      <p class="wl-note">No spam — just first dibs on the drop + early-list perks.</p>
    </div>
    <div class="hero-art">
      <div class="hero-photo">
        <img src="assets/img/hero.jpg" alt="Stylish woman with a colorful Rain Drip umbrella in the rain" loading="eager">
        <div class="cd-float">
          <div class="lab-top">Official launch in</div>
          {countdown_block()}
        </div>
      </div>
    </div>
  </div>
</section>

<!-- value props -->
<section>
  <div class="wrap">
    <div class="props">
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 3c4 4 7 7 7 11a7 7 0 01-14 0c0-4 3-7 7-11z"/></svg></div><h4>Weather-Ready</h4><p>Engineered for Florida sun, surprise storms & everything between.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 2l2.4 7.4H22l-6 4.5 2.3 7.1L12 16.6 5.7 21l2.3-7.1-6-4.5h7.6z"/></svg></div><h4>Fashion-Forward</h4><p>Pieces you'll actually want to carry — bold prints, clean lines.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M3 10h18M7 15h4M6 4h12a2 2 0 012 2v12a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2z"/></svg></div><h4>Affordable</h4><p>Smart, everyday pricing for families, students & travelers.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 00-4-4H7a4 4 0 00-4 4v2M9 7a3 3 0 106 0 3 3 0 00-6 0M23 21v-2a4 4 0 00-3-3.9"/></svg></div><h4>Family-First</h4><p>Kid raincoats, matching boots & back-to-school preparedness kits.</p></div>
    </div>
  </div>
</section>

<!-- the promise -->
<section>
  <div class="wrap">
    <div class="sec-head"><div class="kicker">The Rain Drip Promise</div><h2>A brand families can count on</h2><p>Family-owned and built to last — we stand behind every product we make.</p></div>
    <div class="props">
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 21s-7-4.5-7-10a4 4 0 017-2 4 4 0 017 2c0 5.5-7 10-7 10z"/></svg></div><h4>Family-Owned</h4><p>Proudly built and run by a South Florida family — not a faceless brand.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 2l2.8 6 6.6.6-5 4.3 1.5 6.5-5.9-3.5-5.9 3.5 1.5-6.5-5-4.3 6.6-.6z"/></svg></div><h4>Quality Guaranteed</h4><p>Made for real weather and backed by our satisfaction promise.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M6 10V8a6 6 0 0112 0v2M5 10h14v10H5z"/></svg></div><h4>Secure Checkout</h4><p>Safe, encrypted payments you can trust at launch.</p></div>
      <div class="prop" data-reveal><div class="ic"><svg viewBox="0 0 24 24"><path d="M3 13h13V6H3zM16 9h4l1 4v3h-5zM7 18a2 2 0 11-4 0 2 2 0 014 0zM19 18a2 2 0 11-4 0 2 2 0 014 0z"/></svg></div><h4>Ships Across the U.S.</h4><p>Fast, tracked delivery to families nationwide.</p></div>
    </div>
  </div>
</section>

<!-- collections -->
<section class="bg-mist">
  <div class="wrap">
    <div class="sec-head">
      <div class="kicker">Shop Our Collections</div>
      <h2>Three ways to stay ready</h2>
      <p>Built around South Florida's climate — cool you off, keep you dry, and keep the whole family prepared.</p>
    </div>
    <div class="grid-3">
      <div class="col-card cool" data-reveal>
        {colmedia("stay-cool.jpg","Stay Cool","Beat the Heat",SCRIM_COOL)}
        <div class="col-body"><ul>
          <li>Rechargeable mini handheld fans</li><li>Portable misting fans</li><li>Cooling towels</li><li>Cooling water bottles</li><li>Fashion sunglasses</li>
        </ul><div class="col-foot"><a href="shop.html" class="pill pill-wait">Coming Soon · Join Waitlist</a></div></div>
      </div>
      <div class="col-card dry" data-reveal>
        {colmedia("stay-dry.jpg","Stay Dry","Rain, Handled",SCRIM_DRY)}
        <div class="col-body"><ul>
          <li>Compact umbrellas</li><li>Large adult umbrellas</li><li>Children's umbrellas</li><li>Children's raincoats</li><li>Matching rain boots</li>
        </ul><div class="col-foot"><a href="shop.html" class="pill pill-wait">Coming Soon · Join Waitlist</a></div></div>
      </div>
      <div class="col-card ready" data-reveal>
        {colmedia("kids.jpg","Stay Ready","Always Prepared",SCRIM_READY)}
        <div class="col-body"><ul>
          <li>Elementary raincoat + rain-boot preorder sets</li><li>Middle-school weather essentials kits</li><li>Seasonal preparedness kits</li>
        </ul><div class="col-foot"><a href="back-to-school.html" class="pill pill-soon">Preorder Interest Open</a></div></div>
      </div>
    </div>
    <div class="center mt"><a href="shop.html" class="btn btn-primary btn-lg">View All Collections</a></div>
  </div>
</section>

<!-- Umbrella Queen flagship -->
<section class="bg-ink">
  <div class="wrap">
    <div class="sec-head">
      <div class="kicker" style="color:var(--gold)">👑 Future Concept · Flagship Preview</div>
      <h2>The Umbrella Queen Collection</h2>
      <p>A statement bag that opens into a real umbrella — handbag to umbrella in seconds. Fashion-forward protection for the woman who refuses to choose between style and staying dry.</p>
    </div>
    <div class="feat-row">
      <div class="feat"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 2l3 6 6 .5-4.5 4 1.5 6-6-3.5L6 18.5 7.5 12.5 3 8.5 9 8z"/></svg></div><h4>Fashion Forward</h4><p>A bold, oversized statement piece.</p></div>
      <div class="feat"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 3c5 5 9 8 9 12H3c0-4 4-7 9-12zM12 15v6"/></svg></div><h4>Real Umbrella</h4><p>Full-size, fully functional canopy.</p></div>
      <div class="feat"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M6 7h12l1 13H5zM9 7V5a3 3 0 016 0v2"/></svg></div><h4>Spacious Interior</h4><p>Fits all your everyday essentials.</p></div>
      <div class="feat"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke-width="2"><path d="M12 2c4 4 7 7 7 11a7 7 0 01-14 0c0-4 3-7 7-11z"/></svg></div><h4>Waterproof</h4><p>Protects you and everything inside.</p></div>
    </div>
    <div class="steps">
      <div class="step"><div class="no">1</div><h4>Handbag Mode</h4><p>A bold, oversized statement bag.</p></div>
      <div class="step"><div class="no">2</div><h4>Unlock &amp; Extend</h4><p>Release the hidden handle and pull upward.</p></div>
      <div class="step"><div class="no">3</div><h4>Deploy</h4><p>The umbrella canopy opens automatically.</p></div>
      <div class="step"><div class="no">4</div><h4>Umbrella Mode</h4><p>Full-size, functional umbrella with a stylish canopy.</p></div>
    </div>
    <div class="sec-head" style="margin:60px auto 0"><h2 style="font-size:1.6rem">Signature Colorways</h2></div>
    <div class="ways">
      <div class="way"><div class="sw w-multi"></div><p>Signature Multi</p></div>
      <div class="way"><div class="sw w-lav"></div><p>Lavender Dream</p></div>
      <div class="way"><div class="sw w-sun"></div><p>Sunny Vibes</p></div>
      <div class="way"><div class="sw w-ocean"></div><p>Ocean Breeze</p></div>
      <div class="way"><div class="sw w-onyx"></div><p>Onyx Drip</p></div>
    </div>
    <div class="center mt"><span class="pill pill-future" style="font-size:.85rem">Future Concept — not yet available · Join the waitlist to be notified</span></div>
  </div>
</section>

<!-- subscription teaser -->
<section class="bg-mist">
  <div class="wrap">
    <div class="sub-hero">
      <div class="box-graphic" data-reveal>
        <div class="ribbon">NEW</div>
        <div style="text-align:center;color:#fff">
          <div class="emoji">📦</div>
          <div style="font-family:var(--disp);font-weight:700;font-size:1.4rem;margin-top:10px">The Rain Drip Box</div>
          <div style="font-size:.9rem;color:#D4E2FF;margin-top:4px">Delivered every season</div>
        </div>
      </div>
      <div data-reveal>
        <div class="kicker" style="color:var(--pink);font-family:var(--disp);font-weight:600;letter-spacing:.18em;text-transform:uppercase;font-size:.8rem;margin-bottom:.8em">Subscription · Recurring</div>
        <h2 style="font-size:clamp(1.9rem,4vw,2.7rem);color:var(--blue-ink)">Never caught off guard again.</h2>
        <p style="color:var(--gray);margin:.6em 0 1.2em">Subscribe to <b>The Rain Drip Box</b> and get a fresh, seasonally-curated set of weather essentials delivered to your door four times a year — cooling gear for summer, rain-ready picks for storm season, and family favorites for back-to-school. One subscription, always prepared.</p>
        <ul style="list-style:none;display:flex;flex-direction:column;gap:10px;margin-bottom:1.6em">
          <li style="color:var(--gray)">✅ Seasonal essentials, hand-picked & delivered</li>
          <li style="color:var(--gray)">✅ Members-only pricing + early access to new drops</li>
          <li style="color:var(--gray)">✅ Pause, skip, or cancel anytime</li>
        </ul>
        <a href="subscription.html" class="btn btn-pink btn-lg">See Subscription Plans</a>
      </div>
    </div>
  </div>
</section>

<!-- vision -->
<section class="bg-ink" style="background-image:linear-gradient(rgba(7,18,51,.82),rgba(7,18,51,.88)),url(assets/img/miami.jpg);background-size:cover;background-position:center">
  <div class="wrap center" style="max-width:780px">
    <div class="kicker" style="color:var(--gold)">Our Vision</div>
    <h2 style="color:#fff;font-size:clamp(2rem,4.4vw,3rem);line-height:1.08">Built in the 305.<br>Built to go everywhere.</h2>
    <p style="color:#D4E2FF;font-size:1.08rem;max-width:620px;margin:1em auto 0">Rain Drip started as one South Florida family's answer to unpredictable weather. The dream is bigger — to become the name families everywhere reach for when the forecast turns, from Miami corners to shelves around the world. One umbrella, one fan, one ready family at a time.</p>
    <div class="foot-tag" style="justify-content:center;margin-top:1.4em"><span class="d">Stay Dry.</span> <span class="c">Stay Cool.</span> <span class="r">Stay Ready.</span></div>
  </div>
</section>

<!-- seasonal promo -->
<section>
  <div class="wrap">
    <div class="promo" data-reveal>
      <div><h3>Back-to-School Ready 🎒</h3><p>Raincoat + rain-boot preorder sets and weather kits for elementary and middle school.</p></div>
      <a href="back-to-school.html" class="btn btn-light btn-lg">Shop Back-to-School</a>
    </div>
  </div>
</section>

<!-- CTA band -->
<section>
  <div class="wrap">
    <div class="cta-band" data-reveal>
      <h2>Be first when we drop.</h2>
      <p>Rain Drip officially launches <b>May 1, 2027</b>. Join the launch list for early access, launch-day perks, and a front-row seat to the Umbrella Queen reveal.</p>
      {waitlist_inline("cta-waitlist")}
    </div>
  </div>
</section>
'''

# ---- SHOP -------------------------------------------------------------------
def prod(ph, name, price, status="Coming Soon", mcls="m-cool", img=None):
    media = (f'<div class="ph photo" style="background-image:url(assets/img/products/{img})" aria-label="{name}"></div>'
             if img else
             f'<div class="ph {mcls}" style="color:#fff">{ph}</div>')
    return (f'<div class="prod">{media}'
            f'<div class="pb"><h4>{name}</h4><div class="st">{status}</div>'
            f'<div class="pz">{price} <small>at launch</small></div>'
            f'<span class="notify">🔔 Notify me</span></div></div>')

SHOP = f'''
<div class="page-head">
  <div class="wrap"><div class="breadcrumb">Home · Shop Collections</div>
  <h1>Shop Our Collections</h1>
  <p>Everything you need to stay dry, cool, and ready — styled for South Florida. Products arrive at launch on May 1, 2027. Join a waitlist to be first.</p></div>
</div>

<section style="padding-bottom:0">
  <div class="wrap center">
    <img src="assets/img/products/launch-collection.jpg" alt="Rain Drip Official Launch Collection — umbrellas, kids umbrellas & boots, mini fans, fan water bottle, sunglasses, cooling towels and kits" style="max-width:460px;width:100%;border-radius:16px;box-shadow:var(--shadow-sm)">
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head" style="text-align:left;margin-bottom:28px"><div class="kicker">01 · Stay Cool</div><h2>Beat the heat in style</h2><p style="margin:0">Rechargeable cooling gear and sun-ready accessories for hot Florida days.</p></div>
    <div class="grid-4">
      {prod("🪭","Mini Handheld Fans","$19.99",mcls="m-cool",img="mini-fan.jpg")}
      {prod("💨","Portable Misting Fans","$24.99",mcls="m-cool",img="misting-fan.jpg")}
      {prod("🧊","Cooling Towels","$12.99",mcls="m-cool",img="cooling-towel.jpg")}
      {prod("🥤","Fan Water Bottle","$22.99",mcls="m-cool",img="fan-bottle.jpg")}
      {prod("🕶️","Fashion Sunglasses","$18.99",mcls="m-cool",img="sunglasses.jpg")}
    </div>
  </div>
</section>

<section class="bg-mist">
  <div class="wrap">
    <div class="sec-head" style="text-align:left;margin-bottom:28px"><div class="kicker">02 · Stay Dry</div><h2>Rain, handled</h2><p style="margin:0">Designer-grade umbrellas and rain gear for adults and kids.</p></div>
    <div class="grid-4">
      {prod("☂️","Compact Umbrellas","$16.99",mcls="m-dry",img="umbrella-compact.jpg")}
      {prod("🌂","Large Adult Umbrellas","$29.99",mcls="m-dry",img="umbrella-large.jpg")}
      {prod("","Piggy Bubble Kids Umbrella","$14.99",mcls="m-dry",img="umbrella-peppa.jpg")}
      {prod("","Super Hero Kids Umbrella","$14.99",mcls="m-dry",img="umbrella-spidey.jpg")}
      {prod("","Sweet Treats Kids Umbrella","$14.99",mcls="m-dry",img="umbrella-candy.jpg")}
      {prod("","Rescue Squad Kids Umbrella","$14.99",mcls="m-dry",img="umbrella-firetruck.jpg")}
      {prod("🧥","Children's Raincoats","$24.99",mcls="m-dry",img="raincoat.jpg")}
      {prod("","Matching Rain Boots","$27.99",mcls="m-dry",img="boots.jpg")}
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head" style="text-align:left;margin-bottom:28px"><div class="kicker">03 · Stay Ready</div><h2>Always prepared</h2><p style="margin:0">Curated kits and preorder sets that keep the whole family weather-ready.</p></div>
    <div class="grid-3">
      {prod("🎒","Elementary Raincoat + Boot Sets","$44.99","Preorder Interest Open",mcls="m-ready")}
      {prod("📚","Middle-School Essentials Kits","$39.99","Preorder Interest Open",mcls="m-ready")}
      {prod("🧳","Signature Essentials Kit","$54.99","Coming Soon",mcls="m-ready",img="kit.jpg")}
    </div>
    <div class="center mt"><a href="back-to-school.html" class="btn btn-primary btn-lg">Back-to-School Ready →</a></div>
  </div>
</section>

<!-- Future Collections -->
<section class="bg-ink">
  <div class="wrap">
    <div class="sec-head"><div class="kicker" style="color:var(--gold)">04 · Future Collections</div><h2>What's next for Rain Drip</h2><p>Innovations on our roadmap. Clearly labeled as future concepts — not currently available for purchase.</p></div>
    <div class="grid-2">
      <div class="col-card" data-reveal>
        <div class="col-media m-future"><span class="tag">Future Concept</span><h3>👑 Umbrella Queen Collection</h3></div>
        <div class="col-body"><p style="color:var(--gray)">A statement handbag that transforms into a real, full-size umbrella in seconds — fashion-forward, spacious, and fully waterproof. Five signature colorways: Signature Multi, Lavender Dream, Sunny Vibes, Ocean Breeze & Onyx Drip.</p><div class="col-foot"><span class="pill pill-future">Not yet available · Notify me</span></div></div>
      </div>
      <div class="col-card" data-reveal>
        <div class="col-media m-future" style="background:linear-gradient(150deg,#0A2A8A,#19D3CC)"><span class="tag">Future Concept</span><h3>🌦️ Rain Drip Weather Stations</h3></div>
        <div class="col-body"><p style="color:var(--gray)">Smart weather-essentials vending machines — grab an umbrella, fan, or poncho the moment the forecast turns, right where you are. Coming to high-traffic South Florida spots.</p><div class="col-foot"><span class="pill pill-future">Not yet available · Notify me</span></div></div>
      </div>
    </div>
    <div class="disclaimer mt" style="max-width:760px;margin-inline:auto;background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.18);color:#C9D9FF">
      <span>ℹ️</span><span>Future Collections are concepts in development, shared to preview where Rain Drip is headed. They are not available for sale and specifications may change.</span>
    </div>
  </div>
</section>

<section>
  <div class="wrap"><div class="cta-band" data-reveal>
    <h2>See something you want?</h2>
    <p>Join the waitlist and we'll let you know the moment your collection goes live on May 1, 2027.</p>
    {waitlist_inline("shop-waitlist")}
  </div></div>
</section>
'''

# ---- ABOUT ------------------------------------------------------------------
ABOUT = f'''
<div class="page-head"><div class="wrap"><div class="breadcrumb">Home · About</div>
<h1>About Rain Drip</h1><p>A South Florida small business solving everyday weather challenges — with style.</p></div></div>

<section>
  <div class="wrap split">
    <div class="txt">
      <h2>Born in the 305, built for the forecast.</h2>
      <p>Rain Drip LLC started with a simple South Florida truth: the weather changes fast. Blue skies at noon, a downpour by three, and heat that never quits. We were tired of choosing between being prepared and looking good — so we built a brand that refuses to compromise.</p>
      <p>Rain Drip combines functional weather products with modern fashion and everyday preparedness. Mini fans and misting bottles for the heat. Designer umbrellas and raincoats for the storms. Family kits for whatever the school year throws at you. And bold innovations like the Umbrella Queen — a handbag that becomes an umbrella in seconds.</p>
      <p>Our mission is to make weather preparedness <b>accessible, convenient, affordable, and stylish</b> for families, students, travelers, outdoor enthusiasts, and everyday consumers.</p>
    </div>
    <div class="media-box" style="background-image:linear-gradient(150deg,rgba(7,18,51,.35),rgba(10,92,255,.25)),url(assets/img/miami.jpg);background-size:cover;background-position:center">
      <div style="text-align:center;color:#fff;padding:30px;text-shadow:0 2px 12px rgba(0,0,0,.4)">
        <div style="font-family:var(--disp);font-weight:700;font-size:1.8rem;margin-bottom:.3em">Fashion meets<br>weather essentials.</div>
        <div class="foot-tag"><span class="d">Stay Dry.</span> <span class="c">Stay Cool.</span> <span class="r">Stay Ready.</span></div>
      </div>
    </div>
  </div>
</section>

<section class="bg-mist">
  <div class="wrap">
    <div class="sec-head"><div class="kicker">What we stand for</div><h2>Our values</h2></div>
    <div class="props">
      <div class="prop"><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 2l2.4 7.4H22l-6 4.5 2.3 7.1L12 16.6 5.7 21l2.3-7.1-6-4.5h7.6z"/></svg></div><h4>Innovation</h4><p>Products that rethink how you handle the weather.</p></div>
      <div class="prop"><div class="ic"><svg viewBox="0 0 24 24"><path d="M3 12h18M12 3v18"/></svg></div><h4>Affordability</h4><p>Everyday pricing that families can plan around.</p></div>
      <div class="prop"><div class="ic"><svg viewBox="0 0 24 24"><path d="M12 21s-7-4.5-7-10a4 4 0 017-2 4 4 0 017 2c0 5.5-7 10-7 10z"/></svg></div><h4>Style</h4><p>Pieces you're proud to carry, rain or shine.</p></div>
      <div class="prop"><div class="ic"><svg viewBox="0 0 24 24"><path d="M17 21v-2a4 4 0 00-4-4H7a4 4 0 00-4 4v2M9 7a3 3 0 106 0 3 3 0 00-6 0"/></svg></div><h4>Community</h4><p>Rooted in South Florida, connected to the families we serve.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="wrap split">
    <div class="media-box" style="background-image:linear-gradient(150deg,rgba(7,18,51,.3),rgba(10,92,255,.2)),url(assets/img/stay-dry.jpg);background-size:cover;background-position:center;min-height:360px"></div>
    <div class="txt">
      <div class="kicker">A note from our founder</div>
      <h2>From our family to yours.</h2>
      <p>Rain Drip was started by a Miami mom who believes a small business can be built with heart — and grow into something that reaches families far beyond the 305. Every umbrella, every fan, every kit is chosen the way we'd choose it for our own: dependable, affordable, and done with pride.</p>
      <p>We're just getting started, and we'd love for you to grow with us. Thank you for being part of the Rain Drip family.</p>
      <p style="font-family:var(--disp);font-weight:600;color:var(--blue-ink);font-size:1.15rem;margin-top:.4em">— The Rain Drip Family</p>
    </div>
  </div>
</section>

<section>
  <div class="wrap"><div class="cta-band" data-reveal>
    <h2>Grow with us from day one.</h2>
    <p>We launch May 1, 2027. Join the list and be part of the Rain Drip story from the very first drop.</p>
    {waitlist_inline("about-waitlist")}
  </div></div>
</section>
'''

# ---- BACK TO SCHOOL ---------------------------------------------------------
BTS = f'''
<div class="page-head" style="background-image:linear-gradient(150deg,rgba(0,51,204,.82),rgba(236,10,141,.8)),url(assets/img/kids.jpg);background-size:cover;background-position:center"><div class="wrap"><div class="breadcrumb" style="color:#fff;opacity:.85">Home · Back-to-School Ready</div>
<h1>Back-to-School Ready 🎒</h1><p>Weather-proof the school year. Raincoat + rain-boot sets and preparedness kits for elementary and middle schoolers.</p></div></div>

<section>
  <div class="wrap">
    <div class="sec-head"><div class="kicker">Preorder interest open</div><h2>Kits that keep kids covered</h2><p>Reserve your interest now — we'll notify families first when preorder sets go live for the 2027 school year.</p></div>
    <div class="grid-3">
      <div class="col-card ready"><div class="col-media m-ready"><span class="tag">Elementary</span><h3>Raincoat + Boot Set</h3></div><div class="col-body"><ul><li>Kid-sized raincoat</li><li>Matching rain boots</li><li>Fun, bold Rain Drip prints</li></ul><div class="col-foot"><span class="pill pill-soon">Preorder Interest Open</span></div></div></div>
      <div class="col-card ready"><div class="col-media m-ready" style="background:linear-gradient(150deg,#0A5CFF,#EC0A8D)"><span class="tag">Middle School</span><h3>Weather Essentials Kit</h3></div><div class="col-body"><ul><li>Compact umbrella</li><li>Mini fan + cooling towel</li><li>Packable poncho</li></ul><div class="col-foot"><span class="pill pill-soon">Preorder Interest Open</span></div></div></div>
      <div class="col-card ready"><div class="col-media m-ready" style="background:linear-gradient(150deg,#071233,#0A5CFF)"><span class="tag">All ages</span><h3>Seasonal Prep Kit</h3></div><div class="col-body"><ul><li>Rotating seasonal bundle</li><li>Family-sized options</li><li>Best value for the year</li></ul><div class="col-foot"><span class="pill pill-wait">Coming Soon</span></div></div></div>
    </div>
  </div>
</section>

<section class="bg-mist">
  <div class="wrap" style="max-width:720px">
    <div class="sec-head"><div class="kicker">Reserve your set</div><h2>Preorder interest form</h2><p>No payment now — just tell us what you need and we'll reach out first when sets drop.</p></div>
    <div class="form-card">
      <form data-capture="bts-preorder">
        <div class="field"><label>Parent / Guardian name</label><input name="name" required></div>
        <div class="field"><label>Email</label><input type="email" name="email" required></div>
        <div class="field"><label>Grade level</label><select name="grade"><option>Elementary</option><option>Middle school</option><option>Both</option></select></div>
        <div class="field"><label>What are you most interested in?</label><textarea name="interest" placeholder="e.g. raincoat + boot set for a 2nd grader, middle-school kit…"></textarea></div>
        <button type="submit" class="btn btn-primary btn-lg" style="width:100%;justify-content:center">Reserve My Interest</button>
        <div class="form-ok">🎉 You're on the list! We'll reach out first when Back-to-School sets go live.</div>
      </form>
    </div>
  </div>
</section>
'''

# ---- COMING SOON ------------------------------------------------------------
COMING = f'''
<section class="hero" style="min-height:auto">
  <div class="wrap" style="position:relative;z-index:2;text-align:center;padding:80px 0 90px;max-width:820px;margin:0 auto">
    <span class="hero-eyebrow">🚀 Launching May 1, 2027</span>
    <h1 style="font-size:clamp(2.6rem,8vw,5rem);margin:.3em 0">Something's<br>dripping soon.</h1>
    {TAGLINE_TRI}
    <p class="lede" style="margin:1em auto 1.6em;max-width:48ch">Rain Drip is almost here. Join the launch list for early access, launch-day perks, and the first look at the Umbrella Queen Collection.</p>
    <div class="hero-card" style="max-width:520px;margin:0 auto 26px">
      <div style="font-family:var(--disp);font-weight:600;letter-spacing:.12em;text-transform:uppercase;font-size:.78rem;color:#B9CCFF;margin-bottom:10px">Official launch in</div>
      {countdown_block()}
    </div>
    {waitlist_inline("comingsoon-waitlist")}
    <p class="wl-note">Be first in line. No spam — only drop alerts & early-list perks.</p>
  </div>
</section>

<section>
  <div class="wrap">
    <div class="sec-head"><div class="kicker">On the way</div><h2>What you'll be able to shop</h2></div>
    <div class="grid-4">
      <div class="prod"><div class="ph m-cool" style="color:#fff">🪭</div><div class="pb"><h4>Stay Cool</h4><div class="st">Fans · misters · cooling gear</div></div></div>
      <div class="prod"><div class="ph m-dry" style="color:#fff">☂️</div><div class="pb"><h4>Stay Dry</h4><div class="st">Umbrellas · raincoats · boots</div></div></div>
      <div class="prod"><div class="ph m-ready" style="color:#fff">🎒</div><div class="pb"><h4>Stay Ready</h4><div class="st">Family & school kits</div></div></div>
      <div class="prod"><div class="ph m-future" style="color:#fff">👑</div><div class="pb"><h4>Umbrella Queen</h4><div class="st">Future flagship concept</div></div></div>
    </div>
  </div>
</section>
'''

# ---- CONTACT ----------------------------------------------------------------
CONTACT = f'''
<div class="page-head"><div class="wrap"><div class="breadcrumb">Home · Contact</div>
<h1>Contact Us</h1><p>Questions, wholesale, press, or preorder inquiries — we'd love to hear from you.</p></div></div>

<section>
  <div class="wrap split" style="align-items:flex-start">
    <div class="txt">
      <h2>Let's talk weather.</h2>
      <p>Whether you're a customer-to-be, a school or family group, a retail partner, or press — drop us a line and the Rain Drip team will get back to you.</p>
      <div style="display:flex;flex-direction:column;gap:16px;margin-top:24px">
        <div><div style="font-family:var(--disp);font-weight:600;color:var(--blue-ink)">📧 Email</div><a href="mailto:hello@raindripllc.com" style="color:var(--blue)">hello@raindripllc.com</a></div>
        <div><div style="font-family:var(--disp);font-weight:600;color:var(--blue-ink)">📍 Based in</div><span style="color:var(--gray)">South Florida, USA</span></div>
        <div><div style="font-family:var(--disp);font-weight:600;color:var(--blue-ink)">🛍️ Payments</div><span style="color:var(--gray)">Secure checkout via Square at launch</span></div>
        <div>{SOCIAL.replace('socials','socials').replace('background:rgba(255,255,255,.08)','background:#EAF1FF')}</div>
      </div>
    </div>
    <div class="form-card">
      <form data-capture="contact">
        <div class="field"><label>Name</label><input name="name" required></div>
        <div class="field"><label>Email</label><input type="email" name="email" required></div>
        <div class="field"><label>I'm reaching out about…</label><select name="topic"><option>General question</option><option>Preorder / product interest</option><option>Wholesale / retail partnership</option><option>Press / media</option><option>Other</option></select></div>
        <div class="field"><label>Message</label><textarea name="message" required></textarea></div>
        <button type="submit" class="btn btn-primary btn-lg" style="width:100%;justify-content:center">Send Message</button>
        <div class="form-ok">✅ Thanks! Your message is in — we'll be in touch soon.</div>
      </form>
    </div>
  </div>
</section>
'''

# ---- FAQ --------------------------------------------------------------------
def qa(q,a): return f'<details class="qa"><summary>{q}</summary><div class="a">{a}</div></details>'
FAQ = f'''
<div class="page-head"><div class="wrap"><div class="breadcrumb">Home · FAQ</div>
<h1>Frequently Asked Questions</h1><p>Everything you need to know before Rain Drip launches.</p></div></div>
<section>
  <div class="wrap"><div class="faq">
    {qa("When does Rain Drip launch?","Rain Drip officially launches on <b>May 1, 2027</b>. Join our launch list to get early access and launch-day perks.")}
    {qa("Can I buy products now?","Not yet — products become available at launch. Right now you can join the waitlist or submit preorder interest so you're first in line when collections go live.")}
    {qa("What does Rain Drip sell?","Stylish weather essentials across three collections: <b>Stay Cool</b> (fans, misters, cooling gear, sunglasses), <b>Stay Dry</b> (umbrellas, raincoats, rain boots), and <b>Stay Ready</b> (family & back-to-school preparedness kits).")}
    {qa("What is the Umbrella Queen Collection?","A future-concept flagship: a fashion handbag that transforms into a real, full-size umbrella in seconds — spacious, waterproof, and available in five signature colorways. It's a concept in development and not yet for sale.")}
    {qa("Are the Weather Stations and Umbrella Queen available?","These are <b>future concepts</b> we're previewing, not current products. We'll notify the waitlist the moment anything becomes available.")}
    {qa("How will I pay when products launch?","We're preparing secure online checkout with Square merchant services, customer accounts, and order tracking for launch.")}
    {qa("Do you offer kids' and family sizes?","Yes — children's umbrellas, raincoats, matching rain boots, and school-specific kits for elementary and middle schoolers are a core part of our line.")}
    {qa("Where is Rain Drip based?","We're a proudly South Florida small business, built around the region's tropical, fast-changing weather.")}
    {qa("How do I stay updated?","Join the launch list on any page, or follow us on social media for countdown updates, sneak peeks, and launch news.")}
  </div></div>
</section>
'''

# ---- SHIPPING & RETURNS -----------------------------------------------------
SHIP = '''
<div class="page-head"><div class="wrap"><div class="breadcrumb">Home · Shipping & Returns</div>
<h1>Shipping &amp; Returns</h1><p>Our policies ahead of the May 1, 2027 launch. Details will be finalized before orders open.</p></div></div>
<section><div class="wrap"><div class="prose">
<div class="disclaimer" style="margin-bottom:28px"><span>ℹ️</span><span>Rain Drip is pre-launch. The policies below outline our planned approach and will be confirmed when online ordering opens on May 1, 2027.</span></div>
<h2>Order Processing</h2><p>Once we launch, orders are expected to process within 1–3 business days. You'll receive an email confirmation and tracking as soon as your order ships.</p>
<h2>Shipping</h2><p>We plan to ship across the United States with standard and expedited options at checkout. Shipping costs and estimated delivery windows will be shown before you pay. Local South Florida pickup/delivery options may be offered at launch.</p>
<h2>Preorders &amp; Waitlist</h2><p>Joining a waitlist or submitting preorder interest does not create a charge or a confirmed order. It simply reserves your spot so we can notify you first. Any future preorder that requires payment will clearly state terms before you commit.</p>
<h2>Returns &amp; Exchanges</h2><p>We stand behind our products. Our planned policy allows returns or exchanges of unused items in original condition within 30 days of delivery. Certain items (e.g. final-sale or personalized goods) may be excluded. Full return instructions will be published at launch.</p>
<h2>Damaged or Incorrect Items</h2><p>If anything arrives damaged or incorrect, contact us within 7 days of delivery and we'll make it right.</p>
<h2>Questions</h2><p>Reach us anytime at <a href="mailto:hello@raindripllc.com" style="color:var(--blue)">hello@raindripllc.com</a> or through our <a href="contact.html" style="color:var(--blue)">contact page</a>.</p>
</div></div></section>
'''

# ---- PRIVACY ----------------------------------------------------------------
PRIVACY = '''
<div class="page-head"><div class="wrap"><div class="breadcrumb">Home · Privacy Policy</div>
<h1>Privacy Policy</h1><p>How Rain Drip LLC collects, uses, and protects your information.</p></div></div>
<section><div class="wrap"><div class="prose">
<p><em>Last updated: pre-launch. This policy will be finalized before online ordering opens on May 1, 2027.</em></p>
<h2>Who We Are</h2><p>Rain Drip LLC ("Rain Drip," "we," "us") is a South Florida weather-essentials retail brand. This policy explains how we handle information collected through our website.</p>
<h2>Information We Collect</h2><ul>
<li><b>Information you give us:</b> name, email, and any details you submit through launch-list signups, preorder interest, contact, or newsletter forms.</li>
<li><b>Automatic information:</b> basic device and usage data (such as pages viewed) that helps us improve the site.</li>
</ul>
<h2>How We Use It</h2><ul>
<li>To send launch updates, drop alerts, and marketing you've opted into.</li>
<li>To respond to inquiries and preorder interest.</li>
<li>To prepare and, after launch, fulfill orders and provide customer support.</li>
<li>To improve our products, website, and services.</li>
</ul>
<h2>Email &amp; Marketing</h2><p>You can unsubscribe from marketing emails at any time using the link in any message. We will never sell your personal information.</p>
<h2>Payments</h2><p>When online ordering opens, payments will be processed securely by Square. We do not store full payment card details on our servers.</p>
<h2>Cookies</h2><p>We may use cookies and similar technologies to keep the site working smoothly and understand how it's used. You can control cookies through your browser settings.</p>
<h2>Data Sharing</h2><p>We share information only with trusted service providers (e.g. email, analytics, and payment processors) who help us operate, and only as needed. We may disclose information if required by law.</p>
<h2>Your Choices</h2><p>You may request access to, correction of, or deletion of your personal information by emailing us.</p>
<h2>Children's Privacy</h2><p>Our site is intended for adults (such as parents shopping for family products). We do not knowingly collect personal information from children under 13.</p>
<h2>Contact</h2><p>Questions about this policy? Email <a href="mailto:hello@raindripllc.com" style="color:var(--blue)">hello@raindripllc.com</a>.</p>
</div></div></section>
'''

# ---- SUBSCRIPTION -----------------------------------------------------------
def chk(t): return f'<li><svg viewBox="0 0 24 24" fill="none" stroke-width="2.5"><path d="M20 6L9 17l-5-5"/></svg><span>{t}</span></li>'
SUB = f'''
<div class="page-head" style="background-image:linear-gradient(150deg,rgba(7,18,51,.82),rgba(236,10,141,.72)),url(assets/img/stay-dry.jpg);background-size:cover;background-position:center">
  <div class="wrap"><div class="breadcrumb" style="color:#fff;opacity:.85">Home · Subscription</div>
  <h1>The Rain Drip Box 📦</h1>
  <p>A seasonally-curated box of weather essentials, delivered to your door four times a year. One subscription — always dry, always cool, always ready.</p></div>
</div>

<section>
  <div class="wrap">
    <div class="sec-head"><div class="kicker">How it works</div><h2>Prepared, on autopilot</h2><p>Pick your plan. Each season we ship a fresh set of hand-picked essentials matched to South Florida's weather. Pause, skip, or cancel anytime.</p></div>
    <div class="steps" style="margin-top:0">
      <div class="step"><div class="no">1</div><h4>Choose a plan</h4><p>Solo, Family, or the VIP Umbrella Queen Club.</p></div>
      <div class="step"><div class="no">2</div><h4>We curate</h4><p>Each season, our team hand-picks your essentials.</p></div>
      <div class="step"><div class="no">3</div><h4>It ships</h4><p>Delivered to your door 4× a year — summer, storm season, back-to-school & holiday.</p></div>
      <div class="step"><div class="no">4</div><h4>Stay ready</h4><p>Never scramble for an umbrella or fan again.</p></div>
    </div>
  </div>
</section>

<section class="bg-mist">
  <div class="wrap">
    <div class="sec-head"><div class="kicker">Choose your box</div><h2>Subscription plans</h2><p>Billed each season (4× per year). Members get exclusive pricing and early access to every new drop.</p></div>
    <div class="plans">
      <div class="plan" data-reveal>
        <h3>Solo Drip</h3>
        <div class="price">$24<span>/season</span></div>
        <div class="per">Billed quarterly · ~$8/mo</div>
        <ul>
          {chk("3–4 curated essentials each season")}
          {chk("Perfect for one person on the go")}
          {chk("Members-only pricing")}
          {chk("Pause, skip or cancel anytime")}
        </ul>
        <a href="#reserve" class="btn btn-ghost btn-lg" style="justify-content:center">Reserve My Box</a>
      </div>
      <div class="plan feat" data-reveal>
        <div class="badge">Most Popular</div>
        <h3>Family Drip</h3>
        <div class="price">$49<span>/season</span></div>
        <div class="per">Billed quarterly · ~$16/mo</div>
        <ul>
          {chk("6–8 essentials for the whole family")}
          {chk("Adult + kids rain & cooling gear")}
          {chk("Back-to-school kit each fall")}
          {chk("Members-only pricing + early access")}
          {chk("Pause, skip or cancel anytime")}
        </ul>
        <a href="#reserve" class="btn btn-pink btn-lg" style="justify-content:center">Reserve My Box</a>
      </div>
      <div class="plan" data-reveal>
        <h3>👑 Umbrella Queen Club</h3>
        <div class="price">$79<span>/season</span></div>
        <div class="per">Billed quarterly · ~$26/mo</div>
        <ul>
          {chk("Premium, fashion-forward curation")}
          {chk("First access to Umbrella Queen drops")}
          {chk("Exclusive member-only colorways")}
          {chk("Free shipping + surprise perks")}
          {chk("Pause, skip or cancel anytime")}
        </ul>
        <a href="#reserve" class="btn btn-ghost btn-lg" style="justify-content:center">Reserve My Spot</a>
      </div>
    </div>
    <div class="disclaimer mt" style="max-width:760px;margin-inline:auto"><span>ℹ️</span><span>Subscriptions open at launch on <b>May 1, 2027</b>. Reserve your box now to lock in founding-member pricing — no charge until boxes ship. Secure recurring billing will be handled by Square.</span></div>
  </div>
</section>

<section id="reserve">
  <div class="wrap" style="max-width:640px">
    <div class="sec-head"><div class="kicker">Founding members</div><h2>Reserve your Rain Drip Box</h2><p>Be first in line and lock in founding-member pricing. No payment now.</p></div>
    <div class="form-card">
      <form data-capture="subscription-reserve">
        <div class="field"><label>Name</label><input name="name" required></div>
        <div class="field"><label>Email</label><input type="email" name="email" required></div>
        <div class="field"><label>Which box?</label><select name="plan"><option>Solo Drip — $24/season</option><option>Family Drip — $49/season</option><option>Umbrella Queen Club — $79/season</option><option>Not sure yet</option></select></div>
        <button type="submit" class="btn btn-pink btn-lg" style="width:100%;justify-content:center">Reserve My Box</button>
        <div class="form-ok">🎉 You're reserved! We'll email you the moment The Rain Drip Box goes live — with your founding-member pricing locked in.</div>
      </form>
    </div>
  </div>
</section>
'''

# ================================================================ BUILD
page("index.html", "Stay Dry. Stay Cool. Stay Ready.", "index.html", HOME,
     "Rain Drip LLC — stylish South Florida weather essentials. Fans, umbrellas, raincoats & the Umbrella Queen handbag. Launching May 1, 2027. Join the launch list.")
page("shop.html", "Shop Collections", "shop.html", SHOP,
     "Shop Rain Drip collections: Stay Cool, Stay Dry, Stay Ready, plus future concepts like the Umbrella Queen and Rain Drip Weather Stations. Launching May 1, 2027.")
page("about.html", "About Rain Drip", "about.html", ABOUT,
     "Rain Drip LLC is a South Florida small business making weather preparedness accessible, affordable, and stylish for families, students, and travelers.")
page("back-to-school.html", "Back-to-School Ready", "back-to-school.html", BTS,
     "Back-to-School Ready: raincoat + rain-boot preorder sets and weather-essentials kits for elementary and middle school. Reserve your interest with Rain Drip.")
page("subscription.html", "Subscription — The Rain Drip Box", "subscription.html", SUB,
     "Subscribe to The Rain Drip Box — seasonally-curated weather essentials delivered 4× a year. Solo, Family & Umbrella Queen Club plans. Reserve founding-member pricing.")
page("coming-soon.html", "Coming Soon", "index.html", COMING,
     "Rain Drip launches May 1, 2027. Join the launch list for early access, launch-day perks, and the first look at the Umbrella Queen Collection.")
page("contact.html", "Contact Us", "contact.html", CONTACT,
     "Contact Rain Drip LLC for questions, wholesale, press, or preorder inquiries. Based in South Florida. Launching May 1, 2027.")
page("faq.html", "FAQ", "faq.html", FAQ,
     "Rain Drip FAQ — launch date, collections, the Umbrella Queen, payments, kids' sizes, and how to stay updated before the May 1, 2027 launch.")
page("shipping-returns.html", "Shipping & Returns", "faq.html", SHIP,
     "Rain Drip LLC planned shipping and returns policy ahead of the May 1, 2027 launch.")
page("privacy.html", "Privacy Policy", "faq.html", PRIVACY,
     "Rain Drip LLC privacy policy — how we collect, use, and protect your information.")
print("\\nDone. 9 pages built.")
