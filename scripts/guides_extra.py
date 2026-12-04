# -*- coding: utf-8 -*-
"""Extra sections that lengthen guides with real substance (worked examples from the brochure's own numbers, checklists, questions).
Inserted before each guide's closing call to action by build_site.render_body(). Nothing here states a price, date or review."""
import re
import content as C

EXTRA = {}


def x(slug, html):
    EXTRA[slug] = html


def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def room_area(m):
    a, b = [float(v) for v in re.findall(r"[\d.]+", m)[:2]]
    return a * b * 10.764


# ------------------------------------------------------------ the four unit pages: worked numbers from each plan
for k, u in C.UNITS.items():
    rooms = [(n, ft, m, room_area(m)) for n, ft, m in u["rooms"]]
    inner = [r for r in rooms if r[0] not in ("Sit-out", "Dry balcony")]
    tot_inner = sum(r[3] for r in inner)
    big = max(inner, key=lambda r: r[3])
    liv = next(r for r in rooms if r[0] == "Living")
    beds = [r for r in inner if r[0].startswith("Bedroom")]
    out_share = (u["sit"][1] + u["dry"][1]) / u["total"][1] * 100
    uplift = (u["sale"] / u["flat"][1] - 1) * 100
    bedtxt = ", ".join(f"{r[0].lower()} about {r[3]:,.0f} sq ft ({r[2]})" for r in beds)
    x(f"{k}-sq-ft-{u['kind'].split()[0]}-bhk-flat-in-chikhali", f"""
<h2 id="more-numbers">What the room sizes add up to</h2>
<p>Adding the printed room sizes of the {u['kind']} (our arithmetic on the metric sizes, rounded) gives about {tot_inner:,.0f} sq ft of enclosed rooms, against a printed RERA flat carpet area of {u['flat'][1]} sq ft. The difference is the thickness of internal walls and small areas such as passages, which the room list does not name. The largest room is the {big[0].lower()} at about {big[3]:,.0f} sq ft ({big[2]}). The living room is about {liv[3]:,.0f} sq ft ({liv[2]}), and the bedrooms are {bedtxt}.</p>
<h2 id="more-outdoor">How much of the total is outdoor</h2>
<p>The sit-out ({u['sit'][1]} sq ft) and dry balcony ({u['dry'][1]} sq ft) together make up about {out_share:.0f}% of the total carpet area of {u['total'][1]} sq ft. They are useful, but they are not the same as indoor floor space, so compare them separately when you hold this plan against another project that quotes only a flat carpet area.</p>
<h2 id="more-sale">From carpet to sale area</h2>
<p>The plan prints a sale area of {u['sale']:,} sq ft at 40% loading, which is {uplift:.0f}% above the RERA flat carpet area. If a rate per sq ft is quoted on the sale area, it will look lower than the same price divided by the carpet area. Ask for the total payable and divide it by {u['flat'][1]} sq ft to see the rate on the area you will actually use.</p>
<h2 id="more-furniture">Test your furniture on the plan</h2>
{ul(["Measure your bed, wardrobe and sofa, and mark them on a printout at the same scale as the plan.", f"Check the door swings and the clear walking width in the living room ({liv[2]}).", "Look at where the kitchen platform, the windows and the electrical points would sit, and ask for the electrical layout.", "Check how the toilets open: into a bedroom, a passage or the living area."])}
""")

# ------------------------------------------------------------ project pages
x("the-forestia-overview", """
<h2 id="more-compare">How to compare this project with another</h2>
<p>The same few numbers decide most comparisons, so write them down for each project you visit. For The Forestia the brochure gives you the site size (2 acres), the building count (3 towers of 21 floors, 5 wings) and four unit plans. It does not give the number of homes, so ask for it: dividing 2 acres of land by the number of homes shows how much open space each household shares. Then repeat the exercise for the other project.</p>
<h2 id="more-table">A one-page comparison sheet</h2>
""" + ul(["RERA flat carpet area of the exact home, and the total carpet area with the sit-out and dry balcony.", "Total payable in writing, with every charge listed.", "Declared possession date on MahaRERA, and the wing's place in the build order.", "Number of homes per floor and per lift lobby.", "Distance to the places you visit every week, tested on a map at your own hours.", "Amenities that will be ready at possession, and what is chargeable."]) + """
<h2 id="more-walk">A suggested order for your research</h2>
""" + ol(["Read the <a href='/blog/the-forestia/the-forestia-floor-plans/'>floor plans guide</a> and pick the home type.", "Ask for the cost sheet and registration number, then read the <a href='/blog/the-forestia/the-forestia-rera-details/'>RERA page</a>.", "Visit the site using the <a href='/blog/chikhali-flat-guides/the-forestia-site-visit-checklist/'>site visit checklist</a>.", "Test the budget with the <a href='/blog/calculators/home-loan-emi-calculator/'>EMI calculator</a>."]))

