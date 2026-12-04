# -*- coding: utf-8 -*-
"""More buying and floor-plan guides (scheduled release, see blog_schedule.json).
Facts come only from the brochure unit plans and the developer's cost sheet; arithmetic is ours and is labelled as such.
No possession date, review, discount or claim that the sources do not give."""
import content as C
from content import g, CTA, inr

U = C.UNITS
P741, P744, P904 = 6420384, 6446256, 7826096
PS741 = round(P741 / 741)
PS904 = round(P904 / 904)
RERA = C.RERA_NO
MAHA = '<a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener">MahaRERA website</a>'


def rooms(k):
    return {n: (ft, m) for n, ft, m in U[k]["rooms"]}


# ------------------------------------------------------------------ BUYING GUIDES
g("carpet-built-up-and-sale-area-explained", "buying",
  "Carpet, Built-up and Sale Area Explained with The Forestia",
  "Carpet area, RERA carpet area, built-up area and sale area explained with the real figures printed on The Forestia unit plans in Chikhali, Pune.",
  ["Carpet area is the usable floor inside your walls; sale area adds a loading.",
   "The Forestia plans print a flat carpet area as per RERA and a larger total carpet area with sit-out and dry balcony.",
   "The brochure prints the sale area at a 40% loading over total carpet area.",
   "Always compare homes on the same area basis."],
  f"""
<h2 id="why">Why area words confuse buyers</h2>
<p>Two flats can be described as "741 sq ft" and "1,037 sq ft" and still be the same home. The words change depending on what is counted: the floor you can walk on, the floor plus balconies, or the floor plus a share of the common areas. At The Forestia the unit plans print several of these numbers side by side, which makes it a good project to learn the terms on. This guide uses the figures printed on the developer's plans and shows our own simple arithmetic where we add anything.</p>
<h2 id="carpet">Carpet area</h2>
<p>Carpet area is the floor you can lay a carpet on: the rooms, kitchen and toilets inside the walls, not the thickness of the walls themselves. The 741 sq ft 2 BHK plan prints a <strong>flat carpet area of 649.2 sq ft</strong> as per RERA. The same plan then adds a sit-out of 63.5 sq ft and a dry balcony of 24.2 sq ft to reach a <strong>total carpet area of 741.0 sq ft</strong>. The two numbers are both real; they just count different things. Read <a href="/blog/floor-plans/carpet-area-vs-flat-carpet-the-forestia/">carpet area versus flat carpet area</a> for the full breakdown.</p>
<h2 id="rera">What "as per RERA" tells you</h2>
<p>RERA asks developers to state the carpet area of the apartment itself. That is why the plans show the flat carpet area as per RERA separately from the sit-out and the dry balcony. When you compare projects, compare the RERA carpet area with the RERA carpet area. If one project quotes total carpet including balconies and another quotes only the RERA figure, the second will look smaller even when the homes are similar.</p>
<h2 id="sale">Built-up and sale area</h2>
<p>Built-up area adds wall thickness and sometimes balconies. Sale area, sometimes called super built-up or saleable area, adds a share of the common spaces such as lobbies, staircases and lifts. The brochure prints the sale area at a 40% loading over the total carpet area. On that basis, the 741 sq ft plan comes to about 1,037.4 sq ft (741.0 × 1.4) and the 904 sq ft plan to about 1,265.4 sq ft (903.9 × 1.4). Those two sale-area numbers are our arithmetic on the printed loading; the developer's own sheet is the authority.</p>
<table class="tbl"><thead><tr><th>Plan</th><th>Flat carpet (RERA)</th><th>Total carpet</th><th>Sale area at 40%</th></tr></thead><tbody>
<tr><td>2 BHK, 741 sq ft</td><td>649.2 sq ft</td><td>741.0 sq ft</td><td>about 1,037.4 sq ft</td></tr>
<tr><td>2 BHK, 744 sq ft</td><td>651.5 sq ft</td><td>744.1 sq ft</td><td>about 1,041.8 sq ft</td></tr>
<tr><td>3 BHK, 904 sq ft</td><td>813.8 sq ft</td><td>903.9 sq ft</td><td>about 1,265.4 sq ft</td></tr></tbody></table>
<h2 id="rate">Why the rate per sq ft changes with the basis</h2>
<p>The developer's cost sheet gives the total value of each home: {inr(P741)} for the 741 sq ft 2 BHK and {inr(P904)} for the 904 sq ft 3 BHK. Divide the first by its total carpet area and you get about {inr(PS741)} per sq ft; divide the 3 BHK value by its total carpet area and you get about {inr(PS904)} per sq ft. Divide by the sale area instead and every figure drops. Neither is wrong, but they are not comparable with each other. When someone quotes a rate per sq ft, always ask which area it is divided by. Our <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">cost sheet guide</a> shows how to read the rest of the sheet.</p>
<h2 id="check">A short checklist</h2>
<ul>
<li>Ask which area every price and every rate is based on, and get it in writing.</li>
<li>Compare the RERA carpet area across projects, not the total or sale area.</li>
<li>Check that the plan you are shown matches the plan in the agreement.</li>
<li>Verify the registration ({RERA}) on the {MAHA} and compare the carpet area stated there.</li>
</ul>
""" + CTA)

