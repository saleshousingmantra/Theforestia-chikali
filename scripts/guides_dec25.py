# -*- coding: utf-8 -*-
"""Two more guides (added 24 Dec 2026). Facts come only from content.py: the amenity list and the developer's location chart.
Everything else is a question to ask or a map link."""
import content as C
from content import g, CTA, maps

D = {}
for _cat, _rows in C.DISTANCES:
    for _n, _d in _rows:
        D[_n] = _d


def ml(name, q=None):
    return f'<a href="{maps(q or name + " Pune")}" target="_blank" rel="noopener">{name}</a>'


g("the-forestia-for-senior-citizens-and-grandparents", "amen",
  "The Forestia for Senior Citizens and Grandparents",
  "Which amenities at The Forestia, Chikhali suit senior citizens and grandparents, and the questions to ask about lifts, access and care before you book.",
  ["The brochure lists a yoga and meditation zone, an acupressure walkway, gazebos and an aroma garden.",
   "A guest room, a waiting lounge and a driver's room help when family or carers visit.",
   "A video door phone, intercom and 24×7 security with CCTV are listed.",
   "The brochure does not describe lift sizes or step-free routes, so ask for them in writing."],
  f"""
<h2 id="why">Why this matters</h2>
<p>Many families buy a flat so that parents or grandparents can live close by. For them the best amenity is often a quiet bench in the shade, not a gym. This guide reads the amenity list in the developer's brochure for The Forestia, Chikhali through that lens. It separates what the brochure lists from what it does not say, so that you know which questions to put to the sales team before you pay a token.</p>
<h2 id="calm">Calm spaces for the day</h2>
<p>The brochure lists a yoga and meditation zone, an acupressure walkway, an aroma garden and a decorative water body. It also lists gazebos on the ground and a gazebo seating area on the rooftop. Together these make up the quiet part of the amenity list. A morning walk on the acupressure walkway, an hour in the aroma garden and an evening on a gazebo seat is a routine many older residents enjoy. See <a href="/blog/amenity-guides/wellness-gardens-and-yoga-the-forestia/">wellness, gardens and yoga</a> and <a href="/blog/amenity-guides/gazebo-aroma-garden-and-water-body-the-forestia/">the gazebo, aroma garden and water body</a> for more on each.</p>
<h2 id="visit">When family and carers visit</h2>
<p>The list includes a guest room, a waiting lounge and a driver's room. A guest room can host a relative for a few nights without rearranging the flat. A driver's room and a waiting lounge are useful when someone is dropped for a visit or an appointment. Ask whether the guest room is chargeable, how it is booked and how many bookings are allowed in a month. Read <a href="/blog/amenity-guides/co-working-space-and-guest-room-the-forestia/">the co-working space and guest room guide</a> for the questions to ask about shared rooms.</p>
<h2 id="safety">Safety at the door and in the building</h2>
<p>The brochure lists 24×7 security with CCTV surveillance, multi-tier security, a video door phone, an intercom facility and a fire safety system. For a senior living in the flat while the family is at work, a video door phone and an intercom are practical: they let a resident see who is at the door and call the gate without walking to it. Ask who monitors the CCTV, how visitors are logged and what the fire drill is. See <a href="/blog/amenity-guides/safety-and-utilities-the-forestia/">safety and utilities at The Forestia</a>.</p>
<h2 id="not-said">What the brochure does not say</h2>
<p>The brochure does not give the number or size of the lifts, whether a lift can take a stretcher, or how the rooftop amenities are reached. It also does not say whether paths are step-free, how wide the doors are or whether the bathrooms have grab-bar provision. These are the details that decide whether a building is comfortable for someone who walks slowly. Do not assume them: ask for each answer in writing and, if possible, check on the approved plans.</p>
<h2 id="ask">Questions to ask the relationship manager</h2>
<ol>
<li>How many lifts serve each wing, and is a stretcher-size lift planned?</li>
<li>Is the route from the car park to the lift, and from the lift to the garden, step-free?</li>
<li>Are the rooftop amenities, including the library and the amphitheatre, reachable by lift?</li>
<li>Is there power backup for the lifts? The brochure lists a DG set; ask what it covers.</li>
<li>Who looks after the garden seating, and what is the maintenance charge?</li>
</ol>
<h2 id="medical">Medical care nearby</h2>
<p>The developer's location chart lists Sainath Hospital at about {D['Sainath Hospital']} km, Accord Hospital at about {D['Accord Hospital']} km and YCM Hospital at about {D['YCM Hospital']} km. These figures are approximate and are measured by the developer, so check the route on a map at the hour you would need it. The guide to <a href="/blog/locality/hospitals-near-chikhali-by-distance/">hospitals near Chikhali by distance</a> lists the rest, with a map link for each.</p>
<h2 id="home">Choosing the home</h2>
<p>The 741 and 744 sq ft 2 BHK homes have a sit-out and a dry balcony in the total carpet area; the larger 3 BHK has more room for a parent's bedroom. If a senior will live with you, compare <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK and 3 BHK</a> and think about which floor is easiest for them. Floor and wing choice affects noise, light and lift waiting time, so ask which are still available.</p>
<p><strong>About this guide:</strong> amenity names come from the developer's brochure. Place distances are approximate figures from the developer's location chart. Nothing here is a promise about accessibility features; confirm each in writing.</p>
""" + CTA)