x("the-forestia-price-and-cost-sheet", """
<h2 id="more-example">A worked example with made-up numbers</h2>
<p>The figures below are an illustration of method only. They are not a Forestia price. Suppose a cost sheet quotes an agreement value of ₹60,00,000 for a home whose RERA flat carpet area is 649.2 sq ft, and the sale area printed on the plan is 1,037.4 sq ft. Divided by the sale area the rate looks like ₹5,783 a sq ft; divided by the RERA flat carpet area it is ₹9,242 a sq ft, which is 60% higher. Both are the same price. That is why two projects can only be compared on the same area.</p>
<h2 id="more-extras">Charges that sit outside the agreement value</h2>
""" + ul(["Stamp duty and registration, whose rates are set by the state and can change.", "GST, where it applies to the stage of the building.", "Parking, if it is charged separately.", "Club, amenity and maintenance deposits.", "Society formation, legal and documentation charges.", "Interiors, which are usually extra."]) + """
<h2 id="more-written">Get it in writing</h2>
<p>Ask the sales team to put the agreement value, every extra charge and the payment schedule on one sheet with the unit number, the floor and the area it is based on. Then enter the lines into the <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a> to see the total and the rate on the area you choose.</p>""")

x("the-forestia-floor-plans", """
<h2 id="more-reading">Reading a plan in five steps</h2>
""" + ol(["Find the title block and the unit number: it tells you which home the drawing belongs to.", "Read the area table at the bottom: RERA flat carpet, sit-out, dry balcony, total carpet and sale area.", "Walk the plan from the entrance: where do you enter, and what do you see first?", "Mark the doors, windows and the toilets that open into bedrooms.", "Compare room sizes with your furniture."]) + """
<h2 id="more-which">Which plan for which household</h2>
<p>The smaller 2 BHK plans (741 and 744 sq ft total carpet) suit a couple or a small family; the 779 sq ft plan adds a longer second bedroom and a slightly larger kitchen; the 903 to 904 sq ft 3 BHK adds a third bedroom for children, parents or a home office. Read the room tables on each plan page before you decide, because two plans of similar size can distribute their area quite differently.</p>
<h2 id="more-ask">Questions to ask about the plan</h2>
""" + ul(["Is the plan I am shown the exact layout of my flat, and does it mirror?", "Are the sizes before or after plaster and tiling?", "Which floors and wings have this plan?", "Are there any columns or pipe ducts that the drawing does not show?"]))

x("the-forestia-rera-details", """
<h2 id="more-steps">What to read once you have the registration</h2>
""" + ol(["Confirm that the promoter names match the brochure and your agreement.", "Read the proposed date of completion and any extension.", "Compare the carpet areas on the registration with the printed unit plans.", "Check the number of buildings and units, and whether the registration covers all three towers.", "Read the stated bank account for the project, which is where your instalments should go.", "Check for complaints or orders recorded against the project or the promoter."]) + """
<h2 id="more-why">Why RERA matters to you</h2>
<p>A registration puts the promoter's declared plans, areas and dates on a public record, and the law requires that project money be handled through a designated account. It does not guarantee delivery, but it gives you a document to hold the promoter to. A buyer who has read it can spot differences between the brochure and the record before paying.</p>
<h2 id="more-agreement">From registration to agreement</h2>
<p>Before you sign the agreement for sale, check that the area, the price, the payment schedule, the possession date and the amenities in it match the registration and the cost sheet. Ask a lawyer to read it with you.</p>""")

x("the-forestia-amenities", """
<h2 id="more-prioritise">How to rank the amenities for your household</h2>
<p>Thirty-plus amenities do not all matter equally. List the five you expect to use at least weekly and weigh them first. A family with young children will look at the play zones and the pool; a working couple may value the co-working space and the gym; senior residents will look at the walkway and seating. Ask which of your five are ready at possession.</p>
<h2 id="more-cost">Amenities have running costs</h2>
<p>A pool, a clubhouse, lifts, a sewage treatment plant and security staff all cost money every month, which is met from maintenance charges. Ask for the expected monthly maintenance per sq ft, what it covers and how much deposit is taken. The brochure marks EV charging as chargeable; ask which other facilities are charged on use.</p>
<h2 id="more-visit">Check them on a visit</h2>
""" + ul(["Ask to see the amenity plan and where each facility sits relative to your wing.", "Check whether noisy areas such as the amphitheatre or play zone are far from the bedrooms.", "Compare the rendered amenities with what is already built on site."]))

x("2-bhk-flats-in-chikhali-pune", """
<h2 id="more-choose">Choosing between the three 2 BHK plans</h2>
<p>The brochure prints three 2 BHK plans with total carpet areas of 741, 744 and 779 sq ft. The first two are nearly the same, and the 779 sq ft plan has a wider second bedroom and a larger kitchen. The extra 35 to 38 sq ft is mostly in those rooms and the sit-out, so compare the room tables in the <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK floor plans guide</a> before you pay a premium for it.</p>
<h2 id="more-who">Who a 2 BHK here suits</h2>
""" + ul(["A couple or a small family that wants a compact home close to an industrial area job.", "A first-time buyer who prefers a smaller loan.", "A buyer who wants a home with a sit-out and a dry balcony for utilities."]) + """
<h2 id="more-outgrow">Will you outgrow it?</h2>
<p>If you expect a child, a parent moving in or a work-from-home setup within a few years, test the 3 BHK as well. The <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK versus 3 BHK guide</a> sets the two side by side.</p>""")

