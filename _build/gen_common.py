# -*- coding: utf-8 -*-
"""Κοινά δομικά στοιχεία για τον ιστότοπο του Καρδιολογικού Ιατρείου Αλεξούδη."""
import json, pathlib, re

BASE = pathlib.Path(
    "/Users/apostolospollalis/Library/CloudStorage/GoogleDrive-apostolos@clinicbrain.gr/"
    "Shared drives/BRAIN GROUP/CLINICBRAIN/CLIENTS FORM/"
    "2026-08-13 · ΚΑΡΔΙΟΛΟΓΙΚΟ ΙΑΤΡΕΙΟ ΑΛΕΞΟΥΔΗ ΑΠΟΣΤΟΛΟΥ  · Καρδιολόγος"
)
WEB = BASE / "website"

# ------------------------------------------------------------------ ταυτότητα
SITE_URL   = "https://www.kardiologos-orestiada.gr"
BRAND      = "Καρδιολογικό Ιατρείο Αλεξούδη Αποστόλου"
DOCTOR     = "Απόστολος Αλεξούδης"
DOCTOR_LN  = "Δρ. Απόστολος Αλεξούδης"
SPECIALTY  = "Καρδιολόγος"
STREET     = "Βασιλέως Κωνσταντίνου 12"
CITY       = "Ορεστιάδα"
REGION     = "Έβρος"
ZIP        = "68200"
ZIP_PRETTY = "682 00"
PHONE      = "2552022998"
PHONE_P    = "25520 22998"
MOBILE     = "6944141912"
MOBILE_P   = "6944 141912"
EMAIL      = "apocardio@hotmail.com"
FACEBOOK   = "https://www.facebook.com/share/19W2emvhzn/?mibextid=wwXIfr"
PUBMED     = "https://pubmed.ncbi.nlm.nih.gov/?term=Alexoudis+a"
MAPS       = "https://www.google.com/maps/search/?api=1&query=" \
             "%CE%92%CE%B1%CF%83%CE%B9%CE%BB%CE%AD%CF%89%CF%82+%CE%9A%CF%89%CE%BD%CF%83%CF%84%CE%B1%CE%BD%CF%84%CE%AF%CE%BD%CE%BF%CF%85+12+%CE%9F%CF%81%CE%B5%CF%83%CF%84%CE%B9%CE%AC%CE%B4%CE%B1"
LAT, LON   = "41.5028", "26.5311"     # Ορεστιάδα — να επιβεβαιωθεί με το ακριβές στίγμα

AREAS = ["Ορεστιάδα", "Νέα Βύσσα", "Δίκαια", "Κυπρίνος", "Πεντάλοφος", "Ρίζια",
         "Καστανιές", "Διδυμότειχο", "Σουφλί", "Έβρος"]

# Ονόματα στατικών αρχείων με αποτύπωμα περιεχομένου (συμπληρώνονται στο build).
# Χωρίς αυτό, το Cache-Control: immutable κρατούσε τους επισκέπτες κολλημένους
# στο παλιό CSS για έναν χρόνο, αφού το όνομα «site.css» δεν άλλαζε ποτέ.
ASSETS = {"css": "site.css", "js": "site.js"}

# ------------------------------------------------------------------ πλοήγηση
NAV = [
    ("Αρχική",            "index.html"),
    ("Ο Ιατρός",          "o-iatros.html"),
    ("Υπηρεσίες",         "ypiresies.html"),
    ("Δημοσιεύσεις",      "dimosieuseis.html"),
    ("Συχνές Ερωτήσεις",  "syxnes-erotiseis.html"),
    ("Επικοινωνία",       "epikoinonia.html"),
]

