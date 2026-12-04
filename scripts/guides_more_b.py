# -*- coding: utf-8 -*-
"""More locality, amenity and area guides (scheduled release, see blog_schedule.json).
Distances are the developer's own location chart (approximate, km). Everything else is a question to ask or a map link."""
import content as C
from content import g, CTA, maps

D = {}
for _cat, _rows in C.DISTANCES:
    for _n, _d in _rows:
        D[_n] = _d


def ml(name, q=None):
    return f'<a href="{maps(q or name + " Pune")}" target="_blank" rel="noopener">{name}</a>'


SRC = ('<p><strong>About the distances:</strong> they come from the location chart in the developer\'s brochure and are approximate. '
       'Place names link to Google Maps so you can check the route and the time at your own hour.</p>')
RERA = C.RERA_NO

# ------------------------------------------------------------------ LOCALITY
g("chikhali-to-pimpri-chinchwad-distances", "locality",
  "Chikhali to Pimpri Chinchwad: Distances from The Forestia",
  "Distances from The Forestia in Chikhali to Pimpri metro, Pimpri and Chinchwad MIDC, malls, cinemas and YCM Hospital, as listed on the developer's chart.",
  [f"Pimpri metro station is about {D['Metro station, Pimpri']} km away.",
   f"Pimpri MIDC is about {D['Pimpri MIDC']} km and Chinchwad MIDC about {D['Chinchwad MIDC']} km.",
   f"PVR Cinema in Pimpri is about {D['PVR Cinema, Pimpri']} km and Central Mall about {D['Central Mall, Pimpri']} km.",
   "Test the route at your own hours before you decide."],
  f"""
<h2 id="why">Why Pimpri Chinchwad matters from Chikhali</h2>
<p>Chikhali sits at the edge of the Pimpri-Chinchwad urban area, which means many daily needs are a short drive away even though the project itself is on Dehu-Alandi Road. The Forestia's brochure includes a location chart with rings of distances. This guide groups the Pimpri and Chinchwad entries so you can see them in one place. All figures are the developer's approximate distances in kilometres, not our measurements.</p>
<h2 id="metro">Metro and transport</h2>
<p>The chart lists a metro station at Pimpri at about {D['Metro station, Pimpri']} km, a bus stand at about {D['Bus stand']} km and the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km. The bus stand is the nearest of these; the metro station needs a drive or a feeder. Check the current metro timings and the route from the project yourself, and see <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</p>
<h2 id="work">Work in Pimpri and Chinchwad</h2>
<p>The chart lists Pimpri MIDC at about {D['Pimpri MIDC']} km and Chinchwad MIDC at about {D['Chinchwad MIDC']} km, with Bhosari MIDC and Talawade IT Park at about {D['Bhosari MIDC']} km each. If your office is in one of these industrial areas, the distance is short on paper; the daily time depends on the roads and the hour. Read <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas near Chikhali</a>.</p>
<h2 id="shop">Shopping and cinemas</h2>
<p>PVR Cinema in Pimpri is listed at about {D['PVR Cinema, Pimpri']} km, Central Mall in Pimpri at about {D['Central Mall, Pimpri']} km and Big Cinema in Chinchwad at about {D['Big Cinema, Chinchwad']} km. DMart in Moshi is nearer, at about {D['DMart, Moshi']} km. See <a href="/blog/locality/malls-cinemas-and-shopping-near-chikhali/">malls, cinemas and shopping near Chikhali</a>.</p>
<h2 id="health">Hospitals</h2>
<p>YCM Hospital is listed at about {D['YCM Hospital']} km, which is the Pimpri-Chinchwad municipal hospital. The nearest hospital on the chart is Sainath Hospital at about {D['Sainath Hospital']} km. See <a href="/blog/locality/hospitals-near-chikhali-by-distance/">hospitals near Chikhali by distance</a>.</p>
<h2 id="table">All the Pimpri Chinchwad entries</h2>
<table class="tbl"><thead><tr><th>Place</th><th>Type</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>{ml("Metro station, Pimpri")}</td><td>Transport</td><td>{D['Metro station, Pimpri']} km</td></tr>
<tr><td>{ml("Pimpri MIDC")}</td><td>Industry</td><td>{D['Pimpri MIDC']} km</td></tr>
<tr><td>{ml("Chinchwad MIDC")}</td><td>Industry</td><td>{D['Chinchwad MIDC']} km</td></tr>
<tr><td>{ml("PVR Cinema, Pimpri")}</td><td>Cinema</td><td>{D['PVR Cinema, Pimpri']} km</td></tr>
<tr><td>{ml("Central Mall, Pimpri")}</td><td>Mall</td><td>{D['Central Mall, Pimpri']} km</td></tr>
<tr><td>{ml("Big Cinema, Chinchwad")}</td><td>Cinema</td><td>{D['Big Cinema, Chinchwad']} km</td></tr>
<tr><td>{ml("YCM Hospital")}</td><td>Hospital</td><td>{D['YCM Hospital']} km</td></tr></tbody></table>
<h2 id="test">How to test it</h2>
<ol>
<li>Open {ml("The Forestia, Chikhali", "The Forestia Chikhali Pune")} on Google Maps.</li>
<li>Set a Pimpri or Chinchwad destination and your real leaving time.</li>
<li>Check a weekday morning, an evening and a rainy day.</li>
</ol>
""" + SRC + CTA)