x("3-bhk-flats-in-chikhali-pune", """
<h2 id="more-space">What the third bedroom changes</h2>
<p>The 3 BHK plan prints a total carpet area of 903.9 sq ft and an RERA flat carpet area of 813.8 sq ft, against 649 to 687 sq ft for the 2 BHK plans. That is roughly 127 to 165 sq ft more flat carpet area, much of it in the third bedroom (about 10'5" × 10'0") and a larger dining area. The living room is about the same width as in the 2 BHK plans.</p>
<h2 id="more-who">Who a 3 BHK suits</h2>
""" + ul(["A family with two children who need separate rooms.", "A joint family with a parent in the house.", "Someone who works from home and needs a door they can close."]) + """
<h2 id="more-test">Questions to settle before you book</h2>
""" + ul(["Which wings and floors have the 3 BHK, and how many are there?", "What is the total payable, and how does it compare per sq ft of RERA flat carpet area with the 2 BHK?", "How many toilets are attached to bedrooms, and how many are common?"]))

x("the-forestia-retail-shops", """
<h2 id="more-resident">What shops mean for residents</h2>
<p>A retail street at the foot of the towers can bring daily needs close, such as groceries, pharmacy or a salon, depending on who takes the shops. It also brings footfall, delivery vehicles and evening noise. Ask which shop uses are planned or restricted, what the operating hours will be and how the shop entrances are separated from the residential entrance.</p>
<h2 id="more-investor">If you are looking at a shop as an investment</h2>
""" + ul(["Ask for the carpet area, the saleable area and the loading, because the brochure notes shop areas differently from homes.", "Ask the total payable and the expected maintenance charge for commercial units.", "Compare the frontage, the corner positions and the visibility from Dehu-Alandi Road.", "Check how many shops there are (the layout shows 18) and what the competing retail nearby looks like.", "Do not rely on any rental figure that is not in writing."]) + """
<h2 id="more-visit">On a visit</h2>
<p>Stand on the road and look at the frontage the way a customer would. Check parking for visitors and where delivery vehicles will stop.</p>""")

# ------------------------------------------------------------ buying guides
x("2-bhk-vs-3-bhk-the-forestia", """
<h2 id="more-decide">A simple decision rule</h2>
<p>Decide on who will live in the home five years from now, not only today. If the answer includes another child, a parent or a home office, the 3 BHK's extra bedroom is likely to earn its cost. If the household stays at two or three people and you want the smaller loan, the 2 BHK is the sensible choice, and the 779 sq ft plan gives the most room within it.</p>
<h2 id="more-numbers">The numbers side by side</h2>
""" + ul(["2 BHK: 741 to 779 sq ft total carpet, 649 to 687 sq ft RERA flat carpet.", "3 BHK: 903 to 904 sq ft total carpet, 814 sq ft RERA flat carpet.", "The 3 BHK adds roughly 127 to 165 sq ft of RERA flat carpet area, mostly as the third bedroom."]) + """
<h2 id="more-money">Compare the money the same way</h2>
<p>Get both cost sheets and divide each total payable by its RERA flat carpet area. If the 3 BHK costs a similar rate per sq ft, the extra room is priced fairly; if the rate is much higher, ask why. Then use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> to see the monthly difference.</p>""")

x("how-to-read-a-flat-cost-sheet", """
<h2 id="more-check">A quick audit of any cost sheet</h2>
""" + ol(["Check the unit number, floor, wing and area at the top match the plan you were shown.", "See which area the rate is applied to: sale area, RERA flat carpet or total carpet.", "Add up the lines yourself and compare with the total.", "Look for lines that are 'to be paid at possession' and not in the total.", "Ask what is included in parking and whether it is covered or open.", "Check the payment schedule against construction stages."]) + """
<h2 id="more-compare">Comparing two cost sheets</h2>
<p>Put the two sheets side by side with the same lines: base price, extras, taxes, charges, total. If one project has a line the other lacks, ask what it covers. Use the <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a> to total each.</p>
<h2 id="more-red">Red flags</h2>
""" + ul(["A rate quoted without saying which area it applies to.", "A total that changes between conversations.", "Pressure to pay a token before you have seen the sheet in writing."]))

x("new-launch-flat-buying-checklist", """
<h2 id="more-order">The order to do things in</h2>
""" + ol(["Shortlist the project and read its plans.", "Get the cost sheet and the registration number in writing.", "Verify the registration on MahaRERA.", "Visit the site at your own commute hours.", "Check your loan eligibility.", "Read the agreement draft with a lawyer.", "Only then pay the token or booking amount."]) + """
<h2 id="more-token">About the token</h2>
<p>Ask exactly what the token is for, whether it is refundable and until when, and get a receipt that names the unit. Avoid paying before you have the registration number and the cost sheet.</p>
<h2 id="more-docs">Documents to ask for</h2>
""" + ul(["MahaRERA registration certificate.", "Approved plan and commencement certificate.", "Title documents and the promoter's ownership papers, to be reviewed by a lawyer.", "Draft agreement for sale.", "Bank approvals list for home loans."]))

