# -*- coding: utf-8 -*-
"""Locality and area guides. Distances are the developer's own chart (approximate); everything else is a question to ask or a map link."""
import content as C
from content import g, CTA, maps

D = {cat: dict(rows) for cat, rows in C.DISTANCES}


def ml(name, q=None):
    return f'<a href="{maps(q or name + " Pune")}" target="_blank" rel="noopener">{name}</a>'


COMPILED = ('<p><strong>How we compiled this guide:</strong> distances come from the location chart in the developer\'s brochure and are approximate; '
            'place names link to Google Maps so you can check the route at your own hour. Confirm details directly before you rely on a place.</p>')

g("living-in-chikhali-pune", "locality",
  "Living in Chikhali, Pune: Location, Roads and Daily Life",
  "Living at The Forestia in Chikhali, Pune: Dehu-Alandi Road, the Pune-Nashik Highway at 1.6 km, MIDC job areas, schools, malls and how to test the commute.",
  ["The Forestia is on Dehu-Alandi Road in Chikhali, with the Pune-Nashik Highway about 1.6 km away.",
   "Bhosari MIDC and Talawade IT Park are about 5 km away, according to the developer.",
   "A bus stand is listed at about 500 m.",
   "Test the commute at your own hours before you decide."],
  """
<h2 id="where">Where The Forestia is</h2>
<p>The Forestia is on Dehu-Alandi Road in Chikhali, in the Pimpri-Chinchwad part of the Pune region. The site address in the brochure is """ + C.ADDRESS + """. Chikhali sits between the Pune-Nashik Highway and the industrial belt of Bhosari, Talawade and Chakan, so many residents live close to work.</p>
<h2 id="roads">Roads and highways</h2>
<p>The developer's chart lists the Pune-Nashik Highway at about 1.6 km, Spine Road at about 6.2 km, a proposed 90 m ring road at about 8 km, the Pune-Mumbai Highway at about 12 km and the Pune-Mumbai Expressway at about 19 km. Proposed roads are not built roads, so treat the ring road as a possibility and ask for its status. See all the distances in <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</p>
<h2 id="work">Work close by</h2>
<p>The chart lists Bhosari MIDC at about 5 km, Talawade IT Park at about 5 km, Alandi Markal MIDC and Pimpri MIDC at about 6 km each, Chinchwad MIDC at about 8 km, Chakan MIDC at about 9 km and Hinjewadi IT Park at about 20 km. Read <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas near Chikhali</a>.</p>
<h2 id="daily">Daily needs</h2>
<p>The Forestia has retail shops on site, so basics may be a short walk away; see the <a href="/blog/the-forestia/the-forestia-retail-shops/">retail shops guide</a>. Beyond the project, the chart lists DMart Moshi at about 4.1 km, PVR Cinema in Pimpri at about 5 km, Spine Mall at about 7.3 km and Central Mall in Pimpri at about 8 km.</p>
<h2 id="schools-hospitals">Schools and hospitals</h2>
<p>Sterling School at about 4.5 km and Sri Sri Ravishankar Vidya Mandir at about 5.4 km are the nearest schools on the chart, and Sainath Hospital at about 7.8 km is the nearest hospital. Read <a href="/blog/locality/schools-colleges-and-hospitals-near-chikhali/">schools, colleges and hospitals near Chikhali</a>.</p>
<h2 id="test">How to test the commute</h2>
<ol>
<li>Open """ + ml("The Forestia, Chikhali", "The Forestia Chikhali Pune") + """ on Google Maps and set your workplace as the destination.</li>
<li>Set the departure time to your real leaving time and check a weekday morning and evening.</li>
<li>Repeat on a rainy day, because road speeds drop sharply in the monsoon.</li>
<li>Drive it once yourself, including the last stretch from the highway to the project.</li>
</ol>
<h2 id="ask">What to ask about the area</h2>
<ul>
<li>What is the width and condition of Dehu-Alandi Road at the project, and is it being widened?</li>
<li>Where do company or school buses stop near the project?</li>
<li>Which proposed roads or the metro matter to you, and what is their stated status?</li>
</ul>
""" + COMPILED + CTA)

