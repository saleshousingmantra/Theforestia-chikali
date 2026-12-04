# -*- coding: utf-8 -*-
"""Search-targeted guides: 2/3 BHK by area, flats by budget and flats by area (scheduled release, see blog_schedule.json).
Modelled on the Ceratec pseo approach, with the same rules:
  * only the home types The Forestia really sells (2 BHK and 3 BHK) get pages
  * every number is either the developer's cost sheet / unit plans or the developer's location chart
  * no invented facts about a place: where the chart is silent we say so and give a Google Maps link to check
  * every page carries place-specific copy so the pages are not templated duplicates.
"""
import content as C
from content import g, CTA, maps, inr

D = {}
for _cat, _rows in C.DISTANCES:
    for _n, _d in _rows:
        D[_n] = _d

RERA = C.RERA_NO
U = C.UNITS


def ml(name, q=None):
    return f'<a href="{maps(q or name + " Pune")}" target="_blank" rel="noopener">{name}</a>'


def lakh(n):
    return f"{n / 100000:.2f}"


COSTS = {  # sq ft -> cost sheet total value
    "741": C.COST[0][2], "744": C.COST[1][2], "779": C.COST[2][2], "904": C.COST[3][2],
}
MIN2, MIN3 = COSTS["741"], COSTS["904"]

SRC = ('<p><strong>About the numbers:</strong> distances come from the location chart in the developer\'s brochure and are approximate, '
       'measured from the project. Prices are the total values on the developer\'s cost sheet. Place names link to Google Maps so you can test the route at your own hour.</p>')