g("working-from-home-near-talawade-it-park-the-forestia", "topic",
  "Working From Home or Near Talawade IT Park: The Forestia",
  "How The Forestia in Chikhali suits remote workers and commuters to Talawade IT Park, Bhosari MIDC and Hinjewadi, from the developer's chart.",
  [f"Talawade IT Park and Bhosari MIDC are each about {D['Talawade IT Park']} km away on the developer's chart.",
   f"Hinjewadi IT Park is about {D['Hinjewadi IT Park']} km away, a much longer trip.",
   "The brochure lists a co-working space, a Wi-Fi zone, a rooftop library and a waiting lounge.",
   "Ask about internet providers and the exact home layout before you plan a study."],
  f"""
<h2 id="two">Two ways to work from Chikhali</h2>
<p>Buyers who work in IT or manufacturing around Pimpri Chinchwad usually ask one of two questions. The first is how far the office is. The second, for people on a hybrid schedule, is whether the home and the building can support a working day. This guide answers both for The Forestia in Chikhali, using the developer's location chart and amenity list. Everything else is a question to ask, because the brochure does not describe internet providers, noise levels or office policies.</p>
<h2 id="commute">The commute on paper</h2>
<p>The developer's chart lists {ml("Talawade IT Park")} and {ml("Bhosari MIDC")} at about {D['Talawade IT Park']} km each, {ml("Alandi Markal MIDC")} and {ml("Pimpri MIDC")} at about {D['Pimpri MIDC']} km, {ml("Chinchwad MIDC")} at about {D['Chinchwad MIDC']} km and {ml("Chakan MIDC")} at about {D['Chakan MIDC']} km. {ml("Hinjewadi IT Park")} is listed at about {D['Hinjewadi IT Park']} km, which is a far longer trip and one that depends heavily on the hour and the road. Distances on a chart are not travel times. Open each route on a map at your own leaving time, on a weekday and on a rainy day, before you decide.</p>
<table class="tbl"><thead><tr><th>Workplace</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>{ml("Talawade IT Park")}</td><td>{D['Talawade IT Park']} km</td></tr>
<tr><td>{ml("Bhosari MIDC")}</td><td>{D['Bhosari MIDC']} km</td></tr>
<tr><td>{ml("Alandi Markal MIDC")}</td><td>{D['Alandi Markal MIDC']} km</td></tr>
<tr><td>{ml("Pimpri MIDC")}</td><td>{D['Pimpri MIDC']} km</td></tr>
<tr><td>{ml("Chinchwad MIDC")}</td><td>{D['Chinchwad MIDC']} km</td></tr>
<tr><td>{ml("Chakan MIDC")}</td><td>{D['Chakan MIDC']} km</td></tr>
<tr><td>{ml("Hinjewadi IT Park")}</td><td>{D['Hinjewadi IT Park']} km</td></tr></tbody></table>
<h2 id="roads">Getting out of Chikhali</h2>
<p>The chart lists the bus stand at about {D['Bus stand']} km and the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km. Spine Road is at about {D['Spine Road']} km. If your office is on the other side of a busy junction, the route matters more than the distance. See <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a> and <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas near Chikhali</a> for the wider picture.</p>
<h2 id="building">What the building offers a remote worker</h2>
<p>The brochure lists a co-working space, a Wi-Fi zone, a library on the rooftop and a waiting lounge. A co-working space is useful on days when a child is home from school or a delivery keeps ringing the bell. A Wi-Fi zone and a library give a change of setting. Ask whether the co-working space can be booked, whether it is free or chargeable, what the hours are and how many people it seats. The guide to <a href="/blog/amenity-guides/co-working-space-and-guest-room-the-forestia/">the co-working space and guest room</a> has a longer list of questions.</p>
<h2 id="home">Planning a study at home</h2>
<p>The two 2 BHK homes are 741 and 744 sq ft of total carpet area and the 3 BHK homes are 779 and 904 sq ft, all including the sit-out and dry balcony. A second bedroom can double as a study, but only if the family can spare it. If two people work from home, the 3 BHK gives more choice. Compare the options in <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK vs 3 BHK at The Forestia</a> and look at the plans before you decide where a desk would go.</p>
<h2 id="check">Check before you book</h2>
<ol>
<li>Which internet providers have fibre in the building, and when is it installed?</li>
<li>Where would the lift and the next flat's door sit relative to the room you plan to use?</li>
<li>What is the power backup arrangement? The brochure lists a DG set; ask what load it covers.</li>
<li>Can the co-working space be used for calls, and who manages it?</li>
<li>What is the total cost, in writing? See <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">the price and cost sheet guide</a>.</li>
</ol>
<p><strong>About this guide:</strong> distances come from the developer's location chart and are approximate. Place names link to Google Maps so you can check the route yourself.</p>
""" + CTA)
