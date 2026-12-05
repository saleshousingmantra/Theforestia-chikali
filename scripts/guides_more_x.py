# -*- coding: utf-8 -*-
"""Extra sections that lengthen the scheduled guides to 500+ words with real substance (worked arithmetic, checklists, questions).
Uses guides_extra.EXTRA, inserted before each guide's closing call to action. No price, date or review is invented."""
import content as C
from content import inr
from guides_extra import EXTRA, ol, ul

D = {}
for _c, _rows in C.DISTANCES:
    for _n, _d in _rows:
        D[_n] = float(_d)


def x(slug, html):
    EXTRA[slug] = EXTRA.get(slug, "") + html


# ---------------------------------------------------------------- locality
x("chikhali-to-pimpri-chinchwad-distances", f"""
<h2 id="nearest-order">The Pimpri Chinchwad entries from nearest to farthest</h2>
<p>Ordered by the developer's distance, the sequence is: PVR Cinema in Pimpri at about {D['PVR Cinema, Pimpri']:g} km, Pimpri MIDC at about {D['Pimpri MIDC']:g} km, Chinchwad MIDC and Central Mall at about {D['Chinchwad MIDC']:g} km each, the metro station at Pimpri at about {D['Metro station, Pimpri']:g} km, Big Cinema in Chinchwad at about {D['Big Cinema, Chinchwad']:g} km and YCM Hospital at about {D['YCM Hospital']:g} km. The spread between the nearest and the farthest is about {D['YCM Hospital'] - D['PVR Cinema, Pimpri']:g} km (our subtraction), which is a useful reminder that "Pimpri Chinchwad" is a large area, not a single point.</p>
<h2 id="plan-day">Planning a typical day</h2>
<p>If you work at Pimpri MIDC and your child studies near the project, the day might start with a short school run, a drive of about {D['Pimpri MIDC']:g} km to work and an evening stop at a shop near home. A person who commutes by metro would add a leg to the Pimpri station at about {D['Metro station, Pimpri']:g} km. Neither day is guaranteed to be quick, because the time depends on the road and the hour; use the entries as a starting point and time the route yourself on two or three different days before you decide.</p>
""")

x("chikhali-airport-expressway-and-highway-connectivity", f"""
<h2 id="compare-links">Reading the numbers side by side</h2>
<p>The two nearest links on the chart are the bus stand at about {D['Bus stand']:g} km and the Pune-Nashik Highway at about {D['Pune-Nashik Highway']:g} km. The next group, Spine Road at about {D['Spine Road']:g} km and the proposed ring road at about {D['Proposed 90 m ring road']:g} km, is a short drive away. The long-distance links are far: the Pune-Mumbai Highway at about {D['Pune-Mumbai Highway']:g} km, the expressway at about {D['Pune-Mumbai Expressway']:g} km and the airport at about {D['Airport']:g} km. The airport distance is about {D['Airport'] / D['Pune-Nashik Highway']:.0f} times the distance to the Nashik highway (our division), which is why the first leg of any long trip is the easy part.</p>
<h2 id="travel-test">A simple travel test before you buy</h2>
{ol(["Choose the trip you make most often: office, school, airport or the expressway.", "Check the trip on a map app at the exact hour you would travel, on a weekday and on a weekend.", "Add a margin for the monsoon and for festival days.", "Repeat the check a second week so that one unusual day does not mislead you."])}
""")

x("hospitals-near-chikhali-by-distance", f"""
<h2 id="how-to-use">How to use the distances well</h2>
<p>The five hospitals on the chart lie between about {D['Sainath Hospital']:g} km and {D['Aditya Birla Memorial Hospital']:g} km, a spread of {D['Aditya Birla Memorial Hospital'] - D['Sainath Hospital']:g} km (our subtraction). A sensible approach is to treat the nearest hospital as your first call for minor and urgent needs and the larger hospitals as the destination for planned care. Ask your family doctor which hospital is best for any condition you already manage, because the right hospital for a heart patient may not be the nearest.</p>
<h2 id="emergency-plan">A family emergency plan</h2>
{ul(["Write the national emergency number and the nearest hospital's number on the fridge.", "Know which gate of the society is the fastest exit and keep it clear.", "Keep a folder with insurance cards, prescriptions and ID in one place.", "Agree who will drive and who will stay with children or elders."])}
<p>These are general habits, not claims about any hospital. The project itself lists 24×7 security and a fire safety system; ask what the procedure is for calling an ambulance into the society.</p>
""")