# ---------------------------------------------------------------- places
P = {
 "chikhali": dict(
    name="Chikhali", hub="Chikhali, Pune",
    daily=f"The Forestia is on Dehu-Alandi Road in Chikhali itself, so for a buyer already living or working here nothing on the chart is a long way off. The bus stand is listed at about {D['Bus stand']} km and the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km. Sterling School is listed at about {D['Sterling School']} km and DMart in Moshi at about {D['DMart, Moshi']} km.",
    steps=["Open the project on Maps and set your office or your children's school as the destination.", "Check the stretch to the Pune-Nashik Highway at your own leaving time, because that is where most trips join a bigger road.", "Walk or drive the last stretch to the site to judge the approach road yourself."],
 ),
 "moshi": dict(
    name="Moshi", hub="Moshi, Pune",
    intro=f"Moshi is one of the places buyers search from when they look at The Forestia in Chikhali. The developer's location chart lists exactly one Moshi landmark, DMart, Moshi, at about {D['DMart, Moshi']} km from the project. It is the nearest shopping entry on the whole chart, ahead of PVR Cinema in Pimpri at about {D['PVR Cinema, Pimpri']} km. The chart says nothing else about Moshi, so this page does not either: it shows how the project connects to the Moshi landmark and to the work and school entries the chart does give.",
    daily=f"If you live in Moshi today, the useful chart entries are the DMart at about {D['DMart, Moshi']} km, Bhosari MIDC and Talawade IT Park at about {D['Bhosari MIDC']} km each and the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km. Sterling School is listed at about {D['Sterling School']} km. The brochure gives no Moshi to project route, so that is the one distance you should measure yourself.",
    steps=[f"Search {'DMart Moshi'} and The Forestia on Maps and read the route and the time for your own leaving hour.", "Repeat the check on a weekday morning and on a Saturday evening, because Moshi trips behave differently at those two times.", "Add your office as a stop and see whether the Pune-Nashik Highway or an inner road is faster for you."],
    asks=["Ask the relationship manager how buyers from Moshi usually reach the site and which road they use.", "Ask which Moshi shops or services the sales team considers the everyday ones, and check them on the map."],
 ),
 "talawade": dict(
    name="Talawade", hub="Talawade, Pune",
    intro=f"Talawade is known to buyers mainly for Talawade IT Park, and that is the Talawade entry on the developer's chart for The Forestia: about {D['Talawade IT Park']} km from the project, level with Bhosari MIDC at about {D['Bhosari MIDC']} km. For anyone working in the park this is the number that matters. The chart gives no other Talawade landmark, so this page leaves out anything it cannot source and points you to the map instead.",
    daily=f"For a Talawade IT Park job the chart gives about {D['Talawade IT Park']} km, which on paper is the same as the Bhosari MIDC distance. Alandi Markal MIDC is listed at about {D['Alandi Markal MIDC']} km and Pimpri MIDC at about {D['Pimpri MIDC']} km. Real commute time depends on the road and the hour, and the brochure does not give a time, so test the route on the days you would actually travel.",
    steps=["Set Talawade IT Park as the destination and your shift start time as the arrival time.", "Check the return trip too, since evening traffic out of an office cluster is usually the slower leg.", "Look at the route on a rainy day by changing the date in Maps, if your work needs you in every week."],
    asks=["Ask whether the project has many buyers who work in Talawade IT Park, and whether they can introduce a resident after possession.", "Ask about the shuttle or pick-up options the sales team knows of for IT park staff, and verify them yourself."],
 ),
 "bhosari": dict(
    name="Bhosari", hub="Bhosari, Pune",
    intro=f"Bhosari is on the chart through Bhosari MIDC, at about {D['Bhosari MIDC']} km from The Forestia. That puts it at the same listed distance as Talawade IT Park and just under Alandi Markal MIDC at about {D['Alandi Markal MIDC']} km. Bhosari buyers are usually weighing a short trip to a factory or office against the extra space a new launch offers, so this page keeps to those two sides: the work distance on the chart and the homes on the cost sheet.",
    daily=f"Bhosari MIDC is listed at about {D['Bhosari MIDC']} km, Pimpri MIDC at about {D['Pimpri MIDC']} km and Chinchwad MIDC at about {D['Chinchwad MIDC']} km. Chakan MIDC is listed at about {D['Chakan MIDC']} km. A buyer whose shift pattern covers several of these areas can compare them in one place, but the brochure does not give travel times, so measure the ones you will use.",
    steps=["Search Bhosari MIDC and set The Forestia as the other end, then read the time for your own shift hours.", "Do the same for any second industrial area you may work in, such as Chakan or Pimpri.", "Look at how the route is used by heavy vehicles at your hour, because MIDC roads can slow down at shift changes."],
    asks=["Ask the relationship manager whether any Bhosari MIDC employers have buyers in the project, then verify on your own.", "Ask for the possession date in writing, because a Bhosari shift worker cannot commute from a flat that is not ready."],
 ),
 "pimpri-chinchwad": dict(
    name="Pimpri Chinchwad", hub="Pimpri Chinchwad",
    intro=f"Pimpri Chinchwad has more entries on the developer's chart than any other area: the metro station at Pimpri at about {D['Metro station, Pimpri']} km, Pimpri MIDC at about {D['Pimpri MIDC']} km, Chinchwad MIDC at about {D['Chinchwad MIDC']} km, PVR Cinema in Pimpri at about {D['PVR Cinema, Pimpri']} km, Central Mall at about {D['Central Mall, Pimpri']} km, Big Cinema in Chinchwad at about {D['Big Cinema, Chinchwad']} km and YCM Hospital at about {D['YCM Hospital']} km. The Forestia is in Chikhali, at the edge of this urban area, and the chart is the developer's way of saying how much of it is within reach.",
    daily=f"From a Pimpri Chinchwad address the project is a move outward, not across town. The chart puts the Pimpri metro station at about {D['Metro station, Pimpri']} km, PVR Cinema at about {D['PVR Cinema, Pimpri']} km and YCM Hospital at about {D['YCM Hospital']} km. Pimpri MIDC is about {D['Pimpri MIDC']} km and Chinchwad MIDC about {D['Chinchwad MIDC']} km. If your job or family stays in Pimpri Chinchwad, those are the figures to test first.",
    steps=["Check the route to your current Pimpri or Chinchwad address at your own hours.", "Check the Pimpri metro station and see whether you would drive to it or use a feeder.", "Compare the cinema, mall and hospital entries you actually use, not all of them."],
    asks=["Ask the relationship manager about the nearest way to reach the metro from the project and verify it yourself.", "Ask which schools in the chart buyers from Pimpri Chinchwad tend to pick, and check their admission rules."],
 ),
 "pune": dict(
    name="Pune", hub="Pune",
    intro=f"Buyers searching for flats in Pune are often looking at a whole city, while The Forestia is in one corner of it: Chikhali, on Dehu-Alandi Road in the north-west of the Pune region. The developer's chart helps put the project on the city map with a few long-distance entries: the Pune-Mumbai Highway at about {D['Pune-Mumbai Highway']} km, the Pune-Mumbai Expressway at about {D['Pune-Mumbai Expressway']} km, the airport at about {D['Airport']} km and Hinjewadi IT Park at about {D['Hinjewadi IT Park']} km.",
    daily=f"For a buyer from elsewhere in Pune, the chart's long-distance entries are the Pune-Mumbai Highway at about {D['Pune-Mumbai Highway']} km, the Pune-Mumbai Expressway at about {D['Pune-Mumbai Expressway']} km, the airport at about {D['Airport']} km and Hinjewadi IT Park at about {D['Hinjewadi IT Park']} km. Spine Road is listed at about {D['Spine Road']} km and the proposed 90 m ring road at about {D['Proposed 90 m ring road']} km. The brochure says nothing about the rest of Pune, so check any other part of the city yourself.",
    steps=["Set your current area or workplace as the start and The Forestia as the end, at your own leaving hour.", "Check the airport and Hinjewadi routes if you travel or work in those directions.", "Compare the result with a project closer to your workplace before you decide that Chikhali is the right side of the city."],
    asks=["Ask the relationship manager which parts of Pune buyers at the project are coming from, then judge whether your route resembles theirs.", "Ask for the status of the proposed ring road in writing, because the chart calls it proposed, not built."],
 ),
}