SERVICES = [
    dict(slug="ypiresies/ypirixokardiografima-triplex.html",
         nav="Υπερηχοκαρδιογράφημα – Triplex",
         short="Υπερηχοκαρδιογράφημα &amp; Triplex",
         teaser="Διαθωρακικός υπέρηχος καρδιάς με έγχρωμο Doppler, για τη λειτουργία του μυοκαρδίου, τις βαλβίδες και τη ροή του αίματος.",
         icon="heart"),
    dict(slug="ypiresies/ilektrokardiografima-dokimasia-koposeos.html",
         nav="ΗΚΓ &amp; Δοκιμασία Κοπώσεως",
         short="Ηλεκτροκαρδιογράφημα &amp; Δοκιμασία Κοπώσεως",
         teaser="Ηλεκτροκαρδιογράφημα ηρεμίας και τεστ κοπώσεως σε κυλιόμενο τάπητα, για στηθάγχη, αρρυθμίες και πίεση στην άσκηση.",
         icon="ecg"),
    dict(slug="ypiresies/holter-rythmou-kai-piesis.html",
         nav="Holter Ρυθμού &amp; Πιέσεως",
         short="Holter Ρυθμού έως 96 Ώρες &amp; Holter Πιέσεως",
         teaser="Συνεχής καταγραφή καρδιακού ρυθμού έως τέσσερις ημέρες και 24ωρη καταγραφή αρτηριακής πίεσης.",
         icon="holter"),
    dict(slug="ypiresies/proathlitikos-elegxos.html",
         nav="Προαθλητικός Έλεγχος",
         short="Προαθλητικός Έλεγχος &amp; Πιστοποιητικό",
         teaser="Πλήρης έλεγχος καταλληλότητας για άθληση, με χορήγηση του πιστοποιητικού που ζητούν σύλλογοι και σχολεία.",
         icon="run"),
    dict(slug="ypiresies/kat-oikon-episkepseis.html",
         nav="Κατ' οίκον Επισκέψεις",
         short="Κατ' οίκον Καρδιολογικές Επισκέψεις",
         teaser="Καρδιολογική εκτίμηση στο σπίτι σας, με δυνατότητα υπερήχου επί τόπου, για ασθενείς με δυσκολία μετακίνησης.",
         icon="home"),
    dict(slug="ypiresies/kepa-fakelos-anapirias.html",
         nav="Ηλεκτρονικός Φάκελος ΚΕΠΑ",
         short="Ηλεκτρονικός Φάκελος Αναπηρίας ΚΕΠΑ",
         teaser="Συμπλήρωση του καρδιολογικού σκέλους του ηλεκτρονικού φακέλου ΚΕΠΑ, με την τεκμηρίωση που απαιτείται.",
         icon="file"),
]

ICONS = {
 "heart": '<path d="M20.8 5.6a5.4 5.4 0 0 0-7.7 0L12 6.7l-1.1-1.1a5.4 5.4 0 1 0-7.7 7.7l1.1 1.1L12 22l7.7-7.6 1.1-1.1a5.4 5.4 0 0 0 0-7.7z"/>',
 "ecg": '<path d="M2 12h4l2-6 4 12 3-8 2 2h5"/>',
 "holter": '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M10 8h4M10 12h4M10 16h2"/>',
 "run": '<circle cx="15" cy="4" r="2"/><path d="m9 21 2-5-3-3 1-5 4 2 3 1"/><path d="m7 12-3 1"/><path d="m14 14 3 3v4"/>',
 "home": '<path d="M3 10.5 12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
 "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M9 14h6M9 18h4"/>',
 "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.9.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m2 7 10 6 10-6"/>',
 "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
 "grad": '<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/><path d="m9 16 2 2 4-4"/>',
}

def icon(name, cls="w-6 h-6", sw="1.7"):
    # τα width/height μένουν ως ασφαλές fallback, ώστε το εικονίδιο να μη
    # «σκάει» στα 300×150 αν λείψει ποτέ ο κανόνας μεγέθους από το CSS
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" '
            'fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" class="%s" aria-hidden="true">%s</svg>' % (sw, cls, ICONS[name]))


def rel(depth):
    return "../" * depth