x("colleges-near-chikhali-by-distance", f"""
<h2 id="spread">How the distances spread</h2>
<p>Sterling School at about {D['Sterling School']:g} km is the nearest institution and COEP at about {D['COEP']:g} km is the nearest college. The remaining schools are between about {D['Sri Sri Ravishankar Vidya Mandir']:g} km and {D['Sadhu Vaswani Inter School']:g} km, and the colleges between about {D['D.Y. Patil Medical College']:g} km and {D['RJSPM']:g} km. The difference between the nearest school and the farthest college is about {D['RJSPM'] - D['Sterling School']:g} km (our subtraction), so a family with a child in school and a student in college may be planning two quite different daily trips.</p>
<h2 id="school-run">Planning the school run</h2>
<p>For a young child, a 4 to 5 km school run is manageable if the bus stops near the project; for an older child, a few more kilometres may be fine if there is a school bus. Ask the school which routes its buses cover, whether the project's gate is on a route and what the pick-up time is. Then drive the route at the pick-up hour. If you expect to change schools later, keep in mind that admissions depend on seats and age, which only the school can tell you.</p>
""")

x("malls-cinemas-and-shopping-near-chikhali", f"""
<h2 id="spread">The shopping entries from nearest to farthest</h2>
<p>DMart in Moshi is the nearest at about {D['DMart, Moshi']:g} km, followed by PVR Cinema at about {D['PVR Cinema, Pimpri']:g} km, Spine Mall at about {D['Spine Mall']:g} km, Central Mall and City Pride at about {D['Central Mall, Pimpri']:g} km each, Big Cinema in Chinchwad at about {D['Big Cinema, Chinchwad']:g} km and Elpro City Square at about {D['Elpro City Square']:g} km. The farthest is about {D['Elpro City Square'] - D['DMart, Moshi']:g} km farther than the nearest (our subtraction).</p>
<h2 id="routine">A weekly shopping routine</h2>
<p>Most families split shopping into three parts: small daily items bought close to home, a weekly large shop at a supermarket and an occasional trip to a mall or cinema. With the project's own 18-shop layout, DMart at about {D['DMart, Moshi']:g} km and the malls beyond, the chart supports all three, subject to what actually opens at the project. Ask the sales team for the list of planned shops, and check which ones deliver.</p>
<h2 id="questions">Questions to ask</h2>
{ul(["Which categories of shops are planned in the 18-shop layout?", "Will there be a pharmacy or clinic, and when?", "Is there a delivery gate and parking for delivery riders?", "Are the shops sold already, or will the choice of shops be controlled by the developer?"])}
""")

x("patil-nagar-chikhali-forestia-address", f"""
<h2 id="first-visit">Your first visit: a short plan</h2>
<p>Start from the Pune-Nashik Highway, about {D['Pune-Nashik Highway']:g} km from the project, and note the time and the traffic as you turn off the highway towards Patil Nagar. Look for Santpeeth School, the landmark in the address, and for the bus stand at about {D['Bus stand']:g} km. Record the time the drive takes at your own commute hour, and note what the last turn looks like at dusk, because that is when you will often return home.</p>
<h2 id="ask-site">Questions to ask at the site</h2>
{ul(["Which gate will residents use, and which will be for deliveries?", "Is the approach road widening or being repaired, and by whom?", "Where does the nearest bus stop sit relative to the entrance?", "What is the stage of work on the surrounding plots?"])}
<p>Photograph the road, the entrance and the surroundings with the date, so that you can compare them when the project is complete.</p>
""")