# ---------------------------------------------------------------- home-type blocks
def plan_rows(kind):
    rows = ""
    for key in ("741", "744", "779") if kind == "2 BHK" else ("904",):
        u = U[key]
        rows += f"<tr><td>{u['total'][1]:.0f} sq ft</td><td>{u['flat'][1]:.0f} sq ft</td><td>{inr(COSTS[key])}</td></tr>"
    return rows


def room_list(key):
    u = U[key]
    r = {n: d for n, d, _ in u["rooms"]}
    return u, r


def type_block(kind, place):
    if kind == "2 BHK":
        u741, r741 = room_list("741")
        u779, r779 = room_list("779")
        return f"""
<h2 id="homes">The 2 BHK plans at The Forestia</h2>
<p>The Forestia offers three 2 BHK plans, with total carpet areas of 741, 744 and 779 sq ft. Total carpet area includes the sit-out and the dry balcony, and the RERA flat carpet is smaller. The developer's cost sheet gives the total value of two of them, and lists the 779 sq ft home separately (see the note below the table).</p>
<table class="tbl"><thead><tr><th>Total carpet area</th><th>RERA flat carpet</th><th>Cost sheet total</th></tr></thead><tbody>{plan_rows(kind)}</tbody></table>
<p>Note: the cost sheet labels the 779 sq ft home 3 BHK, while its plan shows two bedrooms. Ask the relationship manager to confirm the home type in writing.</p>
<h2 id="rooms">Rooms in the 741 sq ft plan</h2>
<p>The 741 sq ft plan has a living room of {r741['Living']}, a kitchen of {r741['Kitchen']}, two bedrooms of {r741['Bedroom']} and {r741['Bedroom 1']}, two toilets, a sit-out of {r741['Sit-out']} and a dry balcony. The 779 sq ft plan is larger mainly in the bedroom ({r779['Bedroom']}) and the kitchen ({r779['Kitchen']}). See the <a href="/blog/floor-plans/">floor plan guides</a> for each plan.</p>
<h2 id="suits">Who a 2 BHK suits</h2>
<p>A 2 BHK of this size usually suits a couple, a small family or a buyer who wants a spare room for work or a parent. Because the bedrooms are close in size, check which one you will use as the main room.</p>"""
    u, r = room_list("904")
    return f"""
<h2 id="homes">The 3 BHK at The Forestia</h2>
<p>The Forestia offers a 3 BHK plan with a total carpet area of {u['total'][1]:.0f} sq ft, of which {u['flat'][1]:.0f} sq ft is the RERA flat carpet. The developer's cost sheet gives its total value as {inr(COSTS['904'])}.</p>
<table class="tbl"><thead><tr><th>Total carpet area</th><th>RERA flat carpet</th><th>Cost sheet total</th></tr></thead><tbody>{plan_rows(kind)}</tbody></table>
<h2 id="rooms">Rooms in the 904 sq ft plan</h2>
<p>The plan has a living room of {r['Living']}, a dining area of {r['Dining']}, a kitchen of {r['Kitchen']}, three bedrooms of {r['Bedroom 1']}, {r['Bedroom 2']} and {r['Bedroom (third)']}, three toilets, a sit-out of {r['Sit-out']} and a dry balcony. The kitchen is a little smaller than in the 2 BHK plans, so check it if you cook a lot. See the <a href="/blog/the-forestia/3-bhk-flats-in-chikhali-pune/">3 BHK guide</a> for the full plan.</p>
<h2 id="suits">Who a 3 BHK suits</h2>
<p>A 3 BHK of this size usually suits a family with children, a joint household or a buyer who wants a dedicated study. The extra area goes into a third bedroom and toilet, not into a bigger living room.</p>"""