# ------------------------------------------------------------------ JSON-LD
def clinic_ld():
    return {
        "@type": "MedicalClinic",
        "@id": SITE_URL + "/#iatreio",
        "name": BRAND,
        "alternateName": "Καρδιολόγος Ορεστιάδα – Απόστολος Αλεξούδης",
        "url": SITE_URL + "/",
        "image": SITE_URL + "/assets/img/og-image.jpg",
        "logo": SITE_URL + "/assets/img/og-image.jpg",
        "description": ("Καρδιολογικό ιατρείο στην Ορεστιάδα Έβρου. Υπερηχοκαρδιογράφημα και triplex, "
                        "ηλεκτροκαρδιογράφημα και δοκιμασία κοπώσεως, Holter ρυθμού και πιέσεως, "
                        "προαθλητικός έλεγχος και κατ' οίκον επισκέψεις."),
        "medicalSpecialty": "Cardiovascular",
        "priceRange": "€€",
        "currenciesAccepted": "EUR",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": STREET,
            "addressLocality": CITY,
            "addressRegion": REGION,
            "postalCode": ZIP,
            "addressCountry": "GR",
        },
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
        "hasMap": MAPS,
        "telephone": ["+30" + PHONE, "+30" + MOBILE],
        "email": EMAIL,
        "sameAs": [FACEBOOK, PUBMED],
        "areaServed": [{"@type": "City", "name": a} for a in AREAS],
        "availableService": [
            {"@type": "MedicalTest", "name": "Υπερηχοκαρδιογράφημα (Triplex καρδιάς)"},
            {"@type": "MedicalTest", "name": "Ηλεκτροκαρδιογράφημα ηρεμίας"},
            {"@type": "MedicalTest", "name": "Δοκιμασία κοπώσεως σε κυλιόμενο τάπητα"},
            {"@type": "MedicalTest", "name": "Holter ρυθμού έως 96 ώρες"},
            {"@type": "MedicalTest", "name": "Holter αρτηριακής πίεσης 24 ωρών"},
            {"@type": "MedicalTest", "name": "Προαθλητικός έλεγχος"},
        ],
        "physician": {
            "@type": "Physician",
            "@id": SITE_URL + "/o-iatros.html#iatros",
            "name": DOCTOR,
            "honorificPrefix": "Δρ.",
            "jobTitle": SPECIALTY,
            "medicalSpecialty": "Cardiovascular",
            "url": SITE_URL + "/o-iatros.html",
            "sameAs": [PUBMED],
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "Università degli Studi dell'Insubria"},
        },
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Thursday"], "opens": "08:30", "closes": "13:30"},
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Monday", "Tuesday", "Thursday"], "opens": "17:30", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification",
             "dayOfWeek": ["Wednesday", "Friday"], "opens": "08:30", "closes": "13:30"},
        ],
    }


def website_ld():
    return {
        "@type": "WebSite",
        "@id": SITE_URL + "/#website",
        "url": SITE_URL + "/",
        "name": BRAND,
        "inLanguage": "el-GR",
        "publisher": {"@id": SITE_URL + "/#iatreio"},
    }


def breadcrumb_ld(trail):
    """trail: [(name, href_absolute), ...]"""
    return {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
            for i, (n, u) in enumerate(trail)
        ],
    }


def faq_ld(pairs):
    return {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}}
            for q, a in pairs
        ],
    }


# ------------------------------------------------------------------ κοινά μπλοκ
def faq_block(pairs):
    out = []
    for q, a in pairs:
        out.append(
            '<div class="cb-faq border-b border-dark-olive/10 py-8">'
            '<button class="w-full flex justify-between items-center text-left focus:outline-none group">'
            '<h3 class="font-serif text-2xl md:text-3xl text-dark-olive group-hover:text-olive-green transition-colors pr-8">'
            + q + '</h3>'
            '<div class="w-12 h-12 rounded-full border border-dark-olive/20 flex items-center justify-center '
            'group-hover:border-olive-green transition-colors shrink-0">'
            + icon("chev", "w-5 h-5 text-dark-olive group-hover:text-olive-green transition-transform duration-500", "2") +
            '</div></button>'
            '<div class="faq-answer"><div class="cb-prose">' + a + '</div></div></div>'
        )
    return "\n".join(out)


def hours_table():
    """Κάθε χρονικό διάστημα μπαίνει σε δικό του span: μένει αδιάσπαστο, αλλά
    τα διαστήματα μεταξύ τους αναδιπλώνονται ελεύθερα σε στενές οθόνες."""
    R = '<span class="cb-hours__r">%s</span>'
    HOME = R + '<span class="cb-hours__tag">κατ\' οίκον</span>'
    rows = [
        ("Δευτέρα",   (R % "08:30 – 13:30") + (R % "17:30 – 20:00")),
        ("Τρίτη",     (R % "08:30 – 13:30") + (R % "17:30 – 20:00")),
        ("Τετάρτη",   (R % "08:30 – 13:30") + (HOME % "17:00 – 20:00")),
        ("Πέμπτη",    (R % "08:30 – 13:30") + (R % "17:30 – 20:00")),
        ("Παρασκευή", (R % "08:30 – 13:30") + (HOME % "17:00 – 20:00")),
        ("Σάββατο &amp; Κυριακή", '<span class="cb-hours__closed">Κλειστά</span>'),
    ]
    body = "".join("<tr><th>%s</th><td>%s</td></tr>" % (d, h) for d, h in rows)
    return '<table class="cb-hours"><tbody>%s</tbody></table>' % body