g("questions-to-ask-your-relationship-manager", "buying",
  "Questions to Ask the Sales Manager Before Booking a Flat",
  "A practical list of questions to ask the project relationship manager about price, area, RERA, payment, possession and site visits at The Forestia.",
  ["Ask for every answer in writing, with the date.",
   "Price questions: what the total value includes and excludes.",
   "Project questions: RERA number, approvals, possession and amenities.",
   "Keep a copy of the version of the brochure and cost sheet you were given."],
  f"""
<h2 id="why">Why a question list helps</h2>
<p>A sales conversation moves fast and is friendly, which is exactly when buyers forget what they wanted to ask. A short list written beforehand keeps the meeting focused on the things that matter to your decision. The relationship manager for The Forestia is {C.RM_NAME}, who can be reached on {C.RM_PHONE_DISPLAY}. The questions below are neutral; they apply to any project and we have marked the ones where The Forestia's own documents already give an answer.</p>
<h2 id="price">Price questions</h2>
<ul>
<li>What exactly is included in the total value on the cost sheet, and what is charged separately?</li>
<li>Which area is the rate based on: RERA carpet, total carpet or sale area?</li>
<li>Does the sheet list parking, club membership, deposits, registration and taxes, or are those extra? The developer's sheet for the 2 BHK of 741 sq ft shows {inr(P741)} as the total value; ask what that figure covers.</li>
<li>What is the booking amount and when is the agreement signed?</li>
</ul>
<h2 id="project">Project questions</h2>
<ul>
<li>What is the MahaRERA number? For The Forestia it is {RERA}; check it yourself on the {MAHA}.</li>
<li>What possession date is declared on the registration? The brochure does not state one, so ask for it in writing.</li>
<li>Which approvals are in place for the towers, the retail shops and the amenities?</li>
<li>Which bank loans have the project approved?</li>
</ul>
<h2 id="home">Questions about the home</h2>
<ul>
<li>Which exact floor, wing and facing is the flat you are showing me?</li>
<li>Does the flat follow the unit plan in the brochure, and can I see the agreement plan?</li>
<li>What are the fittings and finishes in the flat, and where are they written down?</li>
<li>Which amenities are ready at handover and which come later?</li>
</ul>
<h2 id="visit">Questions for the site visit</h2>
<p>Ask to see the plot, the access road and the present stage of work, and take photographs with the date. Our <a href="/blog/chikhali-flat-guides/the-forestia-site-visit-checklist/">site visit checklist</a> lists what to look at on the day.</p>
<h2 id="record">Keep a record</h2>
<p>Save the brochure and the cost sheet you were given, and note the date, the person and the answer for each question. If an answer changes later, you will have the earlier one. Also read the <a href="/blog/buying-guides/new-launch-flat-buying-checklist/">new-launch buying checklist</a> before you book, and use the <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet page</a> to prepare your questions about numbers.</p>
""" + CTA)