# ------------------------------------------------------------ floor-plan guides
x("2-bhk-floor-plans-the-forestia", """
<h2 id="more-summary">The three plans in a table</h2>
<p>Total carpet area 741, 744 and 779 sq ft; RERA flat carpet 649.2, 651.5 and 686.6 sq ft. The first two share almost the same rooms and differ by a few inches in the living room and sit-out. The third changes the proportions: a wider bedroom (about 12'11" × 10'9") and a larger kitchen (about 8'4" × 10'3").</p>
<h2 id="more-pick">How to pick</h2>
""" + ul(["If a larger bedroom matters more than the lowest price, look at the 779 sq ft plan.", "If you want the smallest option, the 741 sq ft plan is the compact one.", "Check which wings and floors each plan sits on before you fall for one."]))

x("3-bhk-floor-plan-the-forestia", """
<h2 id="more-rooms">How the area is shared</h2>
<p>The three bedrooms measure about 10'0" × 10'6", 10'0" × 10'0" and 10'5" × 10'0", so they are close in size; none is a clearly larger master suite. If you want a master bedroom with a wardrobe wall, check how the furniture fits in the largest room. The dining area is about 8'5" × 7'6" and the kitchen about 8'0" × 9'0".</p>
<h2 id="more-toilets">Toilets</h2>
<p>The plan prints two toilets of about 4'1" × 7'1" and a third of about 6'0" × 4'1". Ask which toilet attaches to which bedroom, because it changes the privacy of the layout.</p>
<h2 id="more-ask">Questions to ask</h2>
""" + ul(["Which wings and floors have this plan?", "Is there a mirrored version?", "Which windows are on which side, and which way do they face?"]))

x("typical-floor-layout-the-forestia", """
<h2 id="more-how">How to read the drawing</h2>
""" + ol(["Find the lift lobby and stair cores first: they show how many homes share each core.", "Count the homes in your wing and note which are corner flats.", "Find the fire towers and refuge floors (the 7th, 12th and 17th).", "Check the position of your flat relative to the lifts for noise and privacy."]) + """
<h2 id="more-why">Why the layout matters</h2>
<p>Two flats of the same area can feel very different depending on whether they sit next to the lift, at the end of a corridor or on a corner with two sides open. The layout also shows where the common walkway runs, so you can see how much of the floor is shared. Ask for the layout of your exact floor, not only the typical one.</p>
<h2 id="more-questions">Questions to ask</h2>
""" + ul(["How many lifts serve each wing, and how many are fire lifts?", "Which homes share a wall with the lift shaft?", "What is the floor-to-floor height?"]))

x("carpet-area-vs-flat-carpet-the-forestia", """
<h2 id="more-practice">Why this matters in practice</h2>
<p>Think of three numbers for one flat: the RERA flat carpet area (the usable inside floor, measured wall to wall), the total carpet area (that plus the sit-out and dry balcony) and the sale area (the total multiplied by 1.4). A price of ₹X looks cheapest when divided by the biggest number. Always compare projects on the number you can stand on indoors, the RERA flat carpet area.</p>
<h2 id="more-check">A three-line test</h2>
""" + ol(["Write down the three areas for the flat from its plan.", "Ask which one the rate is applied to.", "Divide the total payable by the RERA flat carpet area and note it."]))

# ------------------------------------------------------------ amenity guides
x("swimming-pool-gyms-and-clubhouse-the-forestia", """
<h2 id="more-cost">What these facilities cost to run</h2>
<p>A pool needs filtration, cleaning and trained staff, and a gym needs equipment service and a trainer if there is one. These costs are normally part of the monthly maintenance, so a project with many facilities has higher running charges than one with few. Ask for the expected maintenance per sq ft and what it covers.</p>
<h2 id="more-visit">What to look for on a visit</h2>
""" + ul(["Whether the pool and gym are ready or only shown in renders.", "Changing rooms, showers and drainage near the pool.", "Ventilation and daylight in the indoor gym.", "How many people the clubhouse can hold at once."]))

x("rooftop-amenities-the-forestia", """
<h2 id="more-wind">Weather and comfort on a rooftop</h2>
<p>A rooftop of a 21-floor tower is exposed to wind, sun and rain. Ask about shade, wind protection, the surfaces underfoot and drainage. A stargazing deck is only useful if the lighting nearby is low and the deck is open in the evening.</p>
<h2 id="more-access">Access and management</h2>
""" + ul(["Is the rooftop shared by all three towers or only one?", "Who controls the keys and the opening hours?", "Is there a lift to the rooftop level and a fire exit?", "How many people may use the amphitheatre at once?"]))

x("kids-play-and-family-spaces-the-forestia", """
<h2 id="more-age">Different ages, different needs</h2>
<p>Toddlers need soft surfaces, low equipment and a fenced area close to where adults can sit. School-age children need space to run and a place to ride a cycle. Teenagers want a sports area or a quiet place to sit. Ask how the play zones are divided by age and where each sits relative to the towers.</p>
<h2 id="more-safety">Safety checks</h2>
""" + ul(["Surface under the equipment.", "Shade and drinking water nearby.", "Fencing between play areas and roads or parking.", "Lighting for the evening.", "CCTV coverage of the play areas."]))

x("wellness-gardens-and-yoga-the-forestia", """
<h2 id="more-landscape">Ask about the landscape plan</h2>
<p>The project's theme is forest-style living, so the planting matters. Ask for the landscape plan, the list of tree species, their size at handover and who will maintain them. Young trees take years to give shade, so what you see at possession will differ from the renders.</p>
<h2 id="more-use">Using the spaces</h2>
""" + ul(["Early morning light for yoga and walking.", "Quiet away from the road.", "Seating for older residents along the walkway.", "A paved acupressure path should be cleaned and kept dry."]))