g("chikhali-airport-expressway-and-highway-connectivity", "locality",
  "Airport, Expressway and Highway Connectivity from Chikhali",
  "How far The Forestia in Chikhali is from the Pune-Nashik Highway, Spine Road, Mumbai highway, expressway and airport, per the developer's location chart.",
  [f"The Pune-Nashik Highway is about {D['Pune-Nashik Highway']} km away.",
   f"The Pune-Mumbai Highway is about {D['Pune-Mumbai Highway']} km and the expressway about {D['Pune-Mumbai Expressway']} km.",
   f"The airport is about {D['Airport']} km away.",
   "A proposed ring road is listed; proposed is not built."],
  f"""
<h2 id="why">Why connectivity matters</h2>
<p>For many buyers the question is not just how far the office is, but how easily the family can reach the airport, the expressway to Mumbai or the highway to Nashik. The Forestia's location chart lists the main roads with approximate distances. This guide collects them and separates built roads from proposed ones.</p>
<h2 id="local">Local roads</h2>
<p>The project is off Dehu-Alandi Road at Patil Nagar, near Santpeeth School. The chart lists the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km and Spine Road at about {D['Spine Road']} km. Ask the sales team about the width and condition of the approach road, and drive it yourself at peak hour. See <a href="/blog/locality/dehu-alandi-road-and-patil-nagar-chikhali/">Dehu-Alandi Road and Patil Nagar</a>.</p>
<h2 id="highways">Highways and the expressway</h2>
<p>The Pune-Mumbai Highway is listed at about {D['Pune-Mumbai Highway']} km and the Pune-Mumbai Expressway at about {D['Pune-Mumbai Expressway']} km. If you travel to Mumbai often, these distances matter more than the distance to the nearest mall. Check the current toll and the real drive time on a map app at the hour you would travel.</p>
<h2 id="ring">The proposed ring road</h2>
<p>The chart lists a proposed 90 m ring road at about {D['Proposed 90 m ring road']} km. A proposed road is a plan, not a road you can use today, so do not count on it when you compare projects. Ask the sales team where the proposal stands and what source they rely on.</p>
<h2 id="airport">The airport</h2>
<p>Pune airport is listed at about {D['Airport']} km. The real time depends on the road and the hour, so test the route at the time you would actually fly. Many buyers leave extra margin for the monsoon and for peak traffic.</p>
<h2 id="metro">Metro and buses</h2>
<p>A bus stand is listed at about {D['Bus stand']} km and a metro station at Pimpri at about {D['Metro station, Pimpri']} km. Read <a href="/blog/locality/chikhali-to-pimpri-chinchwad-distances/">Chikhali to Pimpri Chinchwad</a> for the other Pimpri entries.</p>
<h2 id="table">The connectivity entries at a glance</h2>
<table class="tbl"><thead><tr><th>Link</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>Bus stand</td><td>{D['Bus stand']} km</td></tr>
<tr><td>Pune-Nashik Highway</td><td>{D['Pune-Nashik Highway']} km</td></tr>
<tr><td>Spine Road</td><td>{D['Spine Road']} km</td></tr>
<tr><td>Proposed 90 m ring road</td><td>{D['Proposed 90 m ring road']} km</td></tr>
<tr><td>Metro station, Pimpri</td><td>{D['Metro station, Pimpri']} km</td></tr>
<tr><td>Pune-Mumbai Highway</td><td>{D['Pune-Mumbai Highway']} km</td></tr>
<tr><td>Pune-Mumbai Expressway</td><td>{D['Pune-Mumbai Expressway']} km</td></tr>
<tr><td>Airport</td><td>{D['Airport']} km</td></tr></tbody></table>
""" + SRC + CTA)

