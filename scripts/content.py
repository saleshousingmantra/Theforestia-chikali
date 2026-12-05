# -*- coding: utf-8 -*-
"""All facts and shared structures for The Forestia, Chikhali (Dehu-Alandi Road), Pune.

Facts come only from the project's coffee-table brochure ("Coffeetable Dec - The Forestia") shared by the sales team:
project summary, amenity lists, unit plans (room sizes and areas), retail layout, location chart and the developer pages.
Prices (total package per home) and the RERA number come from the developer's cost sheet; the brochure has no possession date or map coordinates (TODOs, see README); nothing is invented."""
from urllib.parse import quote_plus
import datetime as _dt, glob as _glob, hashlib as _hl, os as _os


def _ver():
    """Cache-busting version: a hash of the CSS and JS sources, so ?v= changes only when those files change."""
    base = _os.path.join(_os.path.dirname(__file__), "src")
    h = _hl.md5()
    for f in sorted(_glob.glob(base + "/css/*.css") + _glob.glob(base + "/js/*.js")):
        h.update(open(f, "rb").read())
    return h.hexdigest()[:8]


DOMAIN = "https://theforestia.com"
NAME = "The Forestia Chikhali"
BRAND = "The Forestia Chikhali"
SHORT = "The Forestia Chikhali"
DEV = "Splendid Prestige Pro LLP"
DEV_SHORT = "Splendid Prestige Pro LLP"
DEV_URL = ""
VER = _ver()
TODAY = _dt.date.today().isoformat()
PHONE = "7719069911"
RM_NAME = "Sagar Hunde"
RM_PHONE_DISPLAY = "77190 69911"
RERA_NO = "PM1260002602656"
# Cost sheet: (home type as labelled on the sheet, total carpet area sq ft, total package in rupees). Shown on the site: these three columns only.
COST = [("2 BHK", 741, 6420384), ("2 BHK", 744, 6446256), ("3 BHK", 779, 6748096), ("3 BHK", 904, 7826096)]


def inr(n):
    """Indian digit grouping: 6420384 -> 64,20,384"""
    s = str(int(n)); head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return "\u20b9" + ",".join(parts + [tail])

ADDRESS = "S. No. 741, near Santpeeth School, off Dehu-Alandi Road, Patil Nagar, Chikhali, Pune 411062"
MAPQ = "The Forestia Chikhali Pune"            # TODO: replace with the verified map pin when confirmed
MAPLINK = "https://www.google.com/maps/search/?api=1&query=" + quote_plus("The Forestia Chikhali Pune")
GEO = None                                      # TODO: latitude and longitude of the project once confirmed


def maps(q):
    return "https://www.google.com/maps/search/?api=1&query=" + quote_plus(q)


# key, group, label, total-carpet text, flat-carpet-as-per-RERA text, area_lo, area_hi
CONFIGS = [
    ("2bhk", "2 BHK", "2 BHK", "741–779", "649–687", 741, 779),
    ("3bhk", "3 BHK", "3 BHK", "903–904", "814", 903, 904),
]
GROUPS = [
    {"g": "2 BHK", "range": "741–779 sq ft", "sub": "Carpet 741–779 sq ft", "keys": ["2bhk"], "beds": 2, "lo": 741, "hi": 779},
    {"g": "3 BHK", "range": "903–904 sq ft", "sub": "Carpet 903–904 sq ft", "keys": ["3bhk"], "beds": 3, "lo": 903, "hi": 904},
]

