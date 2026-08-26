# -*- coding: utf-8 -*-
"""Layout (head / header / footer) + πρόσθετο CSS."""
import json
from gen_common import *


def head(*, depth, title, description, canonical, ld_graph, og_type="website", noindex=False):
    r = rel(depth)
    graph = json.dumps({"@context": "https://schema.org", "@graph": ld_graph}, ensure_ascii=False)
    robots = "noindex, nofollow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    return f"""<!DOCTYPE html>
<html lang="el">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canonical}">
<meta name="author" content="{DOCTOR}, {SPECIALTY}">
<meta name="theme-color" content="#0f3a5e">
<meta name="geo.region" content="GR-71">
<meta name="geo.placename" content="{CITY}, {REGION}">
<meta name="geo.position" content="{LAT};{LON}">
<meta name="ICBM" content="{LAT}, {LON}">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="el_GR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/assets/img/og-alexoudis.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{SITE_URL}/assets/img/og-alexoudis.jpg">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/img/og-alexoudis.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&amp;family=Inter:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/{ASSETS['css']}">
<script type="application/ld+json">{graph}</script>
</head>
<body>"""


def header(depth, active):
    r = rel(depth)
    links = "".join(
        '<a class="cb-nav__link%s" href="%s%s"%s>%s</a>' % (
            " is-active" if href == active else "", r, href,
            ' aria-current="page"' if href == active else "", label)
        for label, href in NAV
    )
    menu_links = "".join('<a href="%s%s">%s</a>' % (r, href, label) for label, href in NAV)
    svc_links = "".join('<a href="%s%s">%s</a>' % (r, s["slug"], s["nav"]) for s in SERVICES)
    return f"""<a class="cb-skip" href="#main">Μετάβαση στο περιεχόμενο</a>
<div class="cb-topbar">
<div class="cb-topbar__in">
<a class="cb-topbar__item" href="{MAPS}" target="_blank" rel="noopener noreferrer">{icon('pin','w-4 h-4')}<span>{STREET}, {CITY}</span></a>
<span class="cb-topbar__item cb-topbar__item--hours">{icon('clock','w-4 h-4')}<span class="cb-open-badge" data-open-status></span></span>
<a class="cb-topbar__item cb-topbar__item--tel" href="tel:+30{PHONE}">{icon('phone','w-4 h-4')}<span>{PHONE_P}</span></a>
</div>
</div>
<header class="cb-header">
<div class="container mx-auto px-6 md:px-12 flex justify-between items-center">
<a class="cb-logo" href="{r}index.html">
{icon('heart','w-7 h-7 cb-red','1.7')}
<span class="cb-logo__txt"><strong>Απόστολος Αλεξούδης</strong><em>Καρδιολόγος · {CITY}</em></span>
</a>
<div class="hidden lg:flex items-center gap-8">
<nav class="cb-nav" aria-label="Κύρια πλοήγηση">{links}</nav>
<a class="cb-btn cb-btn--sm" href="{r}epikoinonia.html#rantevou">ΡΑΝΤΕΒΟΥ</a>
</div>
<button class="lg:hidden cb-burger" aria-label="Άνοιγμα μενού" aria-controls="cb-menu" aria-expanded="false">
<svg xmlns="http://www.w3.org/2000/svg" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 6h16"/><path d="M4 12h16"/><path d="M4 18h16"/></svg>
</button>
</div>
</header>
<div id="cb-menu" class="dln-overlay" aria-hidden="true">
<button id="cb-menu-close" class="dln-overlay__close" aria-label="Κλείσιμο μενού">&#215;</button>
<nav class="dln-overlay__nav" aria-label="Πλοήγηση κινητού">
{menu_links}
<span class="dln-overlay__sep">Υπηρεσίες</span>
<span class="dln-overlay__sub">{svc_links}</span>
<a class="dln-overlay__tel" href="tel:+30{PHONE}">{PHONE_P}</a>
</nav>
</div>"""


def marquee(word, dir="1", top="16%", dark=False, repeat=4):
    """Γιγαντιαία υπόλευκα γράμματα στο βάθος, που μετακινούνται με το scroll."""
    spans = "".join("<span>%s</span>" % word for _ in range(repeat))
    tone = " cb-marq--dark" if dark else ""
    return (f'<div class="cb-marq{tone}" style="top:{top}" aria-hidden="true">'
            f'<div class="cb-marq__track" data-anim="marq" data-dir="{dir}">{spans}</div></div>')


def footer_loop():
    """Η ατέρμονη ταινία κειμένου στο βάθος του footer."""
    return ('<div class="cb-footer__loop" aria-hidden="true">'
            '<div data-anim="loop" data-from="0" data-to="-1000">'
            'ΑΠΟΣΤΟΛΟΣ ΑΛΕΞΟΥΔΗΣ ΑΠΟΣΤΟΛΟΣ ΑΛΕΞΟΥΔΗΣ ΑΠΟΣΤΟΛΟΣ ΑΛΕΞΟΥΔΗΣ</div>'
            '<div data-anim="loop" data-from="-1000" data-to="0">'
            'ΚΛΕΙΣΤΕ ΡΑΝΤΕΒΟΥ ΚΛΕΙΣΤΕ ΡΑΝΤΕΒΟΥ ΚΛΕΙΣΤΕ ΡΑΝΤΕΒΟΥ</div></div>')


def cta_band(depth):
    r = rel(depth)
    return f"""<section class="cb-cta-band">