x("safety-and-utilities-the-forestia", """
<h2 id="more-questions">Questions to ask about utilities</h2>
""" + ul(["How is the DG backup billed, and what does it cover?", "How are EV charging points metered?", "Is the STP treated water reused for gardens and flushing?", "When will piped gas be live, and what is the connection charge?", "How is garbage segregated and collected?"]) + """
<h2 id="more-safety">Security in practice</h2>
<p>Security works through people and process, not only cameras. Ask about guard numbers per shift, visitor logging, delivery handling and how the video door phone connects to the gate. Also ask who owns the CCTV recordings and how long they are kept.</p>""")

# ------------------------------------------------------------ locality and topic guides
x("living-in-chikhali-pune", """
<h2 id="more-day">A day in Chikhali, as the chart suggests</h2>
<p>With the bus stand at about 500 m, a morning start could be a short walk to the stop, a drive to Bhosari MIDC or Talawade IT Park at about 5 km, and an evening shop at DMart in Moshi at about 4.1 km. These are the developer's approximate distances, so treat this as a way to think about your own routine, not as a travel-time promise. Test each trip on a map at the hour you would make it.</p>
<h2 id="more-compare">Compare with other places</h2>
<p>If you work at Hinjewadi (about 20 km on the chart), a home closer to it will cut the commute; if you work in the Pimpri-Chinchwad belt, Chikhali is much closer. Choose the place by your own two or three most frequent destinations.</p>""")

x("getting-around-chikhali", """
<h2 id="more-example">A worked example with an assumption</h2>
<p>As an illustration only, suppose peak-hour traffic averages 20 km/h. Then 5 km takes about 15 minutes, 8 km about 24 minutes and 20 km about an hour. The real speed will differ by road and hour, so replace the assumption with a test drive on a weekday morning. The point is that a distance in kilometres roughly triples the time in congested traffic compared with the figure you see on an empty road.</p>
<h2 id="more-what">What to test</h2>
""" + ul(["The route from the project to the highway at 9 am and 6 pm.", "The route to your workplace with a real departure time.", "The route to the nearest hospital in the evening.", "The walk to the bus stand."]))

x("schools-colleges-and-hospitals-near-chikhali", """
<h2 id="more-time">Distance is not the whole story</h2>
<p>A school at 4.5 km on the chart can mean a 15-minute trip or a 40-minute one depending on the road and the hour. Ask the school whether it runs a bus to Chikhali and what time the first pick-up is. For a hospital, the nearest is not always the right one: look at emergency services and specialities.</p>
<h2 id="more-list">What to ask a school</h2>
""" + ul(["Board, medium and fee structure.", "Bus routes and timings.", "Student-teacher ratio and activities.", "Admission process and waiting lists."]))

x("jobs-and-industrial-areas-near-chikhali", """
<h2 id="more-shifts">Shift work and the commute</h2>
<p>MIDC jobs often start early or end late, when public transport is thinner. If you work shifts, check the last bus, company transport and the safety of the route at night. A short distance that is easy by day may be harder at 11 pm.</p>
<h2 id="more-plan">Questions for your employer</h2>
""" + ul(["Does the company run a bus through Chikhali, and where does it pick up?", "Is there a housing or conveyance allowance?", "Is hybrid or work-from-home available on some days?"]))

x("flats-near-talawade-it-park-chikhali", """
<h2 id="more-hybrid">If you work hybrid</h2>
<p>A hybrid schedule changes the calculation: on office days a short drive matters, on home days a workspace matters. The brochure lists a co-working space among the amenities, which could help on home days. Ask where it is, how many seats it has and whether use is free.</p>
<h2 id="more-compare">Compare two or three projects</h2>
""" + ul(["Test the same commute from each one.", "Compare total payable per sq ft of RERA flat carpet area.", "Compare possession dates on the registration."]))

x("flats-near-bhosari-midc-and-moshi", """
<h2 id="more-areas">Moshi, Bhosari and Chikhali compared</h2>
<p>These areas lie along the same corridor, so a flat in one can serve a job in another. The practical differences are the road you take and the daily conveniences nearby. Ask residents which stretch of road backs up and at what hour.</p>
<h2 id="more-check">What to check</h2>
""" + ul(["The route to the highway at peak hours.", "Where the nearest hospital and pharmacy are.", "Where school buses stop.", "Whether the area floods or waterlogs in heavy rain."]))

x("flats-in-chikhali-pune", """
<h2 id="more-why">Why people look at Chikhali</h2>
<p>Chikhali sits close to large employment areas, which makes the daily commute shorter for people who work there. It is also a developing residential area, so infrastructure, roads and daily conveniences vary from lane to lane. Judge the specific address, not the area name.</p>
<h2 id="more-budget">Working out your budget</h2>
<p>Use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> with the total payable from your written cost sheet, and the <a href="/blog/chikhali-flat-guides/home-loan-checklist-for-a-chikhali-flat/">home loan checklist</a> to prepare your documents.</p>""")