def chart_table(keys):
    rows = ""
    for k, kind in keys:
        rows += f"<tr><td>{ml(k)}</td><td>{kind}</td><td>{D[k]} km</td></tr>"
    return f'<table class="tbl"><thead><tr><th>Place</th><th>Type</th><th>Approx. distance from the project</th></tr></thead><tbody>{rows}</tbody></table>'


CHART = {
 "moshi": [("DMart, Moshi", "Shopping"), ("Pune-Nashik Highway", "Road"), ("Bhosari MIDC", "Industry"), ("Talawade IT Park", "Industry"), ("Sterling School", "School")],
 "talawade": [("Talawade IT Park", "IT park"), ("Bhosari MIDC", "Industry"), ("Alandi Markal MIDC", "Industry"), ("Pimpri MIDC", "Industry"), ("Pune-Nashik Highway", "Road")],
 "bhosari": [("Bhosari MIDC", "Industry"), ("Talawade IT Park", "IT park"), ("Alandi Markal MIDC", "Industry"), ("Chakan MIDC", "Industry"), ("Chinchwad MIDC", "Industry")],
 "pimpri-chinchwad": [("Metro station, Pimpri", "Transport"), ("PVR Cinema, Pimpri", "Cinema"), ("Central Mall, Pimpri", "Mall"), ("Big Cinema, Chinchwad", "Cinema"), ("YCM Hospital", "Hospital"), ("Pimpri MIDC", "Industry"), ("Chinchwad MIDC", "Industry")],
 "pune": [("Pune-Mumbai Highway", "Road"), ("Pune-Mumbai Expressway", "Road"), ("Airport", "Transport"), ("Hinjewadi IT Park", "IT park"), ("Spine Road", "Road"), ("Proposed 90 m ring road", "Road (proposed)")],
 "chikhali": [("Bus stand", "Transport"), ("Pune-Nashik Highway", "Road"), ("Sterling School", "School"), ("DMart, Moshi", "Shopping"), ("Bhosari MIDC", "Industry"), ("Talawade IT Park", "Industry")],
}


def steps_ol(key):
    return "<ol>" + "".join(f"<li>{s}</li>" for s in P[key]["steps"]) + "</ol>"


def asks_ul(key):
    a = P[key].get("asks", [])
    return "<ul>" + "".join(f"<li>{s}</li>" for s in a) + "</ul>" if a else ""