def contact_card(depth):
    r = rel(depth)
    return f"""<div class="cb-contact-card">
<div class="cb-contact-card__row">{icon('pin', 'w-5 h-5 text-olive-green shrink-0')}
<div><span class="cb-contact-card__k">Διεύθυνση</span>
<a href="{MAPS}" target="_blank" rel="noopener noreferrer">{STREET}, {ZIP_PRETTY} {CITY} {REGION}</a></div></div>
<div class="cb-contact-card__row">{icon('phone', 'w-5 h-5 text-olive-green shrink-0')}
<div><span class="cb-contact-card__k">Τηλέφωνο</span>
<a href="tel:+30{PHONE}">{PHONE_P}</a> &nbsp;<span class="cb-tag">Ιατρείο</span><br>
<a href="tel:+30{MOBILE}">{MOBILE_P}</a> &nbsp;<span class="cb-tag">Κινητό</span></div></div>
<div class="cb-contact-card__row">{icon('mail', 'w-5 h-5 text-olive-green shrink-0')}
<div><span class="cb-contact-card__k">Email</span>
<a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div class="cb-contact-card__row">{icon('clock', 'w-5 h-5 text-olive-green shrink-0')}
<div><span class="cb-contact-card__k">Ωράριο <span class="cb-open-badge" data-open-status></span></span>
{hours_table()}</div></div>
</div>"""


def booking_embed():
    """Θέση ενσωμάτωσης του Calendly. Μέχρι να μπει, δείχνει έναν καθαρό
    placeholder με τα τηλέφωνα ώστε η σελίδα να μη μοιάζει σπασμένη."""
    return f"""<div class="cb-booking">
<!-- ══════════════════════════════════════════════════════════════════════
     CALENDLY · ΣΗΜΕΙΟ ΕΝΣΩΜΑΤΩΣΗΣ

     Αντικαταστήστε ΟΛΟ το <div class="cb-booking__ph"> ... </div> παρακάτω
     με το inline embed του Calendly:

       <div class="calendly-inline-widget"
            data-url="https://calendly.com/USERNAME/30min?hide_gdpr_banner=1&amp;primary_color=1b7fc4"
            style="min-width:320px;height:720px"></div>
       <script src="https://assets.calendly.com/assets/external/widget.js" async></script>

     Πριν τη δημοσίευση:
       • Ρυθμίστε στο Calendly διάρκεια ραντεβού 30 λεπτά.
       • Περάστε το ωράριο: Δευ/Τρι/Πεμ 08:30-13:30 & 17:30-20:00,
         Τετ/Παρ 08:30-13:30 (τα απογεύματα Τετ/Παρ είναι κατ' οίκον).
       • Συνδέστε το ημερολόγιο {EMAIL} για να αποφεύγονται διπλοκρατήσεις.
       • Το Calendly είναι εκτελών την επεξεργασία εκτός ΕΕ — αναφέρεται ήδη
         στην Πολιτική Απορρήτου· μην αφαιρέσετε εκείνη την παράγραφο.
     ══════════════════════════════════════════════════════════════════════ -->
<div class="cb-booking__ph">
{icon('calendar', 'cb-booking__ic')}
<p class="cb-booking__t">Ηλεκτρονικό ημερολόγιο ραντεβού</p>
<p class="cb-booking__d">Σε αυτό το σημείο θα ενσωματωθεί το σύστημα online κρατήσεων,
ώστε να επιλέγετε μόνοι σας ημέρα και ώρα.</p>
<p class="cb-booking__d cb-booking__d--em">Μέχρι τότε, κλείστε το ραντεβού σας τηλεφωνικά:</p>
<div class="cb-booking__actions">
<a class="cb-btn" href="tel:+30{PHONE}">{icon('phone','w-4 h-4')}<span>{PHONE_P}</span></a>
<a class="cb-btn cb-btn--ghost" href="tel:+30{MOBILE}">{icon('phone','w-4 h-4')}<span>{MOBILE_P}</span></a>
</div>
</div>
<p class="cb-booking__note">Το ραντεβού διαρκεί 30 λεπτά. Για επείγον περιστατικό (θωρακικός πόνος,
δύσπνοια, λιποθυμία) καλέστε αμέσως <a href="tel:166">166</a> ή <a href="tel:112">112</a>.</p>
</div>"""