x("home-loan-emi-calculator", """
<h2 id="more-scenarios">Three scenarios to try</h2>
""" + ul(["Keep the price and rate the same and change the tenure from 15 to 25 years: the EMI falls but the total interest rises.", "Keep the tenure the same and change the rate by one percentage point: see how much it moves the EMI.", "Raise the down payment by five percentage points: see how it lowers the EMI and the interest."]) + """
<h2 id="more-limits">What the calculator cannot do</h2>
<p>It does not include processing fees, insurance, floating-rate changes or part payments. For an under-construction flat, banks usually release money in stages, so the EMI in the early months may be only on the amount released, with the full EMI starting later. Ask your lender how it works.</p>""")

x("total-flat-cost-calculator", """
<h2 id="more-example">A method example with made-up numbers</h2>
<p>As an illustration only: base price ₹60,00,000, parking ₹3,00,000, club and deposits ₹2,00,000 and registration and stamp duty ₹4,00,000 add up to ₹69,00,000. Divided by 649.2 sq ft this is about ₹10,628 a sq ft. These numbers are not a Forestia quote. Use your own cost sheet, then run the same sum for the other projects you are comparing.</p>
<h2 id="more-tips">Tips</h2>
""" + ul(["Use the same area for every project.", "Add interiors and moving costs separately.", "Keep a reserve for charges that appear at possession."]))


# ================================================================ second batch: guides that were still under 500 words
def add(slug, html):
    EXTRA[slug] = EXTRA.get(slug, "") + html


add("the-forestia-possession-date", """
<h2 id="more-why">Why the date matters more than it seems</h2>
<p>The possession date decides how long you pay rent and an EMI together, when your pre-EMI period ends and when you can move in. Every extra month of delay means another month of rent on top of your EMI, so treat the date as part of the price. Ask yourself how many months you can carry both payments if the date moves.</p>
<h2 id="more-compare">Compare the date with what you see</h2>
<p>On a visit, compare the declared date with the stage of the building: how many floors of each tower are cast, whether the structure of the wing you want has begun, and whether the finishing trades are on site. A project cannot hand over in months if the structure is still rising. Ask the sales team for the construction-stage photographs and the date of the last stage certificate.</p>
<h2 id="more-written">Putting it in writing</h2>
""" + ul(["The declared completion date on the registration, with any extension.", "The date in the agreement for sale, which should not be later than the registration date.", "What the agreement says about interest or refund for delay.", "The date from which maintenance becomes payable."]) + """
<h2 id="more-after">After possession</h2>
<p>Before you accept the keys, inspect the flat against the plan, check that the carpet area is as printed, test the fittings, taps and electrical points and note defects in writing. Ask when the occupancy certificate will be issued and when the society will be formed, since both affect your documents and loan.</p>""")

add("the-forestia-site-visit-checklist", """
<h2 id="more-questions">Questions to ask the sales team</h2>
""" + ol(["What is the total payable for my exact flat, including every charge?", "What is the MahaRERA registration number and the declared date?", "Which wings are launched, and which are in the first phase?", "How many homes are there in each tower?", "What maintenance charge do you estimate, and when does it start?", "Which banks have approved the project?"]) + """
<h2 id="more-notes">What to write down</h2>
<p>Make a note of the name of the person you spoke to and what they promised, because sales conversations are easy to misremember. Photograph the model flat, the display boards and the site boards at the gate (which usually show the registration number). If a promise matters to you, ask for it in writing.</p>
<h2 id="more-second">The second visit</h2>
<p>If you are serious, visit again at another hour and bring a family member who was not there the first time. Use the second visit to check the noise level, the road and the lift lobby, and to read the agreement draft. A decision made after two visits is usually better than one made in a single sales presentation.</p>
<h2 id="more-compare">Compare, do not commit on day one</h2>
<p>Visit at least two other projects on the same corridor using the same checklist, and compare the answers. If a sales person insists the offer ends today, ask for it in writing and take a day to think.</p>""")

add("home-loan-checklist-for-a-chikhali-flat", """
<h2 id="more-stages">How an under-construction loan works</h2>
<p>For an under-construction flat the lender usually pays the builder in stages linked to construction, and you pay interest only on the amount released until the final instalment (often called pre-EMI). Ask your lender how it works, because the EMI you pay in the first year can be lower than the full EMI that follows. Use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> for the full-loan figure.</p>
<h2 id="more-eligibility">What lenders look at</h2>
""" + ul(["Income stability and the type of employment.", "Credit score and repayment history on existing loans.", "The ratio of your total EMIs to take-home income.", "The project's legal standing and approvals, and the builder's track record.", "The loan-to-value limit, which decides how much you need as a down payment."]) + """
<h2 id="more-prepare">Preparing before you apply</h2>
<p>Check your credit report for errors, close small unused credit lines and avoid applying to many lenders at once, since each enquiry can leave a mark. Keep a copy of every document in one folder. Ask the sales team whether the developer has tie-ups with banks, then still compare at least two other offers on your own.</p>""")