# Unit plans as printed in the brochure: (sq m, sq ft) for flat carpet (as per RERA), sit-out, dry balcony, total carpet; sale area at 40% loading.
UNITS = {
    "741": dict(file="unit-plan-2bhk-741-sqft", kind="2 BHK", flat=(60.31, 649.2), sit=(5.90, 63.5), dry=(2.63, 24.2), total=(68.84, 741.0), sale=1037.4,
                rooms=[("Living", "10'4\" × 14'6\"", "3.15 × 4.43 m"), ("Dining", "8'5\" × 6'3\"", "2.58 × 1.91 m"), ("Kitchen", "8'4\" × 9'8\"", "2.55 × 2.95 m"),
                       ("Bedroom", "10'0\" × 10'9\"", "3.05 × 3.27 m"), ("Bedroom 1", "10'6\" × 10'9\"", "3.20 × 3.27 m"), ("Toilet", "6'5\" × 4'0\"", "1.95 × 1.21 m"),
                       ("Toilet (second)", "4'0\" × 7'4\"", "1.21 × 2.24 m"), ("Sit-out", "10'4\" × 4'6\"", "3.15 × 1.36 m"), ("Dry balcony", "3'5\" × 8'3\"", "1.05 × 2.51 m")]),
    "744": dict(file="unit-plan-2bhk-744-sqft", kind="2 BHK", flat=(60.53, 651.5), sit=(5.97, 64.3), dry=(2.63, 24.2), total=(69.13, 744.1), sale=1041.8,
                rooms=[("Living", "10'6\" × 14'6\"", "3.20 × 4.43 m"), ("Dining", "8'5\" × 6'3\"", "2.58 × 1.91 m"), ("Kitchen", "8'4\" × 9'8\"", "2.55 × 2.95 m"),
                       ("Bedroom", "10'0\" × 10'9\"", "3.05 × 3.27 m"), ("Bedroom 1", "10'6\" × 10'9\"", "3.20 × 3.27 m"), ("Toilet", "6'5\" × 4'0\"", "1.95 × 1.21 m"),
                       ("Toilet (second)", "4'0\" × 7'4\"", "1.21 × 2.24 m"), ("Sit-out", "10'6\" × 4'6\"", "3.20 × 1.36 m"), ("Dry balcony", "3'5\" × 8'3\"", "1.05 × 2.51 m")]),
    "779": dict(file="unit-plan-2bhk-779-sqft", kind="2 BHK", flat=(63.79, 686.6), sit=(6.57, 70.7), dry=(1.98, 24.2), total=(72.34, 778.7), sale=1090.1,
                rooms=[("Living", "10'9\" × 14'6\"", "3.28 × 4.43 m"), ("Dining", "8'0\" × 6'3\"", "2.45 × 1.91 m"), ("Kitchen", "8'4\" × 10'3\"", "2.55 × 3.13 m"),
                       ("Bedroom 1", "10'0\" × 10'9\"", "3.05 × 3.27 m"), ("Bedroom", "12'11\" × 10'9\"", "3.93 × 3.27 m"), ("Toilet", "4'0\" × 6'7\"", "1.21 × 2.00 m"),
                       ("Toilet (second)", "7'7\" × 4'0\"", "2.30 × 1.21 m"), ("Sit-out", "10'9\" × 4'6\"", "3.28 × 1.36 m"), ("Dry balcony", "3'5\" × 6'2\"", "1.05 × 1.89 m")]),
    "904": dict(file="unit-plan-3bhk-904-sqft", kind="3 BHK", flat=(75.60, 813.8), sit=(6.72, 72.3), dry=(1.65, 24.2), total=(83.97, 903.9), sale=1265.4,
                rooms=[("Living", "10'3\" × 14'6\"", "3.13 × 4.43 m"), ("Dining", "8'5\" × 7'6\"", "2.58 × 2.28 m"), ("Kitchen", "8'0\" × 9'0\"", "2.45 × 2.75 m"),
                       ("Bedroom 1", "10'0\" × 10'6\"", "3.05 × 3.20 m"), ("Bedroom 2", "10'0\" × 10'0\"", "3.05 × 3.05 m"), ("Bedroom (third)", "10'5\" × 10'0\"", "3.18 × 3.05 m"),
                       ("Toilet (each of two)", "4'1\" × 7'1\"", "1.25 × 2.15 m"), ("Toilet (third)", "6'0\" × 4'1\"", "1.83 × 1.25 m"), ("Sit-out", "10'3\" × 4'6\"", "3.13 × 1.36 m"), ("Dry balcony", "4'11\" × 3'7\"", "1.50 × 1.10 m")]),
}

# Amenities exactly as listed in the brochure, grouped by us for readability
AMEN_GROUPS = [
    ("Sports and fitness", ["Swimming pool", "Open-air gym", "Indoor gym", "Yoga and meditation zone", "Acupressure walkway"]),
    ("Children", ["Children's play area", "Jungle-themed play zone", "Toddler play area (rooftop)"]),
    ("Clubhouse and community", ["Multipurpose hall / clubhouse", "Co-working space", "Library (rooftop)", "Waiting lounge", "Guest room", "Driver's room", "Wi-Fi zone"]),
    ("Gardens and leisure", ["Gazebo", "Gazebo seating (rooftop)", "Barbeque zone", "Aroma garden", "Decorative water body", "Stargazing deck (rooftop)", "Amphitheatre (rooftop)"]),
    ("Safety and security", ["24×7 security with CCTV surveillance", "Multi-tier security", "Video door phone", "Intercom facility", "Fire safety system"]),
    ("Utilities and sustainability", ["DG set for power backup", "EV charging points (chargeable)", "Piped PNG (Mahanagar Gas) connection", "Sewage treatment plant (STP)", "Solar water heating system", "Garbage disposal system", "DTH services"]),
    ("Arrival and finishing touches", ["Grand entrance", "Elegant entrance gate", "Welcome hook at the door"]),
]
AMENITIES = ["Swimming pool", "Open-air gym", "Indoor gym", "Yoga and meditation zone", "Children's play area", "Jungle-themed play zone", "Multipurpose hall / clubhouse", "Co-working space",
             "Rooftop stargazing deck", "Rooftop amphitheatre", "Rooftop library", "Gazebo and barbeque zone", "Aroma garden", "Decorative water body", "Acupressure walkway", "Guest room",
             "24×7 security with CCTV", "Video door phone", "EV charging points", "DG set for power backup", "Piped PNG connection", "Sewage treatment plant", "Solar water heating", "Fire safety system"]