# ================================================================== 1. BHK BY AREA (10)
BH = [("moshi", "Moshi"), ("talawade", "Talawade"), ("bhosari", "Bhosari"), ("pimpri-chinchwad", "Pimpri Chinchwad"), ("pune", "Pune")]
BHK_NOTE = {
 "2 BHK": "A 2 BHK is the entry home type at The Forestia, so for many buyers it is the first thing to price.",
 "3 BHK": "A 3 BHK is the larger home at The Forestia, so it is the one to check first if you need three bedrooms.",
}

for kind, lowest in (("2 BHK", MIN2), ("3 BHK", MIN3)):
    ks = kind.lower().replace(" ", "-")
    for key, nm in BH:
        p = P[key]
        slug = f"{ks}-flats-in-{key}"
        title = f"{kind} Flats in {nm}, Pune from ₹{lakh(lowest)} Lakh" if key != "pimpri-chinchwad" else f"{kind} Flats in Pimpri Chinchwad from ₹{lakh(lowest)} Lakh"
        if key == "pune":
            title = f"{kind} Flats in Pune from ₹{lakh(lowest)} Lakh: The Forestia"
        desc = (f"{kind} flats for buyers in {nm}: The Forestia in Chikhali, with plans, cost sheet totals and chart distances to {nm} landmarks.")
        tk = [f"The Forestia's {kind} homes start at {inr(lowest)} on the developer's cost sheet.",
              p["daily"].split(". ")[0] + ".",
              "Every distance is the developer's approximate chart figure, measured from the project.",
              "Test the route from your own address at your own hour before you decide."]
        body = f"""
<h2 id="why">{kind} flats for buyers in {nm}</h2>
<p>{BHK_NOTE[kind]} This page is for buyers who search for {kind} flats in {nm} and want to see how The Forestia, in Chikhali on Dehu-Alandi Road, relates to where they live or work. The project is a RERA-registered development ({RERA}) by {C.DEV}. It is not inside {nm} itself.</p>
{type_block(kind, key)}
<h2 id="from">From {nm}: what the chart says</h2>
<p>{p['daily']}</p>
{chart_table(CHART[key])}
<h2 id="map">Check it on the map</h2>
{steps_ol(key)}
<h2 id="ask">Questions to put to the sales team</h2>
{asks_ul(key)}
<ul>
<li>Ask for the cost sheet in writing, with what is added to the total value: GST, stamp duty, parking and maintenance deposit.</li>
<li>Ask for the possession date, because the brochure does not state one.</li>
<li>Verify RERA {RERA} on the MahaRERA website before you pay any token.</li>
</ul>
<p>Related reading: <a href="/blog/the-forestia/{ks}-flats-in-chikhali-pune/">{kind} flats in Chikhali</a>, <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK vs 3 BHK</a> and <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">the price and cost sheet</a>.</p>
""" + SRC + CTA
        g(slug, "bhk", title, desc, tk, body)

# ================================================================== 2. BUDGET (10)
BUD = {
 65: dict(label="₹65 Lakh", n=6500000),
 70: dict(label="₹70 Lakh", n=7000000),
 80: dict(label="₹80 Lakh", n=8000000),
 100: dict(label="₹1 Crore", n=10000000),
}


def fits(limit):
    out = []
    for key in ("741", "744", "779", "904"):
        if COSTS[key] <= limit:
            out.append(key)
    return out