x("living-near-the-industrial-belt-in-chikhali", f"""
<h2 id="chart-numbers">The job areas on the chart</h2>
<p>From shortest to longest, the chart lists Bhosari MIDC and Talawade IT Park at about {D['Bhosari MIDC']:g} km each, Alandi Markal MIDC and Pimpri MIDC at about {D['Alandi Markal MIDC']:g} km each, Chinchwad MIDC at about {D['Chinchwad MIDC']:g} km, Chakan MIDC at about {D['Chakan MIDC']:g} km and Hinjewadi IT Park at about {D['Hinjewadi IT Park']:g} km. Hinjewadi is about {D['Hinjewadi IT Park'] / D['Bhosari MIDC']:.0f} times as far as Bhosari (our division), so the answer to "is the commute short?" depends heavily on where you work.</p>
<h2 id="questions-seller">Questions to ask the sales team</h2>
{ul(["Which industrial uses are zoned near the project, and where?", "Is there any buffer between the project and heavy industry?", "How do residents manage truck traffic on the approach road?", "What do current residents of nearby societies say about noise and air?"])}
""")

# ---------------------------------------------------------------- buying
x("how-to-check-maharera-registration-step-by-step", """
<h2 id="record">What to write down from the registration page</h2>
<p>Keep a one-page note for every project you check. A good record has the project name as registered, the promoter's name, the address, the registration number, the declared completion date and the carpet areas for each apartment type. Add the date and time you looked. If the sales team later says the date has changed, you can compare it with your note. For The Forestia, the number to look up is PM1260002602656 and the developer to expect is Splendid Prestige Pro LLP; if the page shows anything else, ask why before you pay.</p>
<h2 id="quick-test">A two-minute test</h2>
""" + ul(["Does the number on the brochure match the number on the website?", "Does the promoter's name match the name on the brochure and the booking form?", "Do the carpet areas match the unit plan you were shown?", "Is the completion date stated, and does the sales team repeat it?"]))

x("questions-to-ask-your-relationship-manager", """
<h2 id="order">In what order to ask</h2>
<p>Ask the easiest questions first. Start with what the cost sheet includes, then move to registration and approvals, and leave the possession date and the payment schedule for last, when the manager is comfortable and answers are more detailed. Take notes as the manager speaks, and read your notes back at the end so both sides agree on what was said. If something cannot be answered on the spot, ask the manager to reply in writing by a date you set.</p>
<h2 id="red-flags">Signs to slow down</h2>
""" + ul(["Pressure to pay a token today to hold a price.", "Reluctance to share the RERA number or the cost sheet in writing.", "Answers that change between two conversations.", "Promises that do not appear in any document."]))

x("documents-to-check-before-booking-a-flat", """
<h2 id="folder">Build a document folder from day one</h2>
<p>Create a folder, on paper or on your phone, for each project you are considering. Put in it the brochure, the cost sheet, the unit plan, a screenshot of the registration page, your notes from each visit and every message from the sales team. When you shortlist two projects, the folders make the comparison easy, and when you book, the folder becomes your proof of what was promised. For The Forestia the folder would contain the brochure unit plans, the developer's cost sheet with the totals for each home type and the registration number PM1260002602656.</p>
<h2 id="lawyer">What your lawyer will want</h2>
""" + ul(["The title documents of the land and the chain of ownership.", "The sanctioned plans and the commencement certificate.", "The draft agreement for sale and the payment schedule.", "The RERA registration and any updates filed after it."]))

x("first-time-home-buyer-guide-pune", f"""
<h2 id="timeline">A realistic timeline for a first purchase</h2>
<p>Most first-time buyers take a few weeks to a few months from the first search to the booking. A sensible order is: week one for budget and loan eligibility, weeks two to four for shortlisting and visits, then verification of registration and documents, and finally the agreement and the booking. Rushing the verification step is the most common regret. For a project like The Forestia, where the developer's cost sheet lists the total value of the 741 sq ft 2 BHK at {inr(6420384)}, the time you spend reading the sheet, the plan and the registration is cheap compared with the amount involved.</p>
<h2 id="budget-check">A budget check in three lines</h2>
{ol(["Decide the most you can pay each month without strain.", "Add the down payment you can afford without borrowing from family or credit cards.", "Subtract an allowance for registration, stamp duty, parking and moving, which are usually outside the headline price."])}
""")