g("colleges-near-chikhali-by-distance", "locality",
  "Colleges and Schools Near Chikhali by Distance",
  "Schools and colleges near The Forestia in Chikhali, from the developer chart: Sterling School, COEP, MIT, RJSPM and D.Y. Patil Medical by distance.",
  [f"Sterling School is about {D['Sterling School']} km and COEP about {D['COEP']} km.",
   f"MIT is about {D['MIT']} km and RJSPM about {D['RJSPM']} km.",
   f"D.Y. Patil Medical College is about {D['D.Y. Patil Medical College']} km.",
   "Check admission rules and the school run yourself."],
  f"""
<h2 id="why">Schools and colleges on the chart</h2>
<p>For families, the school run decides the day. The Forestia's brochure lists schools and colleges with approximate distances in kilometres. This guide arranges the entries by distance so you can see which are closest. It does not rate any institution; it gives the developer's distances and tells you what to check yourself.</p>
<h2 id="schools">Schools</h2>
<ul>
<li>{ml("Sterling School")}: about {D['Sterling School']} km.</li>
<li>{ml("Sri Sri Ravishankar Vidya Mandir")}: about {D['Sri Sri Ravishankar Vidya Mandir']} km.</li>
<li>{ml("Beacon High School")}: about {D['Beacon High School']} km.</li>
<li>{ml("Sadhu Vaswani Inter School")}: about {D['Sadhu Vaswani Inter School']} km.</li>
</ul>
<p>The project is also near Santpeeth School, which the address in the brochure uses as a landmark. The chart does not give its distance, so check it on a map.</p>
<h2 id="colleges">Colleges</h2>
<ul>
<li>{ml("COEP")}: about {D['COEP']} km.</li>
<li>{ml("D.Y. Patil Medical College")}: about {D['D.Y. Patil Medical College']} km.</li>
<li>{ml("MIT")}: about {D['MIT']} km.</li>
<li>{ml("RJSPM")}: about {D['RJSPM']} km.</li>
</ul>
<h2 id="check">What to check before you rely on a school</h2>
<ul>
<li>Admission process, age cut-offs and seat availability for the class you need.</li>
<li>School bus routes and whether a stop is near the project.</li>
<li>The real travel time at the school's start hour, including the monsoon.</li>
<li>Board affiliation and fees, from the school's own website or office.</li>
</ul>
<h2 id="college">For college students</h2>
<p>If a student will commute daily, check the bus or metro options as well as the road distance. The nearest college on the chart is at about {D['COEP']} km; the others are 9.6 to 11 km away. Read <a href="/blog/locality/schools-colleges-and-hospitals-near-chikhali/">schools, colleges and hospitals near Chikhali</a> for the combined view.</p>
<h2 id="table">All the education entries</h2>
<table class="tbl"><thead><tr><th>Institution</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>Sterling School</td><td>{D['Sterling School']} km</td></tr><tr><td>COEP</td><td>{D['COEP']} km</td></tr>
<tr><td>Sri Sri Ravishankar Vidya Mandir</td><td>{D['Sri Sri Ravishankar Vidya Mandir']} km</td></tr><tr><td>Beacon High School</td><td>{D['Beacon High School']} km</td></tr>
<tr><td>Sadhu Vaswani Inter School</td><td>{D['Sadhu Vaswani Inter School']} km</td></tr><tr><td>D.Y. Patil Medical College</td><td>{D['D.Y. Patil Medical College']} km</td></tr>
<tr><td>MIT</td><td>{D['MIT']} km</td></tr><tr><td>RJSPM</td><td>{D['RJSPM']} km</td></tr></tbody></table>
""" + SRC + CTA)