g("documents-to-check-before-booking-a-flat", "buying",
  "Documents to Check Before Booking a Flat in Pune",
  "Which documents to ask for before you pay a booking amount for a flat in Pune: RERA registration, approved plans, title, agreement draft and the cost sheet.",
  ["Ask for the RERA registration number and verify it online.",
   "Ask to see the approved plan and the draft agreement before paying.",
   "Get the cost sheet and the payment schedule in writing.",
   "Do not pay a token until you have seen these documents."],
  f"""
<h2 id="why">Why documents come before money</h2>
<p>A booking amount is easy to pay and hard to recover. Reading the documents first costs nothing. This guide lists what a careful buyer asks for before paying any token for a flat in Pune, using The Forestia in Chikhali as the worked example where the project's own details are known: the developer is Splendid Prestige Pro LLP and the MahaRERA number is {RERA}.</p>
<h2 id="rera">The RERA registration</h2>
<p>Ask for the registration number and look it up on the {MAHA}. The registration page shows the promoter, the project description, the declared completion date and the carpet areas registered. Check that the name, the address and the areas match what you were told. Our <a href="/blog/the-forestia/the-forestia-rera-details/">RERA details page</a> explains what to look for.</p>
<h2 id="plans">Approved plans and the unit plan</h2>
<p>Ask for the plan of the exact flat, with the floor and the wing marked. At The Forestia the brochure prints unit plans for the 741, 744, 779 and 904 sq ft homes, and each plan shows the flat carpet area, the sit-out and the dry balcony. Compare the plan in the agreement with the plan in the brochure; the numbers should match. See the <a href="/blog/the-forestia/the-forestia-floor-plans/">floor plans overview</a>.</p>
<h2 id="cost">Cost sheet and payment schedule</h2>
<p>The developer's cost sheet for The Forestia lists the total value of each home type. Ask for the sheet for your exact flat, dated and signed or sent from an official address, and ask what the total includes. Also ask for the payment schedule: how much is due at booking, at the agreement and at each stage of construction.</p>
<h2 id="title">Title and approvals</h2>
<p>A lawyer of your choice should read the title documents of the land, the sanctioned plans and any commencement certificate. Do not rely on the seller's lawyer alone. Ask which banks have approved the project, because a bank's approval usually means its own lawyers have read the title.</p>
<h2 id="agreement">The draft agreement</h2>
<p>Ask for the draft agreement for sale before paying and read it with your lawyer. Check the description of the flat, the carpet area, the price, the payment schedule, the possession clause and what happens if either side delays. The brochure for The Forestia does not state a possession date, so the agreement and the registration are where the date must appear.</p>
<h2 id="receipts">Receipts and records</h2>
<ul>
<li>Pay by cheque or bank transfer to the account named in the agreement, never cash.</li>
<li>Collect a receipt for every payment, with the date and the flat number.</li>
<li>Keep a copy of every version of the brochure and the cost sheet you were given.</li>
</ul>
<p>The <a href="/blog/chikhali-flat-guides/home-loan-checklist-for-a-chikhali-flat/">home loan checklist</a> lists what lenders ask for once you have decided.</p>
""" + CTA)

g("how-to-check-maharera-registration-step-by-step", "buying",
  "How to Check a MahaRERA Registration Step by Step",
  "Step by step: look up a project MahaRERA registration number, read the project page and check the promoter, areas and dates before you book a flat.",
  ["Start with the registration number printed on the brochure or website.",
   "Search it on the official MahaRERA website, not through a link someone sends you.",
   "Check the promoter, the address, the areas and the declared completion date.",
   "Do this before paying any token."],
  f"""
<h2 id="why">Why check it yourself</h2>
<p>Every project that is sold in Maharashtra must be registered, and the registration is public. A number printed on a brochure is a claim; the same number on the official website is evidence. Checking takes a few minutes and is free. We use The Forestia, whose published number is {RERA}, as the example, but the steps are the same for any project.</p>
<h2 id="steps">The steps</h2>
<ol>
<li>Open the official {MAHA} by typing the address yourself, not by following a link in a message.</li>
<li>Go to the section for registered projects and search by the registration number.</li>
<li>Open the project page and read the project name, the promoter's name and the project address.</li>
<li>Compare each of those with what you were told: the name should match the developer on the brochure, which for The Forestia is Splendid Prestige Pro LLP.</li>
<li>Note the declared completion date, the number of buildings and the apartment types registered.</li>
<li>Check the carpet areas listed against the unit plan you were shown.</li>
<li>Save a copy of the page, with the date, for your records.</li>
</ol>
<h2 id="read">What each part tells you</h2>
<p>The promoter's name tells you who you are contracting with. The completion date is the date the promoter has declared to the regulator, which is more binding than a date in an advertisement. The carpet areas are the RERA figures, the same basis as the "flat carpet area as per RERA" printed on the unit plans at The Forestia, for example 649.2 sq ft for the 741 sq ft 2 BHK and 813.8 sq ft for the 904 sq ft 3 BHK.</p>
<h2 id="mismatch">If something does not match</h2>
<p>A mismatch is a reason to stop and ask, not to panic. The project may have several registrations for different phases, or the number may have been copied wrongly. Ask the sales team to explain in writing which registration covers your flat. If the answer is unclear, do not pay a token yet.</p>
<h2 id="beyond">Beyond the number</h2>
<ul>
<li>Ask for the agreement draft and compare its details with the registration page.</li>
<li>Ask whether the retail shops and the residential towers are in the same registration.</li>
<li>Check back later, because registered projects file updates.</li>
</ul>
<p>Our <a href="/blog/the-forestia/the-forestia-rera-details/">RERA details page</a> lists the registration details for The Forestia, and the <a href="/blog/buying-guides/documents-to-check-before-booking-a-flat/">documents checklist</a> covers everything else you should see before you pay.</p>
""" + CTA)