add("flats-near-bhosari-midc-and-moshi", """
<h2 id="more-days">Planning your week</h2>
<p>For a household living in Chikhali and working in Bhosari MIDC, the key trips are the daily commute, the weekly grocery run to a store such as DMart at Moshi (about 4.1 km on the developer's chart) and the occasional trip to a mall or cinema at Pimpri. Plot all three on a map from the project's address and count how many fall inside the time you are happy to spend. If a place you visit weekly is more than half an hour away at peak time, rethink.</p>
<h2 id="more-future">Look at what is proposed, carefully</h2>
<p>The chart marks a proposed 90 m ring road at about 8 km. Proposed projects can improve connectivity, but they may be delayed or changed, so do not pay a premium for a road that does not exist yet. Look at the roads that do exist and use them as your test.</p>
<h2 id="more-homes">Which home for which household</h2>
<p>A 2 BHK of 741 to 779 sq ft total carpet suits most single-income or dual-income couples working in the corridor; the 3 BHK of 903 to 904 sq ft suits families with children. See the <a href="/blog/the-forestia/the-forestia-floor-plans/">floor plans</a> for the room sizes.</p>""")

add("flats-near-talawade-it-park-chikhali", """
<h2 id="more-routes">Testing the route properly</h2>
<p>Use a map app and set the start as the project and the end as your office gate, then check the estimated time at your real start time on a Monday morning, a Wednesday evening and a Friday evening. Write down the three numbers and the longest of them. Repeat it with the other flats you are considering, so you compare like with like.</p>
<h2 id="more-shuttle">Company transport</h2>
<p>Many IT parks run shuttle services along main roads. Ask your HR team whether a route covers Dehu-Alandi Road and where the nearest pick-up is. A reliable shuttle changes the value of a flat's location much more than a few kilometres of distance.</p>
<h2 id="more-life">Beyond the commute</h2>
<p>Look at the daily needs close to the home too: the bus stand at about 500 m on the chart, the retail shops on site and the hospitals and schools listed in the <a href="/blog/locality/schools-colleges-and-hospitals-near-chikhali/">schools and hospitals guide</a>.</p>""")

add("jobs-and-industrial-areas-near-chikhali", """
<h2 id="more-kinds">Different kinds of job areas</h2>
<p>The chart lists industrial estates (MIDCs) at Bhosari, Pimpri, Chinchwad, Chakan and Alandi Markal and an IT park at Talawade, plus the larger Hinjewadi IT Park. Factories, engineering units and warehouses often work in shifts, while IT parks usually follow office hours. The type of job decides which hours your commute falls in.</p>
<h2 id="more-income">Matching the home to a household budget</h2>
<p>When both partners work in nearby areas, the commute saving can offset a higher EMI. Add up your monthly transport costs now and estimate them from Chikhali, then use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> to see what you can afford.</p>
<h2 id="more-grow">If your job changes</h2>
<p>A home is a long commitment and jobs change. Check how far the other job areas on the chart are from the project; being within about 10 km of several of them gives you more options if you move jobs.</p>""")

add("schools-colleges-and-hospitals-near-chikhali", """
<h2 id="more-colleges">Colleges and higher education</h2>
<p>The chart lists COEP (about 5.1 km), D.Y. Patil Medical College (about 9.6 km), MIT (about 10 km) and RJSPM (about 11 km). If a child may study in one of them in future, test the route and ask about hostel and transport options. Many students use buses or two-wheelers, so check the road and the last bus time.</p>
<h2 id="more-hospital">Emergency planning</h2>
<p>Before you move in, save the number of the nearest emergency department, check which hospitals accept your health insurance and ask the society about ambulance access to the towers. Remember that the nearest hospital on the chart (about 7.8 km) is a trip of unpredictable length in traffic, so keep a basic first-aid kit and know the quickest route.</p>
<h2 id="more-compile">Check admissions early</h2>
<p>Admissions to popular schools can close months before the year starts, and some give priority to children living within a certain radius. Ask each school what its rule is and whether your address will qualify.</p>""")

add("total-flat-cost-calculator", """
<h2 id="more-compare">Comparing projects with the calculator</h2>
<p>Run the calculator once per project, using the same area each time. Put the results in a small table: total payable, rate per sq ft of RERA flat carpet area, possession date and key amenities. Then judge them on the table, not on the headline price. A project that looks cheaper may leave out parking or a deposit that another includes.</p>
<h2 id="more-hidden">Hidden costs to look for</h2>
""" + ul(["Legal and documentation fees that appear at agreement stage.", "Share certificate and society formation charges.", "Maintenance paid in advance for 12 months or more.", "Electricity and water meter deposits.", "Interior work and furniture."]))

add("the-forestia-brochure", """
<h2 id="more-sections">Reading each section critically</h2>
<p>The renders show the project at its best, so look at the shadows, the planting and the road, and ask what is actual construction and what is landscaping that will grow over time. The amenity lists are promises, so ask which are in the first phase. The location chart shows distances in straight lines or road kilometres; ask which, and test the route on a map yourself.</p>
<h2 id="more-share">When you share it</h2>
<p>If you use the brochure to discuss the project with family, share the plan pages and area tables, because those are the pages that decide your daily life. Keep a copy of the version you were given, since marketing material can change between launches.</p>""")