<div class="container mx-auto px-6 md:px-12">
<div class="cb-cta-band__in">
<div>
<h2 class="cb-cta-band__title">Κλείστε το ραντεβού σας</h2>
<p class="cb-cta-band__lede">Τηλεφωνικά ή ηλεκτρονικά — απαντάμε την ίδια εργάσιμη ημέρα.</p>
</div>
<div class="cb-cta-band__actions">
<a class="cb-btn cb-btn--light" href="tel:+30{PHONE}">{icon('phone','w-4 h-4')}<span>{PHONE_P}</span></a>
<a class="cb-btn cb-btn--outline" href="{r}epikoinonia.html#rantevou">ONLINE ΡΑΝΤΕΒΟΥ<span class="cb-btn__arrow">&#8594;</span></a>
</div>
</div>
</div>
</section>"""


def footer(depth):
    r = rel(depth)
    nav_links = "".join('<li><a href="%s%s">%s</a></li>' % (r, href, label) for label, href in NAV)
    svc_links = "".join('<li><a href="%s%s">%s</a></li>' % (r, s["slug"], s["nav"]) for s in SERVICES)
    areas = " · ".join(AREAS[:-1])
    return f"""<footer class="cb-footer">
{footer_loop()}
<div class="container mx-auto px-6 md:px-12 relative z-10">
<div class="cb-footer__grid">

<div class="cb-footer__col cb-footer__col--brand">
<a class="cb-logo cb-logo--footer" href="{r}index.html">
{icon('heart','w-7 h-7 cb-red','1.7')}
<span class="cb-logo__txt"><strong>Απόστολος Αλεξούδης</strong><em>Καρδιολόγος · {CITY} {REGION}</em></span>
</a>
<p class="cb-footer__tag">Εξατομικευμένη ιατρική — κάθε ασθενής είναι ξεχωριστός — βασισμένη σε αποδείξεις.</p>
<a class="cb-fb" href="{FACEBOOK}" target="_blank" rel="noopener noreferrer">
<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24 2.68.24v2.96h-1.51c-1.49 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg>
<span>Facebook</span></a>
</div>

<div class="cb-footer__col">
<h2 class="cb-footer__h">Πλοήγηση</h2>
<ul class="cb-footer__list">{nav_links}</ul>
</div>

<div class="cb-footer__col">
<h2 class="cb-footer__h">Υπηρεσίες</h2>
<ul class="cb-footer__list">{svc_links}</ul>
</div>

<div class="cb-footer__col">
<h2 class="cb-footer__h">Επικοινωνία</h2>
<ul class="cb-footer__list cb-footer__list--contact">
<li><a href="{MAPS}" target="_blank" rel="noopener noreferrer">{STREET}<br>{ZIP_PRETTY} {CITY}, {REGION}</a></li>
<li><a href="tel:+30{PHONE}">{PHONE_P}</a></li>
<li><a href="tel:+30{MOBILE}">{MOBILE_P}</a></li>
<li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
</ul>
<p class="cb-footer__hours">Δευ · Τρι · Πεμ 08:30–13:30 &amp; 17:30–20:00<br>Τετ · Παρ 08:30–13:30</p>
</div>

</div>

<p class="cb-footer__areas"><strong>Εξυπηρετούμε:</strong> {areas} και την ευρύτερη περιοχή του Έβρου.</p>

<div class="cb-footer__bottom">
<p>© 2026 {BRAND}. Με την επιφύλαξη παντός δικαιώματος.</p>
<p class="cb-footer__legal">
<a href="{r}politiki-aporritou.html">Πολιτική Απορρήτου</a>
<a href="{r}oroi-xrisis.html">Όροι Χρήσης</a>
<a href="{r}sitemap.xml">Χάρτης ιστότοπου</a>
</p>
<p class="cb-credit">Made by <a href="https://clinicbrain.gr/?utm_source=client-site&amp;utm_medium=footer&amp;utm_campaign=made-by" target="_blank" rel="noopener noreferrer">CLINICBRAIN</a></p>
</div>
</div>
</footer>

<a class="cb-fab" href="tel:+30{PHONE}" aria-label="Καλέστε το ιατρείο στο {PHONE_P}">
{icon('phone','w-5 h-5')}<span>Καλέστε μας</span></a>

<script src="{r}assets/js/{ASSETS['js']}" defer></script>
</body>
</html>"""


def breadcrumbs(depth, trail):
    """trail: [(name, relative_href_or_None)]"""
    r = rel(depth)
    parts = []
    for i, (name, href) in enumerate(trail):
        last = i == len(trail) - 1
        if last or not href:
            parts.append('<li aria-current="page">%s</li>' % name)
        else:
            parts.append('<li><a href="%s%s">%s</a></li>' % (r, href, name))
    return ('<nav class="cb-crumbs" aria-label="Διαδρομή"><ol>%s</ol></nav>'
            % "".join(parts))


def page_hero(eyebrow, h1, lede, crumbs_html, marq_word=None):
    marq = marquee(marq_word, dir="1", top="22%", dark=True, repeat=5) if marq_word else ""
    return f"""<section class="cb-page-hero">