g("first-time-home-buyer-guide-pune", "buying",
  "First-Time Home Buyer Guide for Pune: Steps in Order",
  "First-time buyer guide to buying a flat in Pune: budget, loan, shortlist, site visit, documents and booking, with The Forestia in Chikhali as the example.",
  ["Fix a budget from the total cost, not the headline price.",
   "Get loan eligibility before you shortlist.",
   "Visit twice, at different hours, and verify RERA.",
   "Read the agreement with a lawyer before you pay."],
  f"""
<h2 id="start">Start with a budget that is honest</h2>
<p>The number on an advertisement is rarely the number you pay. Work out what you can afford as a monthly instalment and a down payment, then leave room for registration, stamp duty, parking and moving. A project's cost sheet lists the total value of each home; for The Forestia, the developer's sheet shows {inr(P741)} for the 741 sq ft 2 BHK and {inr(P904)} for the 904 sq ft 3 BHK. Use the <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">cost sheet guide</a> and the <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a> to see the full picture.</p>
<h2 id="loan">Check your loan eligibility early</h2>
<p>Lenders look at income, existing loans and the project. Knowing your eligibility before you shortlist saves you from falling in love with a flat you cannot finance. The <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> gives an idea of the monthly instalment for any amount, rate and tenure, and the <a href="/blog/chikhali-flat-guides/home-loan-checklist-for-a-chikhali-flat/">home loan checklist</a> lists the documents.</p>
<h2 id="shortlist">Shortlist by need, not by hype</h2>
<p>Decide how many bedrooms you need and how far you will commute. In Chikhali, the developer's location chart lists Bhosari MIDC and Talawade IT Park at about 5 km each and the Pune-Nashik Highway at about 1.6 km from The Forestia. Use the chart to compare projects on the same basis. The <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK versus 3 BHK guide</a> helps with the size decision.</p>
<h2 id="visit">Visit twice</h2>
<p>Visit once with the sales team and once on your own at another hour, ideally a weekday evening. Look at the road, the neighbourhood and the pace of work. The <a href="/blog/chikhali-flat-guides/the-forestia-site-visit-checklist/">site visit checklist</a> lists what to check.</p>
<h2 id="verify">Verify before you pay</h2>
<p>Look up the MahaRERA registration ({RERA} for The Forestia) on the {MAHA}, and read the <a href="/blog/buying-guides/documents-to-check-before-booking-a-flat/">documents checklist</a>. A lawyer of your choice should read the draft agreement.</p>
<h2 id="book">Book and keep records</h2>
<ul>
<li>Pay only by traceable methods and collect a receipt each time.</li>
<li>Keep the brochure, the cost sheet and the plan you were shown.</li>
<li>Note the possession date that is stated in the agreement; the brochure for The Forestia does not state one.</li>
</ul>
<h2 id="mistakes">Common first-time mistakes</h2>
<p>Buyers compare rates per square foot without checking the area basis, pay a token before reading the agreement, and forget the extra costs beyond the price. Avoid all three by asking questions in writing. Our <a href="/blog/buying-guides/new-launch-flat-buying-checklist/">new-launch checklist</a> is a one-page version of this guide.</p>
""" + CTA)