g("getting-around-chikhali", "locality",
  "Getting Around Chikhali: Distances from The Forestia",
  "Distances from The Forestia, Chikhali by category: transport, schools, hospitals, malls and job areas, as printed in the developer's chart.",
  ["Distances are the developer's approximate figures, grouped by category.",
   "Bus stand about 500 m, Pune-Nashik Highway about 1.6 km, airport about 23 km.",
   "Check the route and time yourself on a live map.",
   "A proposed road is not a built road."],
  """
<h2 id="distances">Distances by category</h2>
<p>The Forestia's brochure includes a location chart with rings for transport, highways, education, malls and entertainment, hospitals and industrial areas. We have grouped the readable entries below. Distances are approximate and are the developer's figures, not ours.</p>
@@DISTANCES@@
<h2 id="how-to-use">How to use these numbers</h2>
<ul>
<li>A distance in kilometres is not a travel time. In Pune the same 5 km can take 10 minutes or 40.</li>
<li>Use the Google Maps links on the other guides to test the time at your own hour.</li>
<li>Prefer places you will use weekly: your workplace, your child's school and a hospital.</li>
</ul>
<h2 id="map-links">Check a few routes</h2>
<ul>
<li>""" + ml("Talawade IT Park") + """</li>
<li>""" + ml("Bhosari MIDC") + """</li>
<li>""" + ml("DMart Moshi", "DMart Moshi Pune") + """</li>
<li>""" + ml("Sterling School Pimpri", "Sterling School Chikhali Pune") + """</li>
<li>""" + ml("Pimpri Chinchwad metro station", "Pimpri metro station Pune") + """</li>
</ul>
<h2 id="proposed">Proposed infrastructure</h2>
<p>The chart marks a proposed 90 m ring road at about 8 km. Treat anything described as proposed as potential, not fact. Ask for the source and the expected date, and compare with what you can see on the ground.</p>
<p>Continue with <a href="/blog/locality/living-in-chikhali-pune/">living in Chikhali</a> or <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas</a>.</p>
""" + COMPILED + CTA)

g("schools-colleges-and-hospitals-near-chikhali", "locality",
  "Schools, Colleges and Hospitals Near Chikhali, Pune",
  "Schools, colleges and hospitals near The Forestia, Chikhali, with the developer's distances and a checklist for choosing a school or a hospital.",
  ["The nearest schools on the developer's chart are Sterling School (about 4.5 km) and Sri Sri Ravishankar Vidya Mandir (about 5.4 km).",
   "Colleges listed include COEP, MIT, RJSPM and D.Y. Patil Medical College.",
   "The nearest hospital listed is Sainath Hospital at about 7.8 km.",
   "Visit before you decide: distance is not quality."],
  """
<h2 id="schools">Schools and colleges</h2>
<p>The Forestia's location chart lists these educational institutions, with approximate distances:</p>
<ul>
<li>""" + ml("Sterling School") + """: about 4.5 km</li>
<li>""" + ml("COEP", "COEP Pune") + """: about 5.1 km</li>
<li>""" + ml("Sri Sri Ravishankar Vidya Mandir") + """: about 5.4 km</li>
<li>""" + ml("Beacon High School") + """: about 6.3 km</li>
<li>""" + ml("Sadhu Vaswani Inter School") + """: about 8.2 km</li>
<li>""" + ml("D.Y. Patil Medical College", "D Y Patil Medical College Pimpri Pune") + """: about 9.6 km</li>
<li>""" + ml("MIT", "MIT Pune") + """: about 10 km</li>
<li>""" + ml("RJSPM", "RJSPM Pune") + """: about 11 km</li>
</ul>
<h2 id="hospitals">Hospitals</h2>
<ul>
<li>""" + ml("Sainath Hospital") + """: about 7.8 km</li>
<li>""" + ml("Accord Hospital") + """: about 8.6 km</li>
<li>""" + ml("YCM Hospital", "YCM Hospital Pimpri Pune") + """: about 9.9 km</li>
<li>""" + ml("Dr. D.Y. Patil Hospital", "Dr D Y Patil Hospital Pimpri Pune") + """: about 10 km</li>
<li>""" + ml("Aditya Birla Memorial Hospital") + """: about 11 km</li>
</ul>
<h2 id="how-to-choose-a-school">How to choose a school</h2>
<ul>
<li>Visit the campus and meet the staff; check the board, fees and admission process.</li>
<li>Ask how the school bus reaches the project and its pick-up time.</li>
<li>Speak to parents of current students.</li>
<li>Do the school run once in the morning to see the real travel time.</li>
</ul>
<h2 id="how-to-choose-a-hospital">How to choose a hospital</h2>
<ul>
<li>Check the emergency department, the specialities you need and the insurance panel.</li>
<li>Save the number and route of the nearest emergency unit before you move in.</li>
<li>For daily needs, find a pharmacy, a diagnostic lab and a general practitioner close to home.</li>
</ul>
<p>See all distances in <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a> and the <a href="/blog/locality/living-in-chikhali-pune/">area overview</a>.</p>
""" + COMPILED + CTA)