x("how-to-compare-two-new-launch-projects", f"""
<h2 id="example">A worked example with The Forestia's numbers</h2>
<p>Suppose Project A is The Forestia and you are comparing its 904 sq ft 3 BHK. The developer's sheet gives a total value of {inr(7826096)} and the plan prints a flat carpet area of 813.8 sq ft as per RERA. Divided, that is about {inr(round(7826096 / 813.8))} per sq ft of RERA carpet area (our arithmetic). If Project B quotes a total value for a 3 BHK with a RERA carpet area of its own, divide the same way and you have two comparable rates. The result is only a starting point: check what is included in each total.</p>
<h2 id="tie-break">When the table is a tie</h2>
{ul(["Pick the project with the clearer paperwork and the more specific answers.", "Prefer the one whose commute you tested yourself.", "Ask which one you would regret more if the possession date slipped.", "Sleep on it for a few days; a good project will still be there."])}
""")

# ---------------------------------------------------------------- plans
x("sit-out-and-dry-balcony-explained-the-forestia", """
<h2 id="agreement">Check the agreement for these two spaces</h2>
<p>Because the sit-out and the dry balcony are counted in the total carpet area but not in the RERA flat carpet area, the agreement should state them clearly. Check that the agreement lists the flat carpet area, the sit-out and the dry balcony as separate lines, and that the numbers match the unit plan in the brochure. If the agreement gives only one combined figure, ask the sales team to break it down. A short clause that you do not understand now can become a long argument later.</p>
<h2 id="daily-use">Everyday use</h2>
""" + ul(["Keep the sit-out light: a bench, two chairs and a few pots are enough.", "Use the dry balcony for the washing machine and a retractable line, not as a store.", "Check the direction each space faces, because that decides sun, wind and rain.", "Ask how the railing and the floor are finished before you plan furniture."]))

x("furnishing-a-741-sq-ft-2-bhk-the-forestia", """
<h2 id="layout-ideas">Two layout ideas, using the printed sizes</h2>
<p>Idea one is an open-feeling living and dining space: keep the 10'4" by 14'6" living room for a sofa and TV, and place a slim four-seater table in the dining area so that the two rooms read as one long space. Idea two is a work-from-home setup: use the 10' by 10'9" bedroom as a study with a fold-away bed or a sofa bed, and keep the 10'6" by 10'9" bedroom as the main bedroom. Both ideas keep the sit-out free for plants and two chairs.</p>
<h2 id="measure">Before you order anything</h2>
""" + ul(["Measure the actual flat once it is ready; plans can differ slightly from finished rooms.", "Draw the room on paper at a fixed scale and cut out the furniture.", "Leave at least a door's width for main walking paths.", "Check ceiling height and the positions of windows and switches before you design wardrobes."]))

x("furnishing-the-904-sq-ft-3-bhk-the-forestia", """
<h2 id="layout-ideas">Three ways to use the third bedroom</h2>
<p>The third bedroom of 10'5" by 10' can be a child's room, a home office or a guest room. As a home office it fits a desk, a shelf and a sofa bed; as a guest room it takes a bed and a small wardrobe. Because the three bedrooms are close in size, you can switch their roles as your family changes. Consider fixing the furniture that is hard to move, like wardrobes, in the room that will always be a bedroom.</p>
<h2 id="measure">Before you order anything</h2>
""" + ul(["Measure the finished rooms, not just the plan.", "Plan toilet storage; three toilets still have small floor areas.", "Check where the sit-out door opens before you place the sofa.", "Keep a clear path from the entrance to each bedroom."]))