g("how-to-compare-two-new-launch-projects", "buying",
  "How to Compare Two New-Launch Projects Fairly",
  "A fair way to compare two new-launch housing projects in Pune: same area basis, same cost items, same commute test, and a simple scoring table.",
  ["Compare the RERA carpet area, not the headline size.",
   "Compare the total cost with the same inclusions.",
   "Test both commutes the same way.",
   "Write a score for each point so the choice is visible."],
  f"""
<h2 id="problem">Why comparisons go wrong</h2>
<p>Two projects advertise different things in different units, so a direct comparison of brochures misleads. One quotes total carpet area, another sale area. One lists a rate that excludes parking, the other includes it. This guide gives a method that treats both projects the same way. We use The Forestia's printed figures as the worked example for the first column.</p>
<h2 id="area">Step 1: compare the same area</h2>
<p>Pick the RERA carpet area of each home, because it is the one number the law asks for. For The Forestia, the 741 sq ft 2 BHK prints a flat carpet area of 649.2 sq ft and the 904 sq ft 3 BHK prints 813.8 sq ft. Ask the other project for the same figure.</p>
<h2 id="cost">Step 2: compare the same total cost</h2>
<p>List what the total value includes: base price, parking, club membership, deposits and taxes. The Forestia's cost sheet gives {inr(P741)} for the 741 sq ft 2 BHK; ask what it covers. Then ask the other project for the same items. Divide the total by the RERA carpet area for both, and you have a comparable rate.</p>
<h2 id="location">Step 3: test the same commute</h2>
<p>Use the same map app, the same destination and the same hour for both projects. The developer's chart lists Bhosari MIDC and Talawade IT Park at about 5 km from The Forestia, so a commute to those job areas is short on paper; test it for yourself. See <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</p>
<h2 id="legal">Step 4: compare the paperwork</h2>
<p>Check each project's MahaRERA registration, the declared completion date and the approvals. The Forestia's number is {RERA}. A project without a clear registration is not comparable.</p>
<h2 id="table">A simple scoring table</h2>
<table class="tbl"><thead><tr><th>Point</th><th>Project A</th><th>Project B</th></tr></thead><tbody>
<tr><td>RERA carpet area</td><td></td><td></td></tr>
<tr><td>Total cost with the same inclusions</td><td></td><td></td></tr>
<tr><td>Commute to work, same hour</td><td></td><td></td></tr>
<tr><td>Schools and hospitals within your range</td><td></td><td></td></tr>
<tr><td>Registration and declared date</td><td></td><td></td></tr>
<tr><td>Amenities you will actually use</td><td></td><td></td></tr></tbody></table>
<p>Give each row a score from one to five for each project and add them. The point is not the total but the visibility: you can see which row decided the choice. Then read the <a href="/blog/buying-guides/new-launch-flat-buying-checklist/">new-launch checklist</a> before you pay a token.</p>
""" + CTA)

# ------------------------------------------------------------------ FLOOR-PLAN GUIDES
r741, r904 = rooms("741"), rooms("904")