# Distances as printed in the developer's location chart (km, approximate). Ambiguous labels on the chart are left out.
DISTANCES = [
    ("Transport", [("Bus stand", "0.5"), ("Pune-Nashik Highway", "1.6"), ("Spine Road", "6.2"), ("Proposed 90 m ring road", "8"), ("Metro station, Pimpri", "8.8"), ("Pune-Mumbai Highway", "12"), ("Pune-Mumbai Expressway", "19"), ("Airport", "23")]),
    ("Education", [("Sterling School", "4.5"), ("COEP", "5.1"), ("Sri Sri Ravishankar Vidya Mandir", "5.4"), ("Beacon High School", "6.3"), ("Sadhu Vaswani Inter School", "8.2"), ("D.Y. Patil Medical College", "9.6"), ("MIT", "10"), ("RJSPM", "11")]),
    ("Hospitals", [("Sainath Hospital", "7.8"), ("Accord Hospital", "8.6"), ("YCM Hospital", "9.9"), ("Dr. D.Y. Patil Hospital", "10"), ("Aditya Birla Memorial Hospital", "11")]),
    ("Malls and cinemas", [("DMart, Moshi", "4.1"), ("PVR Cinema, Pimpri", "5"), ("Spine Mall", "7.3"), ("Central Mall, Pimpri", "8"), ("City Pride", "8"), ("Big Cinema, Chinchwad", "9.4"), ("Elpro City Square", "10")]),
    ("Jobs and industry", [("Bhosari MIDC", "5"), ("Talawade IT Park", "5"), ("Alandi Markal MIDC", "6"), ("Pimpri MIDC", "6"), ("Chinchwad MIDC", "8"), ("Chakan MIDC", "9"), ("Hinjewadi IT Park", "20")]),
]

PLACES = [("Pune-Nashik Highway, Chikhali", "road"), ("Talawade IT Park", "briefcase"), ("Bhosari MIDC", "briefcase"), ("DMart Moshi", "pin"), ("Pimpri Chinchwad", "pin"), ("Pune-Mumbai Expressway", "road")]


def ppsf(*a):   # kept for the shared build code; there are no prices to divide
    return ""