g("hospitals-near-chikhali-by-distance", "locality",
  "Hospitals Near Chikhali by Distance from The Forestia",
  "Hospitals listed on the developer's chart for The Forestia in Chikhali: Sainath, Accord, YCM, Dr. D.Y. Patil and Aditya Birla Memorial, with distances.",
  [f"Sainath Hospital is the nearest on the chart, about {D['Sainath Hospital']} km.",
   f"Accord Hospital is about {D['Accord Hospital']} km and YCM Hospital about {D['YCM Hospital']} km.",
   f"Dr. D.Y. Patil Hospital is about {D['Dr. D.Y. Patil Hospital']} km and Aditya Birla Memorial about {D['Aditya Birla Memorial Hospital']} km.",
   "For emergencies, call the national emergency number and check routes in advance."],
  f"""
<h2 id="why">Why look at hospitals early</h2>
<p>Hospital access is one of the quiet factors in choosing a home, especially for families with children or older relatives. The Forestia's location chart lists five hospitals with approximate distances. This guide lists them in order and explains what the numbers can and cannot tell you. We do not rate hospitals or state their specialities; check those with the hospitals directly.</p>
<h2 id="list">The hospitals on the chart</h2>
<table class="tbl"><thead><tr><th>Hospital</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>{ml("Sainath Hospital")}</td><td>{D['Sainath Hospital']} km</td></tr>
<tr><td>{ml("Accord Hospital")}</td><td>{D['Accord Hospital']} km</td></tr>
<tr><td>{ml("YCM Hospital")}</td><td>{D['YCM Hospital']} km</td></tr>
<tr><td>{ml("Dr. D.Y. Patil Hospital")}</td><td>{D['Dr. D.Y. Patil Hospital']} km</td></tr>
<tr><td>{ml("Aditya Birla Memorial Hospital")}</td><td>{D['Aditya Birla Memorial Hospital']} km</td></tr></tbody></table>
<h2 id="nearest">The nearest and the rest</h2>
<p>Sainath Hospital is the nearest entry at about {D['Sainath Hospital']} km. The others range from about {D['Accord Hospital']} km to {D['Aditya Birla Memorial Hospital']} km. Distance in kilometres is not time: a short distance in heavy traffic can be slower than a longer one on a clear road, so test the route at different hours.</p>
<h2 id="prepare">What to do before you need one</h2>
<ul>
<li>Save the numbers and the map pins of two nearby hospitals on every family member's phone.</li>
<li>Ask each hospital which services it offers and whether it has an emergency department open all hours.</li>
<li>Check whether your health insurer has a network arrangement with the hospital.</li>
<li>Keep a list of the project's own security desk and intercom numbers for emergencies inside the society.</li>
</ul>
<h2 id="onsite">What the project itself lists</h2>
<p>The brochure lists 24×7 security with CCTV, a fire safety system and a guest room among the project's features; it does not list an on-site clinic. Read <a href="/blog/amenity-guides/safety-and-utilities-the-forestia/">safety and utilities at The Forestia</a> for what is listed.</p>
<h2 id="more">More locality guides</h2>
<p>Read the combined <a href="/blog/locality/schools-colleges-and-hospitals-near-chikhali/">schools, colleges and hospitals</a> guide and <a href="/blog/locality/living-in-chikhali-pune/">living in Chikhali</a>.</p>
""" + SRC + CTA)