g("furnishing-a-741-sq-ft-2-bhk-the-forestia", "plans",
  "Furnishing the 741 Sq Ft 2 BHK at The Forestia: Room Sizes",
  "Room-by-room sizes of the 741 sq ft 2 BHK at The Forestia, Chikhali, and what furniture typically fits: living, dining, bedrooms, kitchen and sit-out.",
  ["Living room is 10'4\" × 14'6\" (3.15 × 4.43 m).",
   "Two bedrooms of about 10' × 10'9\" and 10'6\" × 10'9\".",
   "Sit-out of 10'4\" × 4'6\" and a dry balcony of 3'5\" × 8'3\".",
   "Measure furniture against the plan before you buy."],
  f"""
<h2 id="plan">What the plan prints</h2>
<p>The 741 sq ft 2 BHK has a flat carpet area of 649.2 sq ft as per RERA, plus a sit-out of 63.5 sq ft and a dry balcony of 24.2 sq ft, for a total carpet area of 741.0 sq ft. The developer's cost sheet lists the total value at {inr(P741)}. This guide turns the room sizes into practical furnishing questions. All sizes are as printed on the unit plan; the approximate areas are our arithmetic and the furniture suggestions are general guidance, not the developer's.</p>
<h2 id="living">Living room: {r741["Living"][0]} ({r741["Living"][1]})</h2>
<p>At about 10'4" by 14'6", the living room is the largest room on the plan, around 150 sq ft. A three-seater sofa, a TV unit on the shorter wall and a small side table are a natural fit. Keep a clear walking path from the door to the dining area and leave the sit-out door free, since the sit-out opens off this side of the home.</p>
<h2 id="dining">Dining: {r741["Dining"][0]} ({r741["Dining"][1]})</h2>
<p>The dining space is compact, about 53 sq ft. A four-seater table fits if it is round or small and rectangular; a six-seater will crowd it. Wall-mounted or foldable options keep the floor open. Measure from the kitchen door to the table so the chairs can be pulled back.</p>
<h2 id="kitchen">Kitchen: {r741["Kitchen"][0]} ({r741["Kitchen"][1]})</h2>
<p>The kitchen is about 80 sq ft. A parallel or L-shaped layout with a chimney, hob and fridge is the usual choice. Plan the fridge position first, because it is the bulkiest item, and check where plumbing and electrical points are in the actual flat before you design cabinets.</p>
<h2 id="bedrooms">Bedrooms</h2>
<p>The plan prints two bedrooms: {r741["Bedroom"][0]} ({r741["Bedroom"][1]}) and {r741["Bedroom 1"][0]} ({r741["Bedroom 1"][1]}). Both are about 107 to 113 sq ft. A queen bed with two side tables and a wardrobe is realistic in either; a king bed leaves little space for walking. Check the door swing and the window position on the plan before you place the bed.</p>
<h2 id="toilets">Toilets</h2>
<p>The two toilets are {r741["Toilet"][0]} and {r741["Toilet (second)"][0]}. They are sized for a standard fit-out; wall-hung fixtures and a slim vanity make better use of the space.</p>
<h2 id="outdoor">Sit-out and dry balcony</h2>
<p>The sit-out is {r741["Sit-out"][0]} and the dry balcony is {r741["Dry balcony"][0]}. The sit-out takes two chairs and a small table; the dry balcony suits a washing machine or a drying rack. Read <a href="/blog/floor-plans/sit-out-and-dry-balcony-explained-the-forestia/">sit-out and dry balcony explained</a>.</p>
<h2 id="tips">Planning tips</h2>
<ul>
<li>Use the metric sizes on the plan to measure furniture catalogues.</li>
<li>Ask to see the exact flat's electrical and plumbing layout before you order carpentry.</li>
<li>Read the <a href="/blog/floor-plans/741-sq-ft-2-bhk-flat-in-chikhali/">741 sq ft plan page</a> for the full room table.</li>
</ul>
""" + CTA)

g("furnishing-the-904-sq-ft-3-bhk-the-forestia", "plans",
  "Furnishing the 904 Sq Ft 3 BHK at The Forestia: Room Sizes",
  "Room-by-room sizes of the 904 sq ft 3 BHK at The Forestia, Chikhali, with practical furnishing questions for the living room, three bedrooms and kitchen.",
  ["Living room is 10'3\" × 14'6\" (3.13 × 4.43 m).",
   "Three bedrooms: 10' × 10'6\", 10' × 10' and 10'5\" × 10'.",
   "Flat carpet area is 813.8 sq ft; total carpet area is 903.9 sq ft.",
   "Three toilets, a sit-out and a dry balcony."],
  f"""
<h2 id="plan">What the plan prints</h2>
<p>The 904 sq ft 3 BHK prints a flat carpet area of 813.8 sq ft as per RERA, a sit-out of 72.3 sq ft and a dry balcony of 24.2 sq ft, for a total carpet area of 903.9 sq ft. The developer's cost sheet lists the total value at {inr(P904)}. The sizes below are from the unit plan; the furnishing ideas are general guidance.</p>
<h2 id="living">Living room: {r904["Living"][0]} ({r904["Living"][1]})</h2>
<p>At about 10'3" by 14'6", the living room is a little over 148 sq ft. A sofa set, a TV wall and a console fit comfortably. The living and dining spaces are separate rooms on the plan, so you can keep the living room for seating and use the dining area for meals.</p>
<h2 id="dining">Dining: {r904["Dining"][0]} ({r904["Dining"][1]})</h2>
<p>The dining space is about 63 sq ft, a little larger than the 2 BHK's dining. A six-seater table is possible if the room is kept clear of other furniture. Check the kitchen door position when you place it.</p>
<h2 id="kitchen">Kitchen: {r904["Kitchen"][0]} ({r904["Kitchen"][1]})</h2>
<p>The kitchen is about 72 sq ft, slightly smaller than the 2 BHK kitchen, so storage planning matters: tall units, a pull-out pantry and a compact layout help. Place the fridge and the cooking zone first.</p>
<h2 id="bedrooms">Three bedrooms</h2>
<ul>
<li>{r904["Bedroom 1"][0]}: {r904["Bedroom 1"][1]} ({r904["Bedroom 1"][1] and "about 105 sq ft"}), enough for a queen bed and a wardrobe.</li>
<li>{r904["Bedroom 2"][0]}: {r904["Bedroom 2"][1]} (about 100 sq ft), suited to a child's room or a guest room.</li>
<li>{r904["Bedroom (third)"][0]}: {r904["Bedroom (third)"][1]} (about 104 sq ft), which can double as a study.</li>
</ul>
<p>All three bedrooms are close to the same size, which makes it easy to assign them flexibly. Check the window and door positions on the plan before you decide the beds.</p>
<h2 id="toilets">Toilets</h2>
<p>The plan prints two toilets of {r904["Toilet (each of two)"][0]} each and a third of {r904["Toilet (third)"][0]}. With three toilets, a family of four or five can manage morning rush hour without queues.</p>
<h2 id="outdoor">Sit-out and dry balcony</h2>
<p>The sit-out is {r904["Sit-out"][0]} and the dry balcony {r904["Dry balcony"][0]}. See <a href="/blog/floor-plans/sit-out-and-dry-balcony-explained-the-forestia/">sit-out and dry balcony explained</a>.</p>
<h2 id="tips">Planning tips</h2>
<ul>
<li>Use the metric sizes on the plan against catalogue dimensions.</li>
<li>Keep passages at least as wide as a door.</li>
<li>Read the <a href="/blog/floor-plans/904-sq-ft-3-bhk-flat-in-chikhali/">904 sq ft plan page</a> for the full room table.</li>
</ul>
""" + CTA)