FAQ = [
    ("Where is The Forestia located?",
     "The Forestia is on Dehu-Alandi Road in Chikhali, Pune. The site address printed in the brochure is " + ADDRESS + ".",
     "/blog/locality/living-in-chikhali-pune/", "Read about living in Chikhali."),
    ("Who is building The Forestia?",
     "The Forestia is a project by Splendid Prestige Pro LLP, with Housing Mantra named as strategic partner in the brochure.",
     "/blog/the-forestia/the-forestia-rera-details/", "See the developer and RERA page."),
    ("What home types does The Forestia offer?",
     "The Forestia offers 2 BHK and 3 BHK homes, plus retail shops. The total carpet area is 741 to 779 sq ft for the 2 BHK and 903 to 904 sq ft for the 3 BHK, which includes the sit-out and dry balcony. The flat carpet area as per RERA is 649 to 687 sq ft for the 2 BHK and 814 sq ft for the 3 BHK.",
     "/blog/the-forestia/the-forestia-floor-plans/", "See the home types and areas."),
    ("What is the price of a flat at The Forestia?",
     "On the developer's cost sheet the total package is " + inr(6420384) + " for the 741 sq ft 2 BHK, " + inr(6446256) + " for the 744 sq ft 2 BHK, " + inr(6748096) + " for the 779 sq ft 3 BHK and " + inr(7826096) + " for the 904 sq ft 3 BHK.",
     "/blog/the-forestia/the-forestia-price-and-cost-sheet/", "How to read the cost sheet."),
    ("What is the RERA number of The Forestia?",
     "The MahaRERA registration number is PM1260002602656. Verify it on the MahaRERA website before paying any token.",
     "/blog/the-forestia/the-forestia-rera-details/", "How to verify RERA."),
    ("How big is the project?",
     "The Forestia is described as a 2-acre development with 3 towers of 21 floors, 5 wings, 30+ amenities and retail shops. The retail layout shows 18 shops.",
     "/blog/the-forestia/the-forestia-overview/", "Read the project overview."),
    ("What amenities does The Forestia offer?",
     "The brochure lists 30+ amenities, including a swimming pool, indoor and open-air gyms, a jungle-themed play zone, a multipurpose hall or clubhouse, a co-working space, rooftop amenities (stargazing deck, amphitheatre, library and toddler play area), EV charging points, a sewage treatment plant and 24×7 security with CCTV.",
     "/blog/the-forestia/the-forestia-amenities/", "See the full amenity list."),
    ("When is possession?",
     "The brochure does not state a possession date. Check the date declared on the project's MahaRERA registration and ask for it in writing.",
     "/blog/buying-guides/new-launch-flat-buying-checklist/", "Read the buying checklist."),
    ("What is The Forestia Pune?",
     "The Forestia Pune, also searched as Splendid Prestige The Forestia or The Forestia Chikhali, is a residential project with 2 BHK and 3 BHK homes and retail shops on Dehu-Alandi Road, Chikhali, Pune, by Splendid Prestige Pro LLP.",
     "/blog/the-forestia/the-forestia-overview/", "Read the project overview."),
    ("What is near The Forestia?",
     "The developer's location chart lists the bus stand at about 500 m, the Pune-Nashik Highway at about 1.6 km, DMart Moshi at about 4.1 km, Bhosari MIDC and Talawade IT Park at about 5 km each, and Sterling School at about 4.5 km. These are approximate figures from the developer.",
     "/blog/locality/getting-around-chikhali/", "See distances by category."),
]


def g(slug, cat, title, desc, takeaways, body):
    GUIDES.append(dict(slug=slug, cat=cat, title=title, desc=desc, takeaways=takeaways, body=body))


GUIDES = []
CTA = '<p class="soft-cta">Want the current cost sheet and brochure for The Forestia Chikhali? <a href="/#contact">Send an enquiry</a> or use the Call and WhatsApp buttons on this page.</p>'

CATS = {
    "project": ("the-forestia", "Project pages", "Overview, price and cost sheet, floor plans, RERA details, amenities, 2 BHK, 3 BHK and retail shops at The Forestia, Chikhali."),
    "locality": ("locality", "Locality guides", "Living, commute, schools, hospitals and jobs around Chikhali, Pune, with distances from the developer's location chart."),
    "buying": ("buying-guides", "Buying guides", "Compare 2 BHK and 3 BHK, read a cost sheet and use a new-launch checklist before you book."),
    "plans": ("floor-plans", "Floor plans", "Unit plans, room sizes and carpet-area breakdowns for every home type at The Forestia, Chikhali."),
    "amen": ("amenity-guides", "Amenity guides", "Pool, gyms, rooftop amenities, play zones and utilities at The Forestia, Chikhali, with what to ask about each."),
    "tool": ("calculators", "Calculators", "Home loan EMI and total flat cost calculators for buyers at The Forestia, Chikhali, with illustrative figures only."),
    "bhk": ("home-types-by-area", "2 and 3 BHK by area", "2 BHK and 3 BHK flats for buyers in Moshi, Talawade, Bhosari, Pimpri Chinchwad and Pune, with The Forestia plans and cost sheet totals."),
    "budget": ("flats-by-budget", "Flats by budget", "Flats under 65 lakh, 70 lakh, 80 lakh and 1 crore for buyers in Chikhali, Pimpri Chinchwad and Pune, using the developer's cost sheet totals."),
    "area": ("flats-by-area", "Flats by area", "Flats in Moshi, Talawade, Bhosari, Pimpri Chinchwad and Pune: how The Forestia in Chikhali connects, per the developer's location chart."),
    "topic": ("chikhali-flat-guides", "Chikhali flat guides", "Flats near Talawade IT Park, Bhosari MIDC and Moshi, and an overview of flats in Chikhali, Pune."),
}

UNPUBLISHED = []
RELEASE_DATES = {}

import guides_project  # noqa: E402,F401
import guides_plans  # noqa: E402,F401
import guides_amen  # noqa: E402,F401
import guides_locality  # noqa: E402,F401
import guides_tools  # noqa: E402,F401
import guides_more_a  # noqa: E402,F401
import guides_more_b  # noqa: E402,F401
import guides_seo  # noqa: E402,F401