g("jobs-and-industrial-areas-near-chikhali", "locality",
  "Jobs and Industrial Areas Near Chikhali: MIDCs and IT Parks",
  "Jobs near The Forestia, Chikhali: Bhosari, Pimpri, Chinchwad, Chakan and Alandi Markal MIDCs, Talawade IT Park and Hinjewadi, with distances and a commute test.",
  ["Talawade IT Park and Bhosari MIDC are about 5 km away, per the developer's chart.",
   "Alandi Markal MIDC and Pimpri MIDC are about 6 km; Chinchwad MIDC about 8 km; Chakan MIDC about 9 km.",
   "Hinjewadi IT Park is listed at about 20 km.",
   "Test each commute at your own hours."],
  """
<h2 id="the-job-areas">The job areas on the chart</h2>
<p>The Forestia's location chart includes an industrial-area ring. These are the entries, with approximate distances from the developer:</p>
<div class="tw"><table class="tbl"><thead><tr><th>Area</th><th>Approx. distance</th></tr></thead><tbody>
<tr><td>""" + ml("Bhosari MIDC") + """</td><td>5 km</td></tr>
<tr><td>""" + ml("Talawade IT Park") + """</td><td>5 km</td></tr>
<tr><td>""" + ml("Alandi Markal MIDC") + """</td><td>6 km</td></tr>
<tr><td>""" + ml("Pimpri MIDC") + """</td><td>6 km</td></tr>
<tr><td>""" + ml("Chinchwad MIDC") + """</td><td>8 km</td></tr>
<tr><td>""" + ml("Chakan MIDC") + """</td><td>9 km</td></tr>
<tr><td>""" + ml("Hinjewadi IT Park") + """</td><td>20 km</td></tr>
</tbody></table></div>
<h2 id="who-this-suits">Who this location suits</h2>
<p>A home in Chikhali suits people who work in the Bhosari, Pimpri, Chinchwad, Talawade and Chakan industrial belt, and those who want to live within a short drive of work. If your office is at Hinjewadi, at about 20 km, test the commute carefully because the distance is much longer.</p>
<h2 id="test">How to test a commute</h2>
<ol>
<li>Choose your real workplace on Google Maps and set the departure to your usual time.</li>
<li>Check a weekday morning, evening and a rainy day.</li>
<li>Ask colleagues who live nearby how long the trip takes.</li>
<li>Ask your employer whether a company bus runs to Chikhali.</li>
</ol>
<h2 id="ask">What to ask</h2>
<ul>
<li>Where do company buses pick up near the project?</li>
<li>How does Dehu-Alandi Road behave at shift-change hours?</li>
<li>Which of the proposed roads would shorten your commute, and are they built?</li>
</ul>
<p>Read the <a href="/blog/chikhali-flat-guides/flats-near-talawade-it-park-chikhali/">flats near Talawade IT Park</a> guide and the <a href="/blog/locality/getting-around-chikhali/">full distance list</a>.</p>
""" + COMPILED + CTA)