x("which-forestia-home-suits-your-family", f"""
<h2 id="rule-of-thumb">A rule of thumb, not a rule</h2>
<p>As a rough guide, one bedroom per adult couple, one per child over about ten and one flexible room for work or guests gives a sensible target. A couple with one child fits a 2 BHK well. A couple with two children, or with a parent living in, usually fits a 3 BHK better. The difference in total value between the two on the developer's sheet, {inr(7826096 - 6420384)} between the 741 sq ft 2 BHK and the 904 sq ft 3 BHK (our subtraction), is the price of that extra room, plus a larger living space and a third toilet.</p>
<h2 id="questions">Questions to settle before you choose</h2>
{ul(["How many people will live in the home in five years, not just today?", "Will anyone work from home most days?", "How often do relatives stay overnight?", "Which monthly instalment can you keep up comfortably if costs rise?"])}
""")

# ---------------------------------------------------------------- amenity
x("ev-charging-parking-and-power-backup-questions", """
<h2 id="checklist-visit">What to check at a site visit</h2>
<p>If the sales team can show a similar finished project, look at how its parking and charging are laid out. Notice the width of the parking slots, the height at the ramps, where the charging cables run and where the electricity meters are placed. If the project is still being built, ask to see the parking plan and the electrical layout drawing and mark where your slot would be. A slot far from the lift can turn a small daily inconvenience into a big one.</p>
<h2 id="costs">Costs to ask about in writing</h2>
""" + ul(["Parking charge, if it is not in the total value.", "EV charging tariff and any joining fee.", "Share of diesel and DG maintenance in the monthly bill.", "PNG connection charge and the deposit, if any."]))

x("co-working-space-and-guest-room-the-forestia", """
<h2 id="rules">Rules that make shared rooms work</h2>
<p>Shared rooms work best when the rules are simple and posted: booking by hours or by night, a cap on the number of guests, quiet hours and a clear cleaning routine. Ask whether the managing committee will set these rules after handover and whether residents vote on them. A good set of rules prevents conflicts later, and a poor one can leave a room permanently unavailable to most people. Ask to see a sample of the rules if the developer has one from another project.</p>
<h2 id="value">How to weigh them in your decision</h2>
""" + ul(["Count them as a bonus, not as a substitute for the rooms you need.", "Ask about charges before you assume they are free.", "Check when they will be ready, since common spaces often follow the flats.", "Visit any similar space the developer shows and see how it is used."]))

x("gazebo-aroma-garden-and-water-body-the-forestia", """
<h2 id="seasons">How garden spaces behave through the year</h2>
<p>A garden looks different in each season. In the monsoon, paths can be slippery and low spots can hold water; in summer, shade matters more than ornament; in winter, evening sitting areas are the most used. When you visit a similar finished project, go in more than one season if you can, and notice drainage, shade and lighting. Ask the sales team about the drainage plan for the landscaped areas and the lighting plan for evenings.</p>
<h2 id="children">If you have children or elders</h2>
""" + ul(["Ask whether the water body is fenced and how deep it is.", "Check that paths are level and have handrails where needed.", "Ask about lighting and security cameras in the garden.", "See where seating is placed relative to shade."]))

x("gazebo-aroma-garden-and-water-body-the-forestia", """
<h2 id="use-evening">Using the spaces through the day</h2>
<p>Garden spaces are used at different hours by different people: early walkers at dawn, children after school, families in the evening and older residents through the afternoon. When you ask about the gazebo and the barbeque zone, also ask how the committee plans to share them, whether bookings will be allowed and what the quiet hours are. A small amount of planning in the first year, such as a roster for events, saves arguments later.</p>
""")

x("hospitals-near-chikhali-by-distance", """
<h2 id="insurance">Insurance and cashless care</h2>
<p>Before you rely on a hospital, check whether your health insurer lists it as a cashless network hospital for your policy. Insurers publish their network lists, and a hospital that is close but outside your network can mean paying first and claiming later. It is also worth asking your employer's plan for its list. Keep a printed copy of the list at home, with the nearest two hospitals marked, and update it when your policy renews.</p>
""")