<div class="cb-page-hero__bg" aria-hidden="true"><div class="cb-hero-glow"></div><div class="cb-hero-grid"></div></div>
{marq}
<div class="container mx-auto px-6 md:px-12 relative z-10">
{crumbs_html}
<span class="cb-eyebrow cb-eyebrow--light">{eyebrow}</span>
<h1 class="cb-page-hero__h1">{h1}</h1>
<p class="cb-page-hero__lede">{lede}</p>
</div>
</section>"""


def render(*, depth, title, description, canonical, ld_graph, active, content,
           og_type="website", noindex=False, with_cta=True):
    return (head(depth=depth, title=title, description=description, canonical=canonical,
                 ld_graph=ld_graph, og_type=og_type, noindex=noindex)
            + header(depth, active)
            + '\n<main id="main" data-anim="page">\n' + content + '\n</main>\n'
            + (cta_band(depth) if with_cta else "")
            + footer(depth))


# ------------------------------------------------------------------ πρόσθετο CSS
NEW_CSS = r"""
/* ==================== multipage layer — CLINICBRAIN ==================== */
/* λείπουν από το tailwind build που κληρονομήσαμε */
.w-7 { width: 1.75rem; } .h-7 { height: 1.75rem; }

html { scroll-behavior: smooth; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }

/* Δίχτυ ασφαλείας για οριζόντια κύλιση στο κινητό.
   Χρησιμοποιούμε clip και ΟΧΙ hidden: το hidden δημιουργεί scroll container
   και θα ακύρωνε το position:sticky σε header και πλευρική στήλη. */
body { background: var(--color-stone-white); overflow-x: clip; }
img, svg, iframe, video { max-width: 100%; }
img { height: auto; }
/* Τα παιδιά grid/flex έχουν min-width:auto και αρνούνται να συρρικνωθούν κάτω
   από το περιεχόμενό τους — η κλασική αιτία οριζόντιας κύλισης. */
.cb-grid-2 > *, .cb-cards > *, .cb-footer__grid > *, .cb-pub > *,
.cb-facts li > *, .cb-cta-band__in > *, .cb-contact-card__row > * { min-width: 0; }

/* Μακριές συμβολοσειρές χωρίς κενά (email, διευθύνσεις) */
.cb-contact-card a, .cb-footer__list a, .cb-prose a { overflow-wrap: anywhere; }