g("malls-cinemas-and-shopping-near-chikhali", "locality",
  "Malls, Cinemas and Shopping Near Chikhali, Pune",
  "Malls and cinemas near The Forestia in Chikhali per the developer chart: DMart Moshi, PVR Pimpri, Spine Mall, Central Mall and Elpro, plus on-site shops.",
  [f"DMart in Moshi is the nearest, about {D['DMart, Moshi']} km.",
   f"PVR Cinema in Pimpri is about {D['PVR Cinema, Pimpri']} km; Spine Mall about {D['Spine Mall']} km.",
   "The project has 18 retail shops on its own layout.",
   "Check opening hours and routes yourself."],
  f"""
<h2 id="why">Shopping close to home</h2>
<p>Daily shopping and weekend outings shape a neighbourhood more than most buyers expect. The Forestia has retail shops of its own, and the brochure's location chart lists malls and cinemas in the wider area with approximate distances. This guide shows both, with the entries ordered by distance.</p>
<h2 id="onsite">Shops at the project</h2>
<p>The retail layout in the brochure shows 18 shops along the road frontage of the development. Which shops will open, and when, is not stated in the brochure, so ask the sales team what is planned and by when. Read our <a href="/blog/the-forestia/the-forestia-retail-shops/">retail shops guide</a> for the layout.</p>
<h2 id="nearby">Malls and cinemas on the chart</h2>
<table class="tbl"><thead><tr><th>Place</th><th>Type</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>{ml("DMart, Moshi", "DMart Moshi Pune")}</td><td>Supermarket</td><td>{D['DMart, Moshi']} km</td></tr>
<tr><td>{ml("PVR Cinema, Pimpri")}</td><td>Cinema</td><td>{D['PVR Cinema, Pimpri']} km</td></tr>
<tr><td>{ml("Spine Mall")}</td><td>Mall</td><td>{D['Spine Mall']} km</td></tr>
<tr><td>{ml("Central Mall, Pimpri")}</td><td>Mall</td><td>{D['Central Mall, Pimpri']} km</td></tr>
<tr><td>{ml("City Pride")}</td><td>Cinema and mall</td><td>{D['City Pride']} km</td></tr>
<tr><td>{ml("Big Cinema, Chinchwad")}</td><td>Cinema</td><td>{D['Big Cinema, Chinchwad']} km</td></tr>
<tr><td>{ml("Elpro City Square")}</td><td>Mall</td><td>{D['Elpro City Square']} km</td></tr></tbody></table>
<h2 id="grocery">Groceries and daily needs</h2>
<p>DMart in Moshi, at about {D['DMart, Moshi']} km, is the nearest large store on the chart. For milk, vegetables and small items, the shops planned at the project may help once they open. Ask whether any food or grocery shops are planned and whether the society will have rules on delivery access.</p>
<h2 id="weekend">Weekend outings</h2>
<p>The cinemas and malls on the chart are 5 to 10 km away. A weekend trip is practical, but go once at the hour you would normally go to see the road. See <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a> for the roads.</p>
<h2 id="check">What to check</h2>
<ul>
<li>Current opening hours and parking at the mall you plan to use.</li>
<li>Delivery and ride-hailing coverage to the project address.</li>
<li>Whether the shops at the project will be open before you move in.</li>
</ul>
""" + SRC + CTA)

g("dehu-alandi-road-and-patil-nagar-chikhali", "locality",
  "Dehu-Alandi Road and Patil Nagar: Forestia Address",
  "The address of The Forestia in Chikhali: S. No. 741 near Santpeeth School off Dehu-Alandi Road, Patil Nagar, with distances to the bus stand and highway.",
  ["The address is S. No. 741, near Santpeeth School, off Dehu-Alandi Road, Patil Nagar, Chikhali, Pune 411062.",
   f"The bus stand is about {D['Bus stand']} km and the Pune-Nashik Highway about {D['Pune-Nashik Highway']} km.",
   "Check the approach road yourself.",
   "Exact map coordinates are not published on this site."],
  f"""
<h2 id="address">The address</h2>
<p>The Forestia is at {C.ADDRESS}. The address uses Santpeeth School as a landmark, and the project is off Dehu-Alandi Road in the Patil Nagar area of Chikhali. This guide explains what that means for getting there and what to check on the ground. We have not published exact map coordinates on this site; use the address and the Google Maps link to find the area, and ask the sales team to share the site location when you visit.</p>
<h2 id="road">Dehu-Alandi Road</h2>
<p>Dehu-Alandi Road connects the Dehu and Alandi areas through Chikhali. The developer's chart lists the Pune-Nashik Highway at about {D['Pune-Nashik Highway']} km from the project, and Spine Road at about {D['Spine Road']} km. When you visit, look at the width of the road, the footpaths, the lighting and the traffic at your normal commute hour.</p>
<h2 id="landmarks">Landmarks and nearby facilities</h2>
<ul>
<li>Santpeeth School is the landmark in the address.</li>
<li>A bus stand is listed at about {D['Bus stand']} km.</li>
<li>Sterling School is listed at about {D['Sterling School']} km and DMart in Moshi at about {D['DMart, Moshi']} km.</li>
<li>Bhosari MIDC and Talawade IT Park are listed at about {D['Bhosari MIDC']} km each.</li>
</ul>
<h2 id="visit">What to check on a visit</h2>
<ol>
<li>Reach the site from the highway and note the last turn into Patil Nagar.</li>
<li>Walk the last 500 m and see the road surface, drainage and street lights.</li>
<li>Note noise from the road and the neighbouring plots.</li>
<li>Ask about water supply and the stage of the surrounding development.</li>
<li>Repeat the visit on another day and at another hour.</li>
</ol>
<p>Use our <a href="/blog/chikhali-flat-guides/the-forestia-site-visit-checklist/">site visit checklist</a> for the full list.</p>
<h2 id="map">Finding it on a map</h2>
<p>Open {ml("The Forestia, Chikhali", "The Forestia Chikhali Pune")} on Google Maps and check the route. Because the map pin is a search result and not a verified location, confirm the exact entrance with the sales team before you set out.</p>
<h2 id="more">More about the area</h2>
<p>Read <a href="/blog/locality/living-in-chikhali-pune/">living in Chikhali</a> and the <a href="/blog/chikhali-flat-guides/flats-in-chikhali-pune/">overview of flats in Chikhali</a>. The project's MahaRERA registration number is {RERA}; verify it on the official website before you pay any token.</p>
""" + SRC + CTA)