def budget_who(b):
    r741 = {n: d for n, d, _ in U["741"]["rooms"]}
    r779 = {n: d for n, d, _ in U["779"]["rooms"]}
    r904 = {n: d for n, d, _ in U["904"]["rooms"]}
    if b == 65:
        return f"""<h2 id="who">What a ₹65 lakh budget buys</h2>
<p>At this ceiling the choice is between the 741 sq ft and 744 sq ft plans. They share a kitchen of {r741['Kitchen']} and two bedrooms of {r741['Bedroom']} and {r741['Bedroom 1']}, and differ by about three sq ft of total carpet area, mostly in the living room and the sit-out. Two toilets, a dining area of {r741['Dining']} and a dry balcony come with both. If the plan matters to you more than the floor, compare the two side by side in the <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK floor plan guide</a>.</p>"""
    if b == 70:
        return f"""<h2 id="who">What a ₹70 lakh budget adds</h2>
<p>Raising the ceiling to ₹70 lakh brings in the 779 sq ft plan, which has the largest sit-out of the 2 BHK plans at {U['779']['sit'][1]:.0f} sq ft, a kitchen of {r779['Kitchen']} and a larger bedroom of {r779['Bedroom']}. Its RERA flat carpet is {U['779']['flat'][1]:.0f} sq ft against {U['741']['flat'][1]:.0f} sq ft for the 741 plan. Because the cost sheet calls this home 3 BHK while its plan has two bedrooms, treat the home type as unconfirmed until the sales team puts it in writing. Read the <a href="/blog/floor-plans/779-sq-ft-2-bhk-flat-in-chikhali/">779 sq ft plan guide</a> before you rely on it.</p>"""
    if b == 80:
        return f"""<h2 id="who">What a ₹80 lakh budget adds</h2>
<p>At ₹80 lakh the 904 sq ft 3 BHK comes into reach. Its plan has a living room of {r904['Living']}, three bedrooms of {r904['Bedroom 1']}, {r904['Bedroom 2']} and {r904['Bedroom (third)']}, and three toilets, with a RERA flat carpet of {U['904']['flat'][1]:.0f} sq ft. A buyer who needs a third bedroom for children, parents or a study is choosing this plan, and the price gap to the 2 BHK plans on the cost sheet is the cost of that bedroom. See the <a href="/blog/floor-plans/904-sq-ft-3-bhk-flat-in-chikhali/">904 sq ft plan guide</a>.</p>"""
    return ""


def budget_block(b):
    lim = BUD[b]["n"]
    ks = fits(lim)
    rows = "".join(f"<tr><td>{U[k]['kind'] if k != '779' else '2 BHK plan (cost sheet says 3 BHK)'}</td><td>{U[k]['total'][1]:.0f} sq ft</td><td>{inr(COSTS[k])}</td><td>₹{lakh(COSTS[k])} lakh</td></tr>" for k in ks)
    top = max(COSTS[k] for k in ks)
    head = lim - top
    kinds = []
    if any(k in ks for k in ("741", "744", "779")):
        kinds.append("2 BHK")
    if "904" in ks:
        kinds.append("3 BHK")
    if b == 65:
        story = f"Only the two smaller 2 BHK plans fit: 741 sq ft at {inr(COSTS['741'])} and 744 sq ft at {inr(COSTS['744'])}. The dearer of the two leaves {inr(head)} below ₹65 lakh (our arithmetic), so a budget of ₹65 lakh is tight if anything is added to the total value."
    elif b == 70:
        story = f"Three plans fit: the two smaller 2 BHK plans and the 779 sq ft home at {inr(COSTS['779'])}. That last one leaves {inr(head)} below ₹70 lakh (our arithmetic). The cost sheet labels it 3 BHK, but its plan shows two bedrooms, so ask the relationship manager to confirm the home type."
    elif b == 80:
        story = f"All four homes fit, including the 904 sq ft 3 BHK at {inr(COSTS['904'])}. That leaves only {inr(head)} below ₹80 lakh (our arithmetic), so the 3 BHK is within a ₹80 lakh budget only if the all-in cost stays close to the cost sheet total."
    else:
        story = f"All four homes fit, and the 904 sq ft 3 BHK at {inr(COSTS['904'])} leaves {inr(head)} below ₹1 crore (our arithmetic). That gap is the room you have for taxes, registration, parking and the interior."
    tbl = f'<table class="tbl"><thead><tr><th>Home</th><th>Total carpet</th><th>Cost sheet total</th><th>In lakh</th></tr></thead><tbody>{rows}</tbody></table>'
    return story, tbl, kinds