.cb-skip { position: absolute; left: -9999px; top: 0; z-index: 10000; background: var(--cb-ink);
  color: #fff; padding: .75rem 1.25rem; font-size: .8rem; }
.cb-skip:focus { left: .5rem; top: .5rem; }
:focus-visible { outline: 2px solid var(--cb-blue); outline-offset: 3px; }

/* ---- topbar + header ---- */
.cb-topbar { background: var(--cb-ink); color: rgba(242,247,251,.82); font-size: .74rem; }
.cb-topbar__in { max-width: 96rem; margin: 0 auto; padding: .5rem 1.5rem; display: flex;
  gap: 1.5rem; align-items: center; justify-content: flex-end; flex-wrap: wrap; }
.cb-topbar__item { display: inline-flex; align-items: center; gap: .45rem; color: inherit;
  text-decoration: none; transition: color .3s ease; }
.cb-topbar__item:hover { color: #fff; }
.cb-topbar__item--tel { font-weight: 500; letter-spacing: .04em; }
@media (max-width: 640px) { .cb-topbar__in { justify-content: center; gap: 1rem; }
  .cb-topbar__item--hours { display: none; } }

.cb-header { position: sticky; top: 0; z-index: 50; background: rgba(242,247,251,.94);
  -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(27,127,196,.14); padding: .9rem 0; }
.cb-logo { display: inline-flex; align-items: center; gap: .7rem; text-decoration: none; }
.cb-logo__txt { display: flex; flex-direction: column; line-height: 1.15; }
.cb-logo__txt strong { font-family: var(--font-serif); font-weight: 500; font-size: 1.15rem;
  letter-spacing: .01em; color: var(--cb-ink); }
.cb-logo__txt em { font-style: normal; font-size: .6rem; letter-spacing: .22em;
  text-transform: uppercase; color: var(--cb-blue); margin-top: .18rem; }
.cb-logo--footer .cb-logo__txt strong { color: #f2f7fb; }
.cb-logo--footer .cb-logo__txt em { color: var(--cb-blue-soft); }

.cb-nav { display: flex; gap: 1.6rem; }
.cb-nav__link { font-size: .7rem; letter-spacing: .17em; text-transform: uppercase;
  color: var(--cb-ink); text-decoration: none; padding-bottom: .3rem; position: relative;
  transition: color .3s ease; }
.cb-nav__link::after { content: ""; position: absolute; left: 0; bottom: 0; height: 1px; width: 0;
  background: var(--cb-blue); transition: width .35s ease; }
.cb-nav__link:hover { color: var(--cb-blue); }
.cb-nav__link:hover::after, .cb-nav__link.is-active::after { width: 100%; }
.cb-nav__link.is-active { color: var(--cb-blue); }
.cb-burger { color: var(--cb-ink); background: none; border: 0; cursor: pointer; padding: .25rem; }

/* ---- κουμπιά ---- */
.cb-btn { display: inline-flex; align-items: center; gap: .75rem; padding: 1.05rem 2rem;
  font-size: .7rem; letter-spacing: .2em; text-transform: uppercase; text-decoration: none;
  border: 1px solid transparent; cursor: pointer; transition: all .4s ease;
  background: var(--cb-blue); color: #fff; }
.cb-btn:hover { background: var(--cb-ink); color: #fff; }
.cb-btn--sm { padding: .7rem 1.25rem; font-size: .64rem; }
.cb-btn--dark { background: var(--cb-ink); }
.cb-btn--dark:hover { background: var(--cb-blue); }
.cb-btn--light { background: #f2f7fb; color: var(--cb-ink); }
.cb-btn--light:hover { background: #fff; color: var(--cb-ink); }
.cb-btn--outline { background: transparent; color: #f2f7fb; border-color: rgba(242,247,251,.45); }
.cb-btn--outline:hover { background: #f2f7fb; color: var(--cb-ink); border-color: #f2f7fb; }
.cb-btn--ghost { background: transparent; color: var(--cb-ink); border-color: rgba(12,44,72,.25); }
.cb-btn--ghost:hover { background: var(--cb-ink); color: #fff; }
.cb-btn[disabled] { opacity: .55; cursor: progress; }
.cb-btn__arrow { transition: transform .3s ease; }
.cb-btn:hover .cb-btn__arrow { transform: translateX(6px); }

/* ---- overlay μενού ---- */
.dln-overlay__nav { max-height: 88vh; overflow-y: auto; padding: 2rem 1.5rem; }
.dln-overlay__sep { display: block; margin: 1.75rem 0 .5rem; font-size: .62rem; letter-spacing: .28em;
  text-transform: uppercase; color: var(--cb-blue-soft); }
.dln-overlay__sub { display: flex; flex-direction: column; gap: .55rem; }
.dln-overlay__sub a { font-family: var(--font-sans); font-size: .95rem; color: rgba(242,247,251,.75); }
.dln-overlay__tel { margin-top: 2rem; font-family: var(--font-sans) !important; font-size: 1.1rem !important;
  letter-spacing: .12em; border: 1px solid rgba(242,247,251,.35); padding: .8rem 1.6rem; }

/* ---- hero αρχικής ---- */
.cb-hero { position: relative; overflow: hidden; min-height: 88vh; display: flex; align-items: flex-end;
  background: linear-gradient(160deg,#0b2942 0%,#123f63 45%,#0d2c48 100%); color: #f2f7fb;
  padding: 7rem 0 6rem; }
.cb-hero__bg { position: absolute; inset: 0; }
.cb-hero__in { max-width: 54rem; }
.cb-hero__h1 { font-family: var(--font-serif); font-weight: 300; letter-spacing: -.025em;
  font-size: clamp(2.4rem, 6.2vw, 4.5rem); line-height: 1.07; margin: 1.1rem 0 1.5rem; }
.cb-hero__lede { max-width: 46rem; font-weight: 300; font-size: 1.08rem; line-height: 1.8;
  color: rgba(242,247,251,.76); }
.cb-hero__actions { display: flex; flex-wrap: wrap; gap: .9rem; margin-top: 2.5rem; }
.cb-hero__cue { position: absolute; left: 50%; transform: translateX(-50%); bottom: 1.4rem; z-index: 2;
  display: flex; flex-direction: column; align-items: center; gap: .4rem;
  font-size: .58rem; letter-spacing: .3em; color: rgba(242,247,251,.55); }
@media (max-width: 640px) { .cb-hero { min-height: 78vh; padding: 4.5rem 0 5rem; } .cb-hero__cue { display: none; } }

/* ---- εσωτερικό hero ---- */
.cb-page-hero { position: relative; overflow: hidden; background: linear-gradient(160deg,#0b2942 0%,#123f63 50%,#0d2c48 100%);
  color: #f2f7fb; padding: 5.5rem 0 4.5rem; }
.cb-page-hero__bg { position: absolute; inset: 0; }
.cb-page-hero__h1 { font-family: var(--font-serif); font-weight: 300; letter-spacing: -.02em;
  font-size: clamp(2.1rem, 5.2vw, 3.6rem); line-height: 1.1; margin: .5rem 0 1rem; max-width: 22ch; }
.cb-page-hero__lede { max-width: 60ch; font-weight: 300; line-height: 1.75; color: rgba(242,247,251,.78);
  font-size: 1.05rem; }
.cb-eyebrow { display: inline-block; font-size: .66rem; letter-spacing: .28em; text-transform: uppercase;
  color: var(--cb-blue); border-left: 2px solid currentColor; padding-left: .85rem; }
.cb-eyebrow--light { color: var(--cb-blue-soft); }

/* ---- ψίχουλα ---- */
.cb-crumbs { margin-bottom: 1.6rem; }
.cb-crumbs ol { display: flex; flex-wrap: wrap; gap: .4rem; list-style: none; margin: 0; padding: 0;
  font-size: .7rem; letter-spacing: .1em; color: rgba(242,247,251,.6); }
.cb-crumbs li + li::before { content: "/"; margin-right: .4rem; opacity: .5; }
.cb-crumbs a { color: inherit; text-decoration: none; }
.cb-crumbs a:hover { color: #fff; text-decoration: underline; text-underline-offset: 3px; }
.cb-crumbs--dark ol { color: var(--cb-muted); }
.cb-crumbs--dark a:hover { color: var(--cb-blue); }

/* ---- γιγαντιαία γράμματα στο βάθος (κινούνται με το scroll) ---- */
.cb-marq { position: absolute; left: 0; width: 100%; z-index: 0; display: flex;
  overflow: hidden; white-space: nowrap; pointer-events: none; user-select: none;
  opacity: .05; }
.cb-marq--dark { opacity: .055; }
.cb-marq__track { display: flex; gap: 4rem; font-family: var(--font-serif); font-weight: 300;
  font-size: 20vw; line-height: .92; text-transform: uppercase; letter-spacing: -.05em;
  color: var(--cb-ink); will-change: transform; }
.cb-marq--dark .cb-marq__track { color: #f2f7fb; }
@media (max-width: 768px) { .cb-marq__track { font-size: 30vw; } }
@media (prefers-reduced-motion: reduce) { .cb-marq__track { transform: none !important; } }

/* Μόνο οι ενότητες με αυτή την κλάση ψαλιδίζουν — το overflow:hidden θα
   ακύρωνε το position:sticky της πλευρικής στήλης στις υπόλοιπες. */
.cb-section--marq { position: relative; overflow: hidden; }
.cb-section--marq > .container { position: relative; z-index: 10; }

.cb-footer { position: relative; overflow: hidden; }
.cb-footer__loop { position: absolute; inset: 0; z-index: 0; opacity: .05;
  display: flex; flex-direction: column; justify-content: center; gap: 2rem;
  overflow: hidden; white-space: nowrap; pointer-events: none; user-select: none; }
.cb-footer__loop > div { font-family: var(--font-serif); font-weight: 300; font-size: 15vw;
  line-height: 1; text-transform: uppercase; letter-spacing: -.05em; color: #f2f7fb; }

/* ---- τυπογραφία άρθρου ---- */
.cb-section { padding: 5.5rem 0; }
.cb-section--tight { padding: 4rem 0; }
.cb-section--beige { background: var(--color-warm-beige); }
.cb-section--dark { background: var(--cb-ink); color: #f2f7fb; }
.cb-h2 { font-family: var(--font-serif); font-weight: 300; letter-spacing: -.02em;
  font-size: clamp(1.85rem, 4vw, 2.9rem); line-height: 1.15; color: var(--cb-ink); margin: .6rem 0 1.1rem; }
.cb-section--dark .cb-h2 { color: #f2f7fb; }
.cb-h3 { font-family: var(--font-serif); font-weight: 400; font-size: 1.45rem; color: var(--cb-ink);
  margin: 2.4rem 0 .7rem; }
.cb-lede { font-size: 1.1rem; font-weight: 300; line-height: 1.8; color: var(--cb-muted); max-width: 62ch; }
.cb-prose { font-weight: 300; line-height: 1.85; color: var(--cb-muted); max-width: 68ch; }
.cb-prose p { margin: 0 0 1.15rem; }
.cb-prose strong { font-weight: 500; color: var(--cb-ink); }
.cb-prose a { color: var(--cb-blue); text-decoration: underline; text-underline-offset: 3px; }
.cb-prose ul, .cb-prose ol { margin: 0 0 1.4rem; padding-left: 0; list-style: none; }
.cb-prose ul li { position: relative; padding-left: 1.6rem; margin-bottom: .6rem; }
.cb-prose ul li::before { content: ""; position: absolute; left: .25rem; top: .72em; width: 6px; height: 6px;
  border-radius: 50%; background: var(--cb-blue); }
.cb-prose ol { counter-reset: cb; }
.cb-prose ol li { position: relative; padding-left: 2rem; margin-bottom: .6rem; counter-increment: cb; }
.cb-prose ol li::before { content: counter(cb); position: absolute; left: 0; top: 0;
  font-size: .72rem; letter-spacing: .1em; color: var(--cb-blue); padding-top: .35em; }
.cb-prose h3 { font-family: var(--font-serif); font-weight: 400; font-size: 1.35rem;
  color: var(--cb-ink); margin: 2rem 0 .6rem; }
.cb-grid-2 { display: grid; grid-template-columns: 1fr; gap: 3rem; }
@media (min-width: 1024px) { .cb-grid-2 { grid-template-columns: 1fr 1fr; gap: 4.5rem; align-items: start; } }
.cb-grid-2--aside { }
@media (min-width: 1024px) { .cb-grid-2--aside { grid-template-columns: minmax(0,1.55fr) minmax(0,1fr); } }

/* ---- κάρτες ---- */
.cb-cards { display: grid; grid-template-columns: 1fr; gap: 1.5rem; }
@media (min-width: 640px) { .cb-cards { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .cb-cards--3 { grid-template-columns: repeat(3, 1fr); } }
.cb-card { display: flex; flex-direction: column; gap: .85rem; padding: 2rem 1.75rem;
  background: #fff; border: 1px solid rgba(12,44,72,.09); text-decoration: none;
  transition: transform .4s ease, box-shadow .4s ease, border-color .4s ease; }
.cb-card:hover { transform: translateY(-4px); border-color: rgba(27,127,196,.4);
  box-shadow: 0 18px 40px -22px rgba(12,44,72,.45); }
.cb-card__ic { color: var(--cb-blue); }
.cb-card__t { font-family: var(--font-serif); font-size: 1.3rem; color: var(--cb-ink); line-height: 1.25; }
.cb-card__d { font-size: .9rem; font-weight: 300; line-height: 1.65; color: var(--cb-muted); }
.cb-card__more { margin-top: auto; padding-top: .6rem; font-size: .66rem; letter-spacing: .2em;
  text-transform: uppercase; color: var(--cb-blue); }
.cb-card__more span { display: inline-block; transition: transform .3s ease; }
.cb-card:hover .cb-card__more span { transform: translateX(5px); }

/* ---- πλευρική στήλη ---- */
.cb-aside { position: sticky; top: 6.5rem; display: flex; flex-direction: column; gap: 1.5rem; }
.cb-contact-card { background: #fff; border: 1px solid rgba(12,44,72,.1); padding: 1.9rem 1.7rem;
  display: flex; flex-direction: column; gap: 1.35rem; }
.cb-contact-card__row { display: flex; gap: .85rem; align-items: flex-start; font-weight: 300;
  color: var(--cb-ink); font-size: .95rem; }
.cb-contact-card__row a { color: inherit; text-decoration: none; }
.cb-contact-card__row a:hover { color: var(--cb-blue); text-decoration: underline; text-underline-offset: 3px; }
.cb-contact-card__k { display: block; font-size: .62rem; letter-spacing: .2em; text-transform: uppercase;
  color: var(--cb-blue); margin-bottom: .3rem; }
.cb-open-badge { display: inline-block; font-size: .58rem; letter-spacing: .14em; text-transform: uppercase;
  padding: .12rem .5rem; border-radius: 999px; vertical-align: middle; }
.cb-open-badge.is-open { background: rgba(31,150,90,.16); color: #1f965a; }
.cb-open-badge.is-closed { background: rgba(217,43,63,.14); color: #d92b3f; }
.cb-topbar .cb-open-badge.is-open { color: #6fdca5; background: rgba(111,220,165,.14); }
.cb-topbar .cb-open-badge.is-closed { color: #ff9aa6; background: rgba(255,154,166,.14); }

/* ---- πίνακας γρήγορων στοιχείων ---- */
.cb-facts { list-style: none; margin: 0; padding: 0; border-top: 1px solid rgba(12,44,72,.12); }
.cb-facts li { display: grid; grid-template-columns: 1fr; gap: .2rem; padding: .95rem 0;
  border-bottom: 1px solid rgba(12,44,72,.12); font-weight: 300; color: var(--cb-muted); }
@media (min-width: 480px) { .cb-facts li { grid-template-columns: 9.5rem 1fr; gap: 1rem; align-items: baseline; } }
.cb-facts b { font-weight: 400; font-size: .66rem; letter-spacing: .18em; text-transform: uppercase;
  color: var(--cb-blue); }

/* ---- CTA band ---- */
.cb-cta-band { background: linear-gradient(135deg,#0d3253 0%,#1b5a8c 100%); color: #f2f7fb; padding: 3.5rem 0; }
.cb-cta-band__in { display: flex; flex-direction: column; gap: 1.75rem; align-items: flex-start;
  justify-content: space-between; }
@media (min-width: 900px) { .cb-cta-band__in { flex-direction: row; align-items: center; } }
.cb-cta-band__title { font-family: var(--font-serif); font-weight: 300; font-size: clamp(1.6rem,3.2vw,2.3rem); }
.cb-cta-band__lede { font-weight: 300; color: rgba(242,247,251,.75); margin-top: .4rem; }
.cb-cta-band__actions { display: flex; flex-wrap: wrap; gap: .9rem; }

/* ---- online ραντεβού (Calendly) ---- */
.cb-booking { background: #fff; border: 1px solid rgba(12,44,72,.1); padding: 1.5rem;
  box-shadow: 0 24px 60px -40px rgba(12,44,72,.5); }
@media (min-width: 768px) { .cb-booking { padding: 2rem; } }
.cb-booking__note { margin-top: 1.4rem; padding-top: 1.2rem; border-top: 1px solid rgba(12,44,72,.1);
  font-size: .78rem; font-weight: 300; line-height: 1.7; color: var(--cb-muted); }
.cb-booking__note a { color: var(--cb-red); font-weight: 500; }
/* όταν μπει το πραγματικό embed, να μη «σπάει» το πλάτος σε κινητά */
.cb-booking .calendly-inline-widget { min-width: 0 !important; width: 100%; }

/* ---- footer ---- */
.cb-footer { background: var(--cb-ink); color: rgba(242,247,251,.7); padding: 4.5rem 0 2rem;
  font-weight: 300; font-size: .9rem; }
.cb-footer__grid { display: grid; grid-template-columns: 1fr; gap: 2.75rem; }
@media (min-width: 640px) { .cb-footer__grid { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .cb-footer__grid { grid-template-columns: 1.4fr 1fr 1.2fr 1.4fr; gap: 3rem; } }
.cb-footer__col { min-width: 0; }
.cb-footer__col--brand { max-width: 34ch; }
.cb-footer__tag { margin: 1.1rem 0 1.5rem; max-width: 32ch; line-height: 1.7; color: rgba(242,247,251,.55); }
.cb-footer__h { font-size: .64rem; letter-spacing: .24em; text-transform: uppercase;
  color: var(--cb-blue-soft); margin-bottom: 1.1rem; font-weight: 500; }
.cb-footer__list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: .6rem; }
.cb-footer__list a { color: inherit; text-decoration: none; transition: color .3s ease; }
.cb-footer__list a:hover { color: #fff; text-decoration: underline; text-underline-offset: 3px; }
.cb-footer__list--contact { gap: .75rem; }
.cb-footer__hours { margin-top: 1.1rem; font-size: .8rem; line-height: 1.7; color: rgba(242,247,251,.5); }
.cb-footer__areas { margin-top: 3rem; padding-top: 1.5rem; border-top: 1px solid rgba(242,247,251,.1);
  font-size: .8rem; line-height: 1.8; color: rgba(242,247,251,.5); }
.cb-footer__areas strong { color: rgba(242,247,251,.75); font-weight: 500; }
.cb-footer__bottom { margin-top: 1.5rem; padding-top: 1.5rem; border-top: 1px solid rgba(242,247,251,.1);
  display: flex; flex-wrap: wrap; gap: .7rem 1.75rem; align-items: center; justify-content: space-between;
  font-size: .74rem; }
.cb-footer__legal { display: flex; flex-wrap: wrap; gap: 1.25rem; }
.cb-footer__legal a { color: inherit; text-decoration: none; }
.cb-footer__legal a:hover { color: #fff; text-decoration: underline; text-underline-offset: 3px; }

/* ---- floating call ---- */
.cb-fab { position: fixed; right: 1.25rem; bottom: 1.25rem; z-index: 45; display: inline-flex;
  align-items: center; gap: .6rem; padding: .95rem 1.4rem; border-radius: 999px; background: var(--cb-red);
  color: #fff; text-decoration: none; font-size: .68rem; letter-spacing: .18em; text-transform: uppercase;
  box-shadow: 0 14px 30px -12px rgba(217,43,63,.7); transition: transform .3s ease, background-color .3s ease; }
.cb-fab:hover { transform: translateY(-3px); background: #b81f31; }
@media (max-width: 480px) { .cb-fab span { display: none; } .cb-fab { padding: 1rem; } }

/* ---- εμφάνιση στο scroll ---- */
[data-reveal] { opacity: 0; transform: translateY(26px); transition: opacity .8s ease, transform .8s cubic-bezier(.16,1,.3,1); }
[data-reveal].is-in { opacity: 1; transform: none; }
@media (prefers-reduced-motion: reduce) { [data-reveal] { opacity: 1; transform: none; transition: none; } }

/* ---- διάφορα ---- */
.cb-note { border-left: 3px solid var(--cb-blue); background: rgba(27,127,196,.06);
  padding: 1.25rem 1.5rem; font-weight: 300; line-height: 1.75; color: var(--cb-muted); margin: 2rem 0; }
.cb-note--alert { border-color: var(--cb-red); background: rgba(217,43,63,.06); }
.cb-note strong { color: var(--cb-ink); font-weight: 500; }
.cb-figure { margin: 0; }
.cb-figure img { width: 100%; display: block; }
.cb-figure figcaption { margin-top: .7rem; font-size: .75rem; color: var(--cb-muted); font-weight: 300; }
.cb-gallery { display: grid; grid-template-columns: 1fr; gap: 1.25rem; }
.cb-gallery__item { margin: 0; overflow: hidden; background: #fff; border: 1px solid rgba(12,44,72,.1);
  box-shadow: 0 24px 70px -52px rgba(12,44,72,.65); }
.cb-gallery__item img { width: 100%; height: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block; }
@media (min-width: 900px) {
  .cb-gallery--3 { grid-template-columns: 1.25fr .85fr; grid-template-rows: repeat(2, minmax(0, 1fr)); align-items: stretch; }
  .cb-gallery__item--wide { grid-row: span 2; }
  .cb-gallery__item--wide img { aspect-ratio: 1.38 / 1; }
}
.cb-reviews { display: grid; grid-template-columns: 1fr; gap: 1.25rem; }
.cb-reviews, .cb-reviews > * { min-width: 0; max-width: 100%; }
@media (min-width: 760px) { .cb-reviews { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (min-width: 1180px) { .cb-reviews { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.cb-review { background: #fff; border: 1px solid rgba(12,44,72,.1); padding: 1.55rem;
  display: flex; flex-direction: column; gap: 1rem; min-height: 13.5rem;
  box-shadow: 0 22px 58px -48px rgba(12,44,72,.55); overflow-wrap: anywhere; }
.cb-review__top { display: flex; justify-content: space-between; gap: 1rem; align-items: flex-start; }
.cb-review * { min-width: 0; max-width: 100%; }
.cb-review__top > div { min-width: 0; }
.cb-review h3 { font-family: var(--font-serif); font-size: 1.28rem; line-height: 1.2; color: var(--cb-ink); margin: 0; overflow-wrap: anywhere; }
.cb-review__top span { display: block; margin-top: .25rem; font-size: .72rem; letter-spacing: .08em;
  text-transform: uppercase; color: var(--cb-muted); line-height: 1.5; }
.cb-review__top strong { color: var(--cb-blue); font-size: .82rem; white-space: nowrap; }
.cb-review__stars { color: var(--cb-red); letter-spacing: .08em; font-size: .9rem; }
.cb-review__text { font-weight: 300; line-height: 1.75; color: var(--cb-muted); margin: 0; overflow-wrap: anywhere; word-break: break-word; }
.cb-review__text--empty { color: rgba(68,100,127,.72); margin-top: auto; }
.cb-chips { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.25rem; }
.cb-chip { display: inline-block; padding: .4rem .9rem; border: 1px solid rgba(27,127,196,.3);
  border-radius: 999px; font-size: .72rem; font-weight: 300; color: var(--cb-blue); text-decoration: none;
  transition: all .3s ease; }
.cb-chip:hover { background: var(--cb-blue); color: #fff; border-color: var(--cb-blue); }
.cb-stats { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1.5rem; margin-top: 2.5rem; }
@media (min-width: 900px) { .cb-stats { grid-template-columns: repeat(4, 1fr); } }
.cb-stat b { display: block; font-family: var(--font-serif); font-size: 2.4rem; font-weight: 300;
  color: var(--cb-blue); line-height: 1; }
.cb-stat span { display: block; margin-top: .5rem; font-size: .78rem; font-weight: 300; color: var(--cb-muted); }
.cb-section--dark .cb-stat b { color: var(--cb-blue-soft); }
.cb-section--dark .cb-stat span { color: rgba(242,247,251,.6); }
.cb-map { border: 0; width: 100%; height: 380px; display: block; filter: grayscale(.25); }

/* ==================== διορθώσεις για κινητά ==================== */

/* Πίνακας ωραρίου: κάθε ώρα αδιάσπαστη, τα διαστήματα αναδιπλώνονται.
   Οι κανόνες nowrap του base.css ακυρώνονται εδώ. */
.cb-hours { table-layout: auto; }
.cb-hours th { white-space: normal; }
.cb-hours__r { display: inline-block; white-space: nowrap; }
.cb-hours__r + .cb-hours__r::before { content: "·"; margin: 0 .45rem 0 .3rem; opacity: .45; }
.cb-hours__tag { display: inline-block; margin-left: .4rem; color: var(--cb-blue); font-size: .85em; }
.cb-hours__closed { opacity: .65; }
@media (max-width: 600px) {
  .cb-hours, .cb-hours tbody, .cb-hours tr, .cb-hours th, .cb-hours td { display: block; width: 100%; }
  .cb-hours tr { padding: .5rem 0; border-bottom: 1px solid rgba(12,44,72,.08); }
  .cb-hours tr:last-child { border-bottom: 0; padding-bottom: 0; }
  .cb-hours th { padding: 0 0 .2rem; font-size: .64rem; letter-spacing: .18em;
    text-transform: uppercase; color: var(--cb-blue); }
  .cb-hours td { padding: 0; }
  .cb-hours__tag { margin-left: 0; display: block; }
}

/* Κουμπιά: λιγότερο padding και letter-spacing ώστε να χωρούν οι μακριές ετικέτες */
.cb-btn { max-width: 100%; }
@media (max-width: 480px) {
  .cb-btn { padding: .95rem 1.15rem; letter-spacing: .12em; font-size: .66rem; gap: .5rem; }
  .cb-btn--sm { padding: .65rem .9rem; }
}

/* Επικεφαλίδες: το κάτω όριο του clamp ήταν πολύ μεγάλο για οθόνες 360-390px */
.cb-hero__h1 { font-size: clamp(2rem, 7.4vw, 4.5rem); }
.cb-page-hero__h1 { font-size: clamp(1.85rem, 6.4vw, 3.6rem); }
.cb-h2 { font-size: clamp(1.6rem, 4.6vw, 2.9rem); overflow-wrap: anywhere; }
.cb-lede, .cb-prose, .cb-facts span { overflow-wrap: anywhere; }

/* Στο κινητό η μπάρα κορυφής φεύγει εντελώς: το τηλέφωνο είναι ήδη διαθέσιμο
   από το αιωρούμενο κουμπί κλήσης και από το μενού. */
@media (max-width: 767px) {
  .cb-topbar { display: none; }
}

/* Το λογότυπο δεν πρέπει να σπρώχνει το burger εκτός οθόνης */
@media (max-width: 380px) {
  .cb-logo__txt strong { font-size: 1rem; }
  .cb-logo__txt em { font-size: .55rem; letter-spacing: .16em; }
}

/* Ενότητα χάρτη: το περιεχόμενο χρειάζεται τα ίδια περιθώρια με τις υπόλοιπες */
.cb-mapsection { padding-inline: 1.5rem; }
@media (min-width: 768px) { .cb-mapsection { padding-inline: 3rem; } }

/* Οι μεγάλες ιατρικές λέξεις («υπερηχοκαρδιογράφημα», 21 χαρακτήρες) δεν
   χωρούν σε οθόνη 320px και έσπρωχναν τη σελίδα οριζόντια. Το break-word
   σπάει μόνο όταν η λέξη πραγματικά δεν χωράει. */
body { overflow-wrap: break-word; }

/* Ερωτήσεις FAQ: ο τίτλος μοιράζεται τη γραμμή με το στρογγυλό κουμπί */
@media (max-width: 520px) {
  .cb-faq { padding-block: 1.4rem; }
  .cb-faq h3 { font-size: 1.15rem; line-height: 1.35; padding-right: .9rem; }
  .cb-faq .w-12 { width: 2.25rem; height: 2.25rem; }
  .cb-faq .w-5 { width: 1rem; height: 1rem; }
}
"""