def _unused_appointment_form():
    opts = ["Καρδιολογική εκτίμηση", "Υπερηχοκαρδιογράφημα – Triplex", "Ηλεκτροκαρδιογράφημα",
            "Δοκιμασία κοπώσεως", "Holter ρυθμού ή πιέσεως", "Προαθλητικός έλεγχος",
            "Κατ' οίκον επίσκεψη", "Ηλεκτρονικός φάκελος ΚΕΠΑ", "Άλλο"]
    slots = ["Πρωί (08:30 – 13:30)", "Απόγευμα (17:30 – 20:00)", "Οποιαδήποτε ώρα"]
    o = "".join("<option>%s</option>" % x for x in opts)
    s = "".join("<option>%s</option>" % x for x in slots)
    return f"""<form id="cb-form" action="send.php" method="post" novalidate class="cb-form">
<p class="cb-form__lede">Συμπληρώστε τα στοιχεία σας και θα επικοινωνήσουμε μαζί σας την ίδια εργάσιμη ημέρα.</p>
<div class="cb-form__grid">
<label class="cb-field"><span class="cb-field__label">Ονοματεπώνυμο <em>*</em></span>
<input name="name" type="text" autocomplete="name" required aria-describedby="err-name">
<span class="cb-field__err" id="err-name" data-error-for="name"></span></label>
<label class="cb-field"><span class="cb-field__label">Τηλέφωνο <em>*</em></span>
<input name="phone" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="err-phone" placeholder="π.χ. 6944141912">
<span class="cb-field__err" id="err-phone" data-error-for="phone"></span></label>
</div>
<div class="cb-form__grid">
<label class="cb-field"><span class="cb-field__label">Email <span class="cb-field__opt">(προαιρετικό)</span></span>
<input name="email" type="email" autocomplete="email" aria-describedby="err-email">
<span class="cb-field__err" id="err-email" data-error-for="email"></span></label>
<label class="cb-field"><span class="cb-field__label">Προτίμηση ώρας</span>
<select name="slot">{s}</select></label>
</div>
<label class="cb-field"><span class="cb-field__label">Λόγος επίσκεψης</span>
<select name="reason">{o}</select></label>
<label class="cb-field"><span class="cb-field__label">Μήνυμα <span class="cb-field__opt">(προαιρετικό)</span></span>
<textarea name="message" rows="4" placeholder="Περιγράψτε σύντομα τι σας απασχολεί. Μην αναφέρετε ευαίσθητα στοιχεία που δεν είναι απαραίτητα."></textarea></label>
<label class="cb-consent"><input type="checkbox" name="consent" value="1" required aria-describedby="err-consent">
<span>Συναινώ στην επεξεργασία των στοιχείων μου αποκλειστικά για τον προγραμματισμό του ραντεβού, σύμφωνα με την <a href="politiki-aporritou.html">Πολιτική Απορρήτου</a>. <em>*</em></span></label>
<span class="cb-field__err" id="err-consent" data-error-for="consent"></span>
<div class="cb-hp" aria-hidden="true"><label>Μην συμπληρώσετε αυτό το πεδίο<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
<button type="submit" class="cb-btn cb-btn--dark"><span data-label>ΑΠΟΣΤΟΛΗ</span><span class="cb-btn__arrow">&#8594;</span></button>
<p id="cb-form-status" class="cb-form-status" role="status" aria-live="polite"></p>
<p class="cb-form__note">Η φόρμα αποτελεί <strong>αίτημα ραντεβού</strong> και όχι οριστική κράτηση· θα λάβετε επιβεβαίωση τηλεφωνικά.
Για επείγον περιστατικό (θωρακικός πόνος, δύσπνοια, λιποθυμία) καλέστε αμέσως <a href="tel:166">166</a> ή <a href="tel:112">112</a>.</p>
</form>"""