g("sit-out-and-dry-balcony-explained-the-forestia", "plans",
  "Sit-Out and Dry Balcony Explained at The Forestia",
  "What the sit-out and dry balcony on The Forestia unit plans are, how big each one is in every home type, and how they are counted in the total carpet area.",
  ["Every plan prints a sit-out and a dry balcony.",
   "Sit-outs are 63.5 to 72.3 sq ft; dry balconies are 24.2 sq ft.",
   "Both are included in the total carpet area, not in the RERA flat carpet area.",
   "Ask how each will be finished and where it opens."],
  """
<h2 id="what">What the two spaces are</h2>
<p>A sit-out is a small open or semi-open seating space attached to the living area, usually used for chairs, plants and evening air. A dry balcony is a service space for drying clothes and for the washing machine, kept separate from the living space. Every home type at The Forestia prints both on its unit plan, and the developer's total carpet area includes them. The flat carpet area as per RERA does not.</p>
<h2 id="sizes">The sizes, plan by plan</h2>
<table class="tbl"><thead><tr><th>Plan</th><th>Sit-out</th><th>Dry balcony</th><th>Flat carpet (RERA)</th><th>Total carpet</th></tr></thead><tbody>
<tr><td>2 BHK, 741 sq ft</td><td>10'4" × 4'6" (63.5 sq ft)</td><td>3'5" × 8'3" (24.2 sq ft)</td><td>649.2 sq ft</td><td>741.0 sq ft</td></tr>
<tr><td>2 BHK, 744 sq ft</td><td>10'6" × 4'6" (64.3 sq ft)</td><td>3'5" × 8'3" (24.2 sq ft)</td><td>651.5 sq ft</td><td>744.1 sq ft</td></tr>
<tr><td>779 sq ft plan</td><td>10'9" × 4'6" (70.7 sq ft)</td><td>3'5" × 6'2" (24.2 sq ft)</td><td>686.6 sq ft</td><td>778.7 sq ft</td></tr>
<tr><td>3 BHK, 904 sq ft</td><td>10'3" × 4'6" (72.3 sq ft)</td><td>4'11" × 3'7" (24.2 sq ft)</td><td>813.8 sq ft</td><td>903.9 sq ft</td></tr></tbody></table>
<h2 id="why">Why it matters for the price</h2>
<p>If you divide a price by the total carpet area, the sit-out and the dry balcony are part of the base. If you divide by the RERA flat carpet area, they are not. In the 741 sq ft plan the two spaces add 87.7 sq ft (63.5 plus 24.2), which is about 12% of the total carpet area; in the 904 sq ft plan they add 96.5 sq ft, about 11%. Those percentages are our arithmetic on the printed figures. When you compare a rate per sq ft with another project, ask whether balconies are counted.</p>
<h2 id="use">How buyers use them</h2>
<p>The sit-out is a good place for two chairs and a small table, and for plants if the plan allows. Check how much of it is covered and how it is enclosed, because that decides whether you can use it in the rain. The dry balcony takes a washing machine, a drying rack and cleaning supplies. Because it is only 24.2 sq ft in every plan, plan the washing machine position and the drain before you order anything.</p>
<h2 id="ask">What to ask the sales team</h2>
<ul>
<li>Is the sit-out covered, and what railing or grill is planned?</li>
<li>Where is the drain and the water point in the dry balcony?</li>
<li>Can the sit-out be enclosed, and does the agreement allow it?</li>
<li>Do the areas in the agreement match the unit plan in the brochure?</li>
</ul>
<h2 id="links">Where to read more</h2>
<p>The <a href="/blog/floor-plans/carpet-area-vs-flat-carpet-the-forestia/">carpet area versus flat carpet area</a> page explains the difference, and each plan has its own page, for example the <a href="/blog/floor-plans/744-sq-ft-2-bhk-flat-in-chikhali/">744 sq ft 2 BHK</a>. The <a href="/blog/buying-guides/carpet-built-up-and-sale-area-explained/">area terms guide</a> covers sale area.</p>
""" + CTA)