def _pv65(key, nm):
    return f'<h2 id="place">From {nm}</h2><p>{P[key]["daily"]}</p>'


def _pv70(key, nm):
    return f'<h2 id="chart">{nm}: the chart entries</h2>' + chart_table(CHART[key])


def _pv80(key, nm):
    return f'<h2 id="map">Check {nm} on the map</h2>' + steps_ol(key) + asks_ul(key)


def _pv_all(key, nm):
    return _pv65(key, nm) + _pv70(key, nm) + _pv80(key, nm)


PLACE_VARIANT = {65: _pv_all, 70: _pv_all, 80: _pv_all}

BP = [("chikhali", "Chikhali, Pune"), ("pimpri-chinchwad", "Pimpri Chinchwad"), ("pune", "Pune")]
BPLACE_TITLE = {"chikhali": "Chikhali, Pune", "pimpri-chinchwad": "Pimpri Chinchwad", "pune": "Pune"}
for b in (65, 70, 80):
    for key, nm in BP:
        slug = f"flats-under-{b}-lakh-in-{key}"
        story, tbl, kinds = budget_block(b)
        what = " and ".join(kinds)
        title = f"Flats Under ₹{b} Lakh in {BPLACE_TITLE[key]}: {what} Options"
        if len(title) > 60:
            title = f"Flats Under ₹{b} Lakh in {BPLACE_TITLE[key]}: The Forestia"
        desc = f"Flats under ₹{b} lakh for buyers in {nm}: which homes at The Forestia in Chikhali fit, with cost sheet totals, plans and what to check."
        p = P[key]
        tk = [story.split(". ")[0] + ".", f"Prices are the total values on the developer's cost sheet, not all-in figures.", p["daily"].split(". ")[0] + ".", "Ask what is added on top of the total value before you call it within budget."]
        body = f"""
<h2 id="fit">What fits under ₹{b} lakh</h2>
<p>This page is for buyers searching for flats under ₹{b} lakh in {nm}. The only project covered is The Forestia, in Chikhali on Dehu-Alandi Road, RERA {RERA}. The developer's cost sheet gives a total value for each home, and the table shows which ones come in under ₹{b} lakh.</p>
{tbl}
<p>{story}</p>
<h2 id="addons">Read the total value carefully</h2>
<p>The cost sheet total is the developer's total value for the home. Ask whether GST, stamp duty, registration, parking, the maintenance deposit and club charges are inside it or on top, and compare the all-in figure, not the headline value, with your ₹{b} lakh ceiling. See <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a flat cost sheet</a>.</p>
{budget_who(b)}
{PLACE_VARIANT[b](key, nm)}
<h2 id="next">Next steps</h2>
<p>Ask for the cost sheet, the payment schedule and the possession date in writing, and verify RERA {RERA} on the MahaRERA website. The <a href="/blog/calculators/">EMI calculator</a> and the <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet</a> page help with the rest.</p>
""" + SRC + CTA
        g(slug, "budget", title, desc, tk, body)

# one crore, Pune
story, tbl, kinds = budget_block(100)
g("flats-under-1-crore-in-pune", "budget",
  "Flats Under ₹1 Crore in Pune: 2 and 3 BHK Options",
  "Flats under 1 crore for buyers in Pune: the 2 and 3 BHK homes at The Forestia in Chikhali, with cost sheet totals, distances and what to check.",
  [story.split(". ")[0] + ".", "Every home at The Forestia is under ₹1 crore on the developer's cost sheet.", "Prices are total values on the cost sheet, not all-in figures.", "Ask for the all-in cost and the possession date in writing."],
  f"""
<h2 id="fit">What fits under ₹1 crore</h2>
<p>This page is for buyers searching for flats under ₹1 crore in Pune. The only project covered is The Forestia, in Chikhali on Dehu-Alandi Road, RERA {RERA}. Every home on the developer's cost sheet comes in under ₹1 crore.</p>
{tbl}
<p>{story}</p>
<h2 id="choose">Choosing between the homes</h2>
<p>With every home under the ceiling, the decision is about space and use, not price alone. The three 2 BHK plans suit couples and small families; the 3 BHK suits a household that needs a third bedroom. Read <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK vs 3 BHK</a> before you pick.</p>
<h2 id="place">From elsewhere in Pune</h2>
<p>{P['pune']['daily']}</p>
{chart_table(CHART['pune'])}
<h2 id="map">Check it on the map</h2>
{steps_ol('pune')}
<h2 id="spend">Using the headroom</h2>
<p>Because the cost sheet total leaves room under ₹1 crore, a buyer can decide how to use it: registration and taxes, parking, interiors, or a smaller loan. Ask the relationship manager to itemise every addition to the total value, and ask for the payment schedule. See <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet</a>.</p>
""" + SRC + CTA)