g("flats-near-talawade-it-park-chikhali", "topic",
  "Flats Near Talawade IT Park: The Forestia, Chikhali",
  "Flats near Talawade IT Park in Chikhali, Pune: The Forestia's 2 and 3 BHK homes, the developer's distance of about 5 km, and how to test the commute.",
  ["Talawade IT Park is listed at about 5 km from The Forestia.",
   "The Forestia offers 2 BHK (741 to 779 sq ft) and 3 BHK (904 sq ft) homes.",
   "Test the commute at your own shift times.",
   "Check the total value on the cost sheet; the brochure states no possession date, so ask in writing."],
  """
<h2 id="overview">Homes near Talawade IT Park</h2>
<p>If you work at Talawade IT Park and want to live close to your office, The Forestia at Chikhali is one option. The developer's chart puts Talawade IT Park about 5 km away. The project offers 2 and 3 BHK homes and has 30+ amenities; see the <a href="/blog/the-forestia/the-forestia-overview/">overview</a>.</p>
<h2 id="commute">How to test the commute</h2>
<p>Open """ + ml("Talawade IT Park") + """ on Google Maps, set The Forestia as the starting point and your shift start as the departure time. Check the route on a weekday morning and evening, and again after rain. Do the same for the return journey. A short distance can still take long if the road is congested at shift change.</p>
<h2 id="which-home">Which home type</h2>
<ul>
<li><strong>2 BHK (741 to 779 sq ft):</strong> a single professional, a couple or a small family. See the <a href="/blog/the-forestia/2-bhk-flats-in-chikhali-pune/">2 BHK flats guide</a>.</li>
<li><strong>3 BHK (904 sq ft):</strong> a family or someone working from home. See the <a href="/blog/the-forestia/3-bhk-flats-in-chikhali-pune/">3 BHK flats guide</a>.</li>
</ul>
<h2 id="questions">Questions to ask</h2>
<ul>
<li>Does your employer run a bus that covers Chikhali?</li>
<li>Which towers are ready first, and what is the declared possession date on RERA?</li>
<li>What is the total payable, including all charges?</li>
</ul>
<p>Read more about the <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">job areas near Chikhali</a> and the <a href="/blog/locality/getting-around-chikhali/">distances by category</a>.</p>
""" + COMPILED + CTA)

g("flats-near-bhosari-midc-and-moshi", "topic",
  "Flats Near Bhosari MIDC and Moshi: The Forestia, Chikhali",
  "Flats near Bhosari MIDC and Moshi in Pune: The Forestia at Chikhali, with Bhosari MIDC at about 5 km and DMart Moshi at about 4.1 km, per the developer.",
  ["Bhosari MIDC is listed at about 5 km and DMart Moshi at about 4.1 km.",
   "The Pune-Nashik Highway is about 1.6 km from the project.",
   "2 and 3 BHK homes are offered; see the cost sheet for the total value of each.",
   "Check your own commute and daily-needs trips."],
  """
<h2 id="overview">Chikhali, between Moshi and Bhosari</h2>
<p>The Forestia is at Chikhali, with Moshi and Bhosari on the Pune-Nashik Highway side. The developer's chart lists DMart Moshi at about 4.1 km, Bhosari MIDC at about 5 km and the Pune-Nashik Highway at about 1.6 km. These numbers are the developer's and approximate.</p>
<h2 id="daily-needs">Daily needs</h2>
<p>For groceries and shopping, the chart lists DMart in Moshi (""" + ml("DMart Moshi", "DMart Moshi Pune") + """), PVR Cinema in Pimpri at about 5 km and Spine Mall at about 7.3 km. The Forestia also has retail shops on site; see the <a href="/blog/the-forestia/the-forestia-retail-shops/">retail shops guide</a>.</p>
<h2 id="work">Work</h2>
<p>Bhosari MIDC (about 5 km) is the closest industrial area on the chart, with Pimpri and Chinchwad MIDCs at about 6 and 8 km. Read <a href="/blog/locality/jobs-and-industrial-areas-near-chikhali/">jobs and industrial areas</a>.</p>
<h2 id="homes">The homes</h2>
<p>The Forestia offers 2 BHK (741 to 779 sq ft total carpet) and 3 BHK (904 sq ft) homes. See <a href="/blog/the-forestia/the-forestia-floor-plans/">home types and areas</a>.</p>
<h2 id="ask">What to ask</h2>
<ul>
<li>How does the road to the highway behave on weekday evenings?</li>
<li>What is the total payable and the declared possession date?</li>
<li>Where is the bus stand (about 500 m) and which routes use it?</li>
</ul>
""" + COMPILED + CTA)