# ------------------------------------------------------------------ AMENITY AND AREA GUIDES
g("ev-charging-parking-and-power-backup-questions", "amen",
  "EV Charging, Parking and Power Backup: What to Ask",
  "What The Forestia lists for EV charging, DG power backup, piped PNG and solar water heating, and the questions to ask about cost, capacity and parking.",
  ["The brochure lists EV charging points, marked as chargeable.",
   "A DG set for power backup is listed; ask what it covers.",
   "Piped PNG (Mahanagar Gas) and solar water heating are also listed.",
   "Ask for the details in writing before you book."],
  """
<h2 id="why">Utilities decide the monthly bill</h2>
<p>Amenities like a pool are visible; utilities are not, but they decide how the home feels every day. The Forestia's brochure lists a DG set for power backup, EV charging points, a piped PNG connection supplied by Mahanagar Gas, a sewage treatment plant and a solar water heating system. This guide turns those lines into practical questions. The brochure does not give capacities, tariffs or timings, so every answer must come from the sales team in writing.</p>
<h2 id="ev">EV charging points</h2>
<p>The brochure marks EV charging points as chargeable, which means the user pays for the electricity. Questions to ask: how many points are there, which parking slots are covered, what is the tariff and who bills it, can I install a charger at my own slot, and how is the load shared when several cars charge together? If you own or plan to buy an electric vehicle, these answers matter more than the amenity list.</p>
<h2 id="parking">Parking</h2>
<p>The brochure does not state the number or type of parking slots. Ask how many slots each flat gets, whether they are covered, whether they are included in the cost sheet or charged extra, and how visitors park. See <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a cost sheet</a> to find out where parking appears.</p>
<h2 id="dg">Power backup</h2>
<p>A DG set is listed. Ask what it powers: only the lifts and common areas, or also the flats; and how the diesel cost is shared. If the backup covers flats, ask the load per flat. If it covers only common areas, plan an inverter for your home.</p>
<h2 id="png">Piped PNG</h2>
<p>A piped gas connection supplied by Mahanagar Gas is listed. Ask when the connection is live, who pays the connection charge and how billing works.</p>
<h2 id="solar">Solar water heating and the STP</h2>
<p>A solar water heating system and a sewage treatment plant are listed. For solar heating, ask whether hot water reaches every flat and what the backup is on cloudy days. For the STP, ask who operates it and how its running cost is shared in maintenance.</p>
<h2 id="list">Questions in one list</h2>
<ul>
<li>Number of EV points, tariff and billing.</li>
<li>Parking slots per flat, covered or open, and the cost.</li>
<li>What the DG set covers and how its cost is shared.</li>
<li>PNG connection timing and charges.</li>
<li>How solar heating and the STP are maintained and paid for.</li>
</ul>
<p>Read <a href="/blog/amenity-guides/safety-and-utilities-the-forestia/">safety and utilities at The Forestia</a> and the <a href="/blog/the-forestia/the-forestia-amenities/">amenities overview</a> for the full list.</p>
""" + CTA)