add("wellness-gardens-and-yoga-the-forestia", """
<h2 id="more-routine">Fitting these spaces into a routine</h2>
<p>A garden is worth what you use. An early-morning walker wants a safe loop with lighting, a yoga practitioner wants a level shaded spot and an older resident wants seats at regular intervals. List the three things you would actually do and ask whether the plan supports them. If the walking track is only a short loop, ask how many laps make a kilometre.</p>
<h2 id="more-care">Who looks after it</h2>
<p>Landscaping needs gardeners, water and replanting, and these are paid from maintenance. Ask whether a landscape contractor is appointed and for how long, and what happens to the garden when the builder hands over to the society.</p>""")

add("kids-play-and-family-spaces-the-forestia", """
<h2 id="more-rules">Rules and etiquette</h2>
<p>Shared play areas work better with simple rules: timings, supervision for small children, no bicycles on the toddler area and no ball games near windows. Ask whether the society will have a committee that sets rules, and how conflicts are handled. A good play area depends on the community as much as on the equipment.</p>
<h2 id="more-extra">Spaces beyond the play area</h2>
<p>The multipurpose hall, the guest room and the gazebo serve family events, and the co-working space and library give older children a place to study. Ask which of these can be booked, how far ahead and at what charge.</p>""")

add("new-launch-flat-buying-checklist", """
<h2 id="more-risks">Risks specific to a new launch</h2>
<p>A new launch means the building is not yet built, so you buy from a plan. The main risks are delay, a change in specification and a change in area, and the main protections are the registration, the agreement and your own inspections. Read how the agreement treats each of them and keep every written promise.</p>
<h2 id="more-compare">A scorecard</h2>
""" + ul(["Registration verified: yes or no.", "Total payable in writing: yes or no.", "Possession date declared: yes or no.", "Agreement draft read by a lawyer: yes or no.", "Loan pre-approved: yes or no."]) + "<p>If any answer is no, delay the token until it is yes.</p>")

add("home-loan-emi-calculator", """
<h2 id="more-income">Reading the income figure</h2>
<p>The calculator shows a monthly income at which the EMI equals 40% of take-home pay. It is a rule of thumb, not a lender's decision. Use it to see whether a price is realistic and then ask a lender for the actual eligibility, which also looks at your other loans and your credit history.</p>
<h2 id="more-reserve">Keep a reserve</h2>
<p>Even if the EMI fits, keep an emergency fund of several months of expenses and EMIs. A rate rise or a job gap is easier to survive with a reserve.</p>""")

add("typical-floor-layout-the-forestia", """
<h2 id="more-numbers">Numbers worth noting from the drawing</h2>
<p>The drawing marks the 7th, 12th and 17th floors as refuge floors, which are spaces for people to wait during a fire. Ask whether your floor is one of them and whether its layout differs from the typical one.</p>
<h2 id="more-privacy">Privacy and noise</h2>
<p>Flats near the lift lobby get more footfall noise, and flats at the end of a corridor are quieter. Ask for the floor plan of your exact floor and compare the position of your door with the lifts and stairs.</p>""")

add("rooftop-amenities-the-forestia", """
<h2 id="more-evening">When it will be used</h2>
<p>A rooftop amphitheatre and a stargazing deck are evening spaces, so ask about the closing time and the rule on music. A library and co-working space are daytime spaces, so ask about the opening hours, the number of seats and whether Wi-Fi is provided. A toddler play area on a roof needs a high parapet and a secure door.</p>""")

add("swimming-pool-gyms-and-clubhouse-the-forestia", """
<h2 id="more-rules">Rules to ask about</h2>
""" + ul(["Pool timings, swimwear rules and guest policy.", "Age limits for the gym and for the pool.", "Whether there is a lifeguard and a first-aid kit.", "Whether the clubhouse can be booked for private events, and the charge."]))

add("the-forestia-retail-shops", """
<h2 id="more-law">Check the approvals</h2>
<p>If you are considering a shop, ask for the shop's registration or the project's commercial registration details, the permitted uses and the carpet area in the plan. Verify the details on MahaRERA the way you would for a home.</p>""")

add("the-forestia-amenities", """
<h2 id="more-phase">Ask about phasing</h2>
<p>In a multi-tower project, amenities are often built in phases. Ask whether the pool, the clubhouse and the rooftop will be ready when the first tower is handed over, or only after later towers are complete. A written commitment is better than a verbal one.</p>""")

add("safety-and-utilities-the-forestia", """
<h2 id="more-maintenance">Utilities and maintenance charges</h2>
<p>Utilities such as the sewage treatment plant, DG sets, solar heating and EV charging need regular servicing and are met from maintenance. Ask for the expected monthly maintenance, what it covers and whether there is a sinking fund. This is a number that affects your monthly budget as much as the EMI.</p>""")


add("total-flat-cost-calculator", """
<h2 id="more-limit">What this calculator does not know</h2>
<p>It adds only what you type. It does not know the current stamp duty, the GST position for the stage of the building or any offer the developer may run. Treat its total as a check on the cost sheet you were given, not as a quote, and ask the sales team to explain any line you cannot match.</p>""")

add("home-loan-checklist-for-a-chikhali-flat", """
<h2 id="more-after">After the sanction letter</h2>
<p>Read the sanction letter for the amount, the rate type, the tenure, the fees and the conditions. Check that the disbursement plan matches the payment schedule in your agreement, and keep copies of every receipt and demand letter. If anything is unclear, ask the lender in writing before you sign.</p>""")