g("flats-in-chikhali-pune", "topic",
  "Flats in Chikhali, Pune: 2 and 3 BHK at The Forestia",
  "Flats in Chikhali, Pune: The Forestia on Dehu-Alandi Road offers 2 and 3 BHK homes and retail shops, with 30+ amenities, areas and a buyer's checklist.",
  ["The Forestia offers 2 BHK (741 to 779 sq ft) and 3 BHK (904 sq ft) in Chikhali.",
   "It has 2 acres, 3 towers of 21 floors, 5 wings, 30+ amenities and 18 shops.",
   "Dehu-Alandi Road, with the Pune-Nashik Highway about 1.6 km away.",
   "Verify RERA, get a written cost sheet and test the commute."],
  """
<h2 id="overview">Flats in Chikhali</h2>
<p>Chikhali, in Pimpri-Chinchwad, is a residential area close to the industrial belt of Bhosari, Talawade and Chakan. If you are looking for a flat here, The Forestia on Dehu-Alandi Road is one new project to compare. It offers 2 and 3 BHK homes and retail shops, in 3 towers of 21 floors on 2 acres.</p>
<h2 id="the-homes">The homes</h2>
@@UNITTABLE@@
<p>Read <a href="/blog/the-forestia/2-bhk-flats-in-chikhali-pune/">2 BHK flats</a>, <a href="/blog/the-forestia/3-bhk-flats-in-chikhali-pune/">3 BHK flats</a> and the room-by-room <a href="/blog/floor-plans/">floor plan guides</a>.</p>
<h2 id="amenities">Amenities</h2>
<p>The Forestia lists 30+ amenities: a swimming pool, indoor and open-air gyms, a jungle-themed play zone, a multipurpose hall, a co-working space and a rooftop with a stargazing deck, an amphitheatre and a library. See the <a href="/blog/the-forestia/the-forestia-amenities/">amenity list</a>.</p>
<h2 id="location">Location</h2>
<p>The developer's chart lists the bus stand at about 500 m, the Pune-Nashik Highway at about 1.6 km, DMart Moshi at about 4.1 km and Bhosari MIDC and Talawade IT Park at about 5 km. See <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</p>
<h2 id="checklist">A buyer's checklist</h2>
<ul>
<li>Verify the MahaRERA registration and the declared possession date. See <a href="/blog/the-forestia/the-forestia-rera-details/">RERA details</a>.</li>
<li>Get a written cost sheet and compare on RERA flat carpet area and total payable. See <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet</a>.</li>
<li>Visit the site, test the commute and compare with two other projects.</li>
<li>Use the <a href="/blog/buying-guides/new-launch-flat-buying-checklist/">new-launch checklist</a> before you pay a token.</li>
</ul>
""" + COMPILED + CTA)