g("co-working-space-and-guest-room-the-forestia", "amen",
  "Co-Working Space and Guest Room at The Forestia",
  "What The Forestia lists for its co-working space, guest room, driver room, lounge and Wi-Fi zone, and what to ask about timings, booking and charges.",
  ["The brochure lists a co-working space and a guest room.",
   "A waiting lounge, a driver's room and a Wi-Fi zone are also listed.",
   "Sizes, timings and charges are not in the brochure.",
   "Ask whether guest rooms are paid and how booking works."],
  """
<h2 id="why">Spaces that make a flat larger</h2>
<p>A 2 BHK or 3 BHK has a fixed number of rooms, but shared spaces can add what the flat lacks. The Forestia's brochure lists a co-working space, a guest room, a driver's room, a waiting lounge and a Wi-Fi zone under its clubhouse and community amenities. This guide explains how to think about each one and what to ask. The brochure does not state their sizes, hours or charges, so those must come from the sales team.</p>
<h2 id="cowork">Co-working space</h2>
<p>For people who work from home part of the week, a co-working space can be a quiet alternative to the dining table. Ask how many seats it has, whether it is open all day, whether there is power backup and a printer, and whether the use is free or charged. Ask also about meeting etiquette: a shared work room works best when calls are taken elsewhere.</p>
<h2 id="guest">Guest room</h2>
<p>A guest room lets relatives stay without turning your living room into a bedroom. Ask how many rooms there are, how they are booked, whether they are charged per night and what the rules are on guest numbers. Also ask whether bedding and housekeeping are provided.</p>
<h2 id="driver">Driver's room and waiting lounge</h2>
<p>A driver's room and a waiting lounge are small details that residents notice later. The driver's room gives staff a place to wait instead of sitting in the car park, and the lounge gives visitors a place to wait at the entrance. Ask where they are, whether they are open all day and who looks after them.</p>
<h2 id="wifi">Wi-Fi zone</h2>
<p>A Wi-Fi zone is a shared area with internet. Ask who provides the service, whether it is free for residents, what the speed is and how many users it supports. Do not depend on it as your home connection.</p>
<h2 id="maintenance">Maintenance and who pays</h2>
<p>Every shared space costs money to run: staff, electricity, cleaning. Ask how those costs are shared and whether they are in the maintenance bill. A long list of amenities can mean higher maintenance, so ask for the estimated monthly figure per flat.</p>
<h2 id="plan">Using the spaces in your plan</h2>
<ul>
<li>If you work from home, check the co-working space before you decide between a 2 BHK and a 3 BHK.</li>
<li>If relatives visit often, the guest room can replace a third bedroom for occasional use.</li>
<li>Ask when each space will be ready, because amenities are often completed after the flats.</li>
</ul>
<p>Read <a href="/blog/the-forestia/the-forestia-amenities/">the amenities overview</a> and <a href="/blog/floor-plans/which-forestia-home-suits-your-family/">which home suits your family</a>.</p>
""" + CTA)

g("gazebo-aroma-garden-and-water-body-the-forestia", "amen",
  "Gazebo, Aroma Garden and Water Body at The Forestia",
  "What The Forestia lists for its gazebo, barbeque zone, aroma garden, decorative water body and acupressure walkway, and what to ask about each green space.",
  ["The brochure lists a gazebo, a barbeque zone and an aroma garden.",
   "A decorative water body and an acupressure walkway are also listed.",
   "Sizes, planting and timings are not in the brochure.",
   "Ask who maintains the gardens and how it is paid for."],
  """
<h2 id="why">The garden spaces on the list</h2>
<p>The Forestia describes itself through forest-style landscaping, and its amenity list includes several garden spaces: a gazebo, a barbeque zone, an aroma garden, a decorative water body and an acupressure walkway. This guide describes each in plain terms and lists what to ask. The brochure does not give their sizes or planting plans, so this guide does not either.</p>
<h2 id="gazebo">Gazebo and barbeque zone</h2>
<p>A gazebo is a shaded seating structure, and a barbeque zone is a place for grilling. Together they suit family evenings and small gatherings. Ask how many people the space seats, whether it can be booked for a private event, what the rules on fire and smoke are and who cleans it.</p>
<h2 id="aroma">Aroma garden</h2>
<p>An aroma garden is planted with fragrant herbs and flowers. Its success depends on maintenance, so ask who plants and trims it and whether the plants are native. Fragrance can also bother people with allergies, so check where in the layout it is placed relative to the towers.</p>
<h2 id="water">Decorative water body</h2>
<p>A decorative water body adds sound and cooling to a garden, but it needs pumps, cleaning and sometimes fencing. Ask about its depth, whether it is fenced for children's safety, how often it is cleaned and whether it is switched off at night.</p>
<h2 id="walkway">Acupressure walkway</h2>
<p>An acupressure walkway has textured stones for walking barefoot. Ask where it is, how long it is and how it is kept clean and safe in the monsoon.</p>
<h2 id="trees">Forest-style planting</h2>
<p>The brochure's landscaping images show tall trees and layered planting. Real plantings take years to mature, so ask which species are planted at handover, what the planting schedule is and who is responsible for replacing plants that die. A garden that looks lush in the render may need time on the ground.</p>
<h2 id="care">Who pays for the garden</h2>
<ul>
<li>Is the garden staff included in the maintenance bill?</li>
<li>How is water for the plants sourced?</li>
<li>Are there rules on events and noise in the garden?</li>
</ul>
<p>Read <a href="/blog/amenity-guides/wellness-gardens-and-yoga-the-forestia/">wellness, gardens and yoga</a> and <a href="/blog/amenity-guides/rooftop-amenities-the-forestia/">rooftop amenities</a> for related spaces.</p>
""" + CTA)