g("which-forestia-home-suits-your-family", "plans",
  "Which Forestia Home Suits Your Family: 2 BHK or 3 BHK",
  "Match your household to a home at The Forestia, Chikhali: couple, small family, joint family or work-from-home, using the printed room sizes and cost sheet.",
  ["The 2 BHK has two bedrooms of about 107 to 113 sq ft.",
   "The 3 BHK adds a third bedroom of about 104 sq ft and a third toilet.",
   "Cost sheet totals start at ₹64,20,384 for the 741 sq ft 2 BHK.",
   "Choose by how you live, then check the budget."],
  f"""
<h2 id="start">Start with how you live</h2>
<p>Choosing between a 2 BHK and a 3 BHK is less about square feet and more about how many people sleep, work and study in the home. The Forestia offers 2 BHK homes of 741 to 779 sq ft total carpet area and a 3 BHK of about 904 sq ft. The room sizes below are from the unit plans; the suggestions are general guidance for different households.</p>
<h2 id="couple">A couple or a new family</h2>
<p>A 2 BHK suits a couple with or without a baby. The living room of about 150 sq ft, two bedrooms of roughly 107 to 113 sq ft and a sit-out cover daily needs, and the second bedroom can be a nursery or a work room. The developer's cost sheet lists the 741 sq ft 2 BHK at {inr(P741)} and the 744 sq ft at {inr(6446256)}.</p>
<h2 id="family">A family of three or four</h2>
<p>A 2 BHK can hold a family of four, but space gets tight as children grow. The 3 BHK's third bedroom, about 104 sq ft, gives each child a room or leaves one for study. If you expect guests or parents to visit often, the third bedroom pays off. The cost sheet lists the 904 sq ft 3 BHK at {inr(P904)}.</p>
<h2 id="joint">A joint family</h2>
<p>With grandparents in the home, the 3 BHK's three toilets matter as much as the bedrooms. The 904 sq ft plan prints two toilets of 4'1" by 7'1" and a third of 6'0" by 4'1". Ask which toilet is attached to which bedroom before you decide.</p>
<h2 id="wfh">Working from home</h2>
<p>A 2 BHK can host a desk in the second bedroom, but a 3 BHK gives a room you can close the door on. The project also lists a co-working space among its amenities, which can help if you prefer to work outside the home; see the <a href="/blog/amenity-guides/co-working-space-and-guest-room-the-forestia/">co-working and guest room guide</a>.</p>
<h2 id="budget">Check the budget last</h2>
<p>After you know the size you need, check the cost. The difference between the 741 sq ft 2 BHK and the 904 sq ft 3 BHK on the sheet is {inr(P904 - P741)} (our subtraction). Use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> to see what that means as a monthly instalment.</p>
<h2 id="next">Next steps</h2>
<ul>
<li>Read the <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK versus 3 BHK</a> comparison.</li>
<li>See the plans: <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK</a> and <a href="/blog/floor-plans/3-bhk-floor-plan-the-forestia/">3 BHK</a>.</li>
<li>Ask the sales team for the exact flat's plan and floor.</li>
</ul>
""" + CTA)