# ================================================================== 3. FLATS BY AREA (5)
AREA_NOTE = {
 "moshi": "If you live in Moshi and are tired of looking only at what is already around you, the chart gives you one concrete reference, the DMart, and a clean set of distances to work and school.",
 "talawade": "If you work in Talawade IT Park, the useful question is not whether a flat is near the park but whether the daily trip is manageable, and only a test on the map answers that.",
 "bhosari": "If you work in Bhosari MIDC, the question is how the trip behaves at shift change, which the brochure cannot tell you.",
 "pimpri-chinchwad": "If you are already in Pimpri Chinchwad, this is a move to the edge of the same urban area, so most of what you use today stays within a few kilometres on the chart.",
 "pune": "If you are looking across Pune, the main trade-off is distance to the city centre against the space and amenities of a new launch.",
}
for key, nm in BH:
    p = P[key]
    slug = f"flats-in-{key}-near-chikhali"
    if key == "pune":
        title = "Flats in Pune with 2 and 3 BHK Homes: The Forestia"
        slug = "flats-in-pune-2-and-3-bhk-the-forestia"
    elif key == "pimpri-chinchwad":
        title = "Flats in Pimpri Chinchwad: 2 and 3 BHK Near Chikhali"
    else:
        title = f"Flats in {nm}, Pune: 2 and 3 BHK Near Chikhali"
    desc = f"Flats in {nm}: how The Forestia in Chikhali connects to {nm} on the chart, with 2 and 3 BHK plans and cost sheet totals."
    tk = [p["intro"].split(". ")[0] + ".", f"The Forestia has 2 BHK homes from {inr(MIN2)} and a 3 BHK at {inr(MIN3)} on the cost sheet.", "The chart is silent on anything it does not list, so verify the rest on the map.", "Ask for the possession date in writing."]
    body = f"""
<h2 id="intro">Flats in {nm} and The Forestia</h2>
<p>{p['intro']}</p>
<p>{AREA_NOTE[key]}</p>
<h2 id="chart">What the developer's chart lists</h2>
{chart_table(CHART[key])}
<h2 id="homes">What The Forestia offers</h2>
<p>The Forestia has 2 BHK homes of 741 and 744 sq ft total carpet area, priced on the cost sheet at {inr(COSTS['741'])} and {inr(COSTS['744'])}, a third 2 BHK plan of 779 sq ft, and a 904 sq ft 3 BHK at {inr(COSTS['904'])}. All of them include a sit-out and a dry balcony in the total carpet area. For each home type see <a href="/blog/home-types-by-area/2-bhk-flats-in-{key}/">2 BHK flats in {nm}</a> and <a href="/blog/home-types-by-area/3-bhk-flats-in-{key}/">3 BHK flats in {nm}</a>.</p>
<h2 id="map">Check it on the map</h2>
{steps_ol(key)}
<h2 id="ask">Questions to put to the sales team</h2>
{asks_ul(key)}
<ul>
<li>Ask for the possession date, because the brochure does not state one.</li>
<li>Ask for the cost sheet in writing and what sits on top of the total value.</li>
<li>Verify RERA {RERA} on the MahaRERA website before you pay any token.</li>
</ul>
""" + SRC + CTA
    g(slug, "area", title, desc, tk, body)