g("living-near-the-industrial-belt-in-chikhali", "topic",
  "Living Near the Industrial Belt in Chikhali: What to Check",
  "Chikhali is near Bhosari, Talawade and Pimpri MIDC. What to check about traffic, noise and air before buying a flat, with the developer chart distances.",
  [f"Bhosari MIDC and Talawade IT Park are about {D['Bhosari MIDC']} km away.",
   "Industrial areas bring jobs and also truck traffic.",
   "Check noise, air and road conditions at your own hours.",
   "Visit on a weekday as well as a weekend."],
  f"""
<h2 id="why">Jobs close by, and a trade-off</h2>
<p>Chikhali is attractive to many buyers because work is close. The developer's chart lists Bhosari MIDC and Talawade IT Park at about {D['Bhosari MIDC']} km each, Alandi Markal MIDC and Pimpri MIDC at about {D['Alandi Markal MIDC']} km each, Chinchwad MIDC at about {D['Chinchwad MIDC']} km and Chakan MIDC at about {D['Chakan MIDC']} km. A short commute is a real benefit. It also comes with things worth checking, because industrial belts can mean heavy vehicles and long working hours on the roads. This guide gives a neutral checklist.</p>
<h2 id="benefit">What the proximity can offer</h2>
<ul>
<li>A shorter commute for people who work in the MIDC areas.</li>
<li>A demand for rental homes from workers and families nearby, which you can verify yourself.</li>
<li>A wide choice of shops and services that serve a working population.</li>
</ul>
<h2 id="traffic">Traffic and heavy vehicles</h2>
<p>Industrial roads carry trucks and buses. Visit the approach road at shift-change hours, which are often early morning and evening, and see how much heavy traffic there is. Note whether the road at the project is shared with trucks. The project is off Dehu-Alandi Road; see <a href="/blog/locality/dehu-alandi-road-and-patil-nagar-chikhali/">Dehu-Alandi Road and Patil Nagar</a>.</p>
<h2 id="noise">Noise and air</h2>
<p>Stand at the site on a weekday and listen. Check which way the wind usually blows from the nearest industrial area and whether there are visible plumes or dust. This is a general check, not a measurement: for a definitive view, look for published air-quality data for the area from official sources. Ask the sales team whether the project has any buffer planting or noise-reducing design; the brochure shows forest-style landscaping but does not make claims about air or noise.</p>
<h2 id="water">Water and infrastructure</h2>
<p>Fast-growing areas can have uneven water supply and roads. Ask about the water source for the project, the stage of the surrounding development, and how roads and drainage are planned.</p>
<h2 id="visit">How to visit</h2>
<ol>
<li>Go once on a weekday morning and once on a weekend afternoon.</li>
<li>Walk around the project and the nearest main road.</li>
<li>Talk to a few people who already live nearby.</li>
<li>Test your commute to work at your own hours.</li>
</ol>
<p>Our <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas guide</a> lists all the job areas, and <a href="/blog/chikhali-flat-guides/flats-near-talawade-it-park-chikhali/">flats near Talawade IT Park</a> covers one of them in more detail.</p>
""" + SRC + CTA)
