# -*- coding: utf-8 -*-
"""Floor-plan guides. Room sizes and areas are read from the unit plans in the brochure (content.UNITS); room areas are our arithmetic."""
import content as C
from content import g, CTA, UNITS

U = UNITS

g("2-bhk-floor-plans-the-forestia", "plans",
  "The Forestia 2 BHK Floor Plans: Room Sizes, 741–779 sq ft",
  "The Forestia Chikhali 2 BHK plans of 741, 744 and 779 sq ft: room sizes, RERA flat carpet, sit-out and dry balcony areas, and what to check.",
  ["Three 2 BHK plans: 741, 744 and 779 sq ft total carpet area.",
   "RERA flat carpet is 649.2, 651.5 and 686.6 sq ft; the sit-out and dry balcony make up the rest.",
   "Every plan has two bedrooms, two toilets, a dining area and a kitchen with a dry balcony.",
   "The 779 sq ft plan has the largest bedroom, kitchen and sit-out."],
  """
<h2 id="the-plans">The three 2 BHK plans</h2>
<p>The Forestia's brochure prints three unit plans for the 2 BHK. This guide reads them room by room, with the sizes in feet and metres, so you can compare them before you visit. For the project facts see the <a href="/blog/the-forestia/the-forestia-overview/">overview</a>.</p>
@@PLANCARD:unit-plan-2bhk-741-sqft@@
@@PLANCARD:unit-plan-2bhk-744-sqft@@
@@PLANCARD:unit-plan-2bhk-779-sqft@@
<h2 id="areas">Areas</h2>
@@UNITTABLE2@@
<h2 id="741">Room sizes: 741 sq ft plan</h2>
@@ROOMTABLE:741@@
<h2 id="744">Room sizes: 744 sq ft plan</h2>
@@ROOMTABLE:744@@
<h2 id="779">Room sizes: 779 sq ft plan</h2>
@@ROOMTABLE:779@@
<h2 id="compare">How the three differ</h2>
<ul>
<li><strong>Bedrooms:</strong> 10'0" × 10'9" and 10'6" × 10'9" in the 741 and 744 sq ft plans, against 10'0" × 10'9" and 12'11" × 10'9" in the 779 sq ft plan.</li>
<li><strong>Kitchen:</strong> 8'4" × 9'8" in the first two and 8'4" × 10'3" in the 779 sq ft plan.</li>
<li><strong>Dining:</strong> 8'5" × 6'3" in the first two and 8'0" × 6'3" in the 779 sq ft plan.</li>
<li><strong>Sit-out:</strong> 63.5, 64.3 and 70.7 sq ft.</li>
<li><strong>Toilets:</strong> two in each, of slightly different sizes.</li>
</ul>
<h2 id="what-to-check">What to check</h2>
<ul>
<li>Whether both bedrooms have a clear wall for the bed and the wardrobe.</li>
<li>Where the two toilets open: one near the bedrooms and one near the living area is convenient for guests.</li>
<li>Whether the dry balcony beside the kitchen can take a washing machine.</li>
<li>Whether the sit-out is next to the living room or a bedroom, and how you would use it.</li>
</ul>
<p>The brochure's drawings also show a 540 mm wide standard balcony outside the bedrooms. See the <a href="/blog/floor-plans/carpet-area-vs-flat-carpet-the-forestia/">carpet area explainer</a> and the <a href="/blog/the-forestia/2-bhk-flats-in-chikhali-pune/">2 BHK flats guide</a>.</p>
""" + CTA)

g("3-bhk-floor-plan-the-forestia", "plans",
  "The Forestia 3 BHK Floor Plan: Room Sizes, 904 sq ft",
  "The Forestia Chikhali 3 BHK plan of 904 sq ft: bedroom, living, kitchen and toilet sizes, RERA flat carpet of 813.8 sq ft, and what to check.",
  ["One 3 BHK plan of 903.9 sq ft total carpet area; the RERA flat carpet is 813.8 sq ft.",
   "Three bedrooms of 10'0\" × 10'6\", 10'0\" × 10'0\" and 10'5\" × 10'0\".",
   "Three toilets, a dining area, a kitchen with a dry balcony and a sit-out.",
   "The sale area is printed at 1,265.4 sq ft at 40% loading."],
  """
<h2 id="the-plan">The 3 BHK plan</h2>
@@PLANCARD:unit-plan-3bhk-904-sqft@@
@@PLAN:isometric-view-3bhk@@
<p>The brochure prints a single unit plan for the 3 BHK and an isometric view titled "3BHK Serenity". The first-floor and typical floor drawings show the 3 BHK at 903.2 and 903.9 sq ft total carpet area, so the two are almost the same size.</p>
<h2 id="areas">Areas</h2>
@@UNITTABLE3@@
<h2 id="rooms">Room sizes</h2>
@@ROOMTABLE:904@@
<h2 id="reading">Reading the plan</h2>
<ul>
<li>The three bedrooms are 105, 100 and 104 sq ft by our arithmetic, so they are close in size.</li>
<li>The living room, 10'3" × 14'6" (about 149 sq ft), has a 10'3" × 4'6" sit-out beside it.</li>
<li>The dining area is 8'5" × 7'6", a little larger than in the 2 BHK plans.</li>
<li>The kitchen is 8'0" × 9'0" with a 4'11" × 3'7" dry balcony.</li>
<li>Two of the three toilets are 4'1" × 7'1" and the third is 6'0" × 4'1".</li>
</ul>
<h2 id="what-to-check">What to check</h2>
<ul>
<li>Which bedroom you will use as the main bedroom, and whether the bed and wardrobe fit.</li>
<li>How the third bedroom sits relative to the kitchen and the entrance.</li>
<li>Whether the single kitchen is large enough for your cooking.</li>
<li>Which towers and floors have the 3 BHK, and what the exact flat faces.</li>
</ul>
<p>Compare with the <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK plans</a> or read <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK vs 3 BHK</a> and the <a href="/blog/the-forestia/3-bhk-flats-in-chikhali-pune/">3 BHK flats guide</a>.</p>
""" + CTA)

g("typical-floor-layout-the-forestia", "plans",
  "The Forestia Typical Floor Layout: Wings and Refuge Floors",
  "The Forestia Chikhali typical floor, first floor and refuge floor layouts: wings, lifts, ducts and which floors are refuge floors, with what to ask.",
  ["The typical floor layout applies to the 1st to 21st floors except 7th, 12th and 17th.",
   "The 7th, 12th and 17th floors are refuge floors with refuge areas marked.",
   "Each wing has lifts, a fire lift and a fire tower in the drawings.",
   "Ask which wing and floor your flat is on and who your neighbours are."],
  """
<h2 id="the-layout">The typical floor</h2>
<p>A floor layout shows how homes are arranged around the lifts. The Forestia brochure includes a first-floor layout, a typical-floor layout for the 1st, 2nd, 3rd, 4th, 5th, 6th, 8th, 9th, 10th, 11th, 13th, 14th, 15th, 16th, 18th, 19th, 20th and 21st floors, and a typical refuge-floor layout for the 7th, 12th and 17th.</p>
@@PLAN:typical-floor-layout@@
<h2 id="whats-on-it">What the drawing shows</h2>
<ul>
<li><strong>Lifts:</strong> each core has lifts of 1.90 × 2.45 m and a fire lift, marked on the drawing.</li>
<li><strong>Fire tower and ducts:</strong> staircases, a fire tower and pressure ducts are drawn beside the lifts.</li>
<li><strong>Passages:</strong> a 1.5 m wide passage runs along the homes.</li>
<li><strong>Homes:</strong> 2 BHK and 3 BHK flats are arranged on both sides of the cores. The same drawing carries the areas for each.</li>
</ul>
<h2 id="refuge">Refuge floors</h2>
<p>On the 7th, 12th and 17th floors the layout shows refuge areas of 82.00 sq m beside the lift core, and 3 BHK homes. A refuge floor is a floor in a tall building where people can wait safely during a fire; it is a safety feature rather than an amenity, but it changes which homes sit on those floors.</p>
<h2 id="first-floor">The first floor</h2>
@@PLAN:first-floor-layout@@
<p>The first-floor layout is similar to the typical floor, with the same cores and homes.</p>
<h2 id="to-ask">What to ask</h2>
<ul>
<li>Which wing and floor is the flat, and what is directly above and below it?</li>
<li>Which homes share a lift lobby with yours, and how many homes use each lift?</li>
<li>Where are the fire tower and the ducts relative to the bedrooms?</li>
<li>Which flats are on the refuge floors?</li>
</ul>
<p>Read the plan of one home in <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK floor plans</a> or <a href="/blog/floor-plans/3-bhk-floor-plan-the-forestia/">the 3 BHK plan</a>, and see <a href="/blog/the-forestia/the-forestia-floor-plans/">home types and areas</a>.</p>
""" + CTA)

g("carpet-area-vs-flat-carpet-the-forestia", "plans",
  "Carpet Area vs RERA Flat Carpet at The Forestia, Explained",
  "Total carpet, RERA flat carpet, sit-out, dry balcony and sale area at The Forestia, Chikhali: what each means and how to compare on a fair basis.",
  ["The total carpet area on The Forestia's plans includes the sit-out and the dry balcony.",
   "The RERA flat carpet area is the area inside the flat.",
   "The sale area at 40% loading is the total carpet area multiplied by 1.4.",
   "Compare projects on RERA flat carpet area and total payable."],
  """
<h2 id="the-terms">The terms on the plans</h2>
<p>Every unit plan in The Forestia's brochure ends with a small table of areas. The columns are easy to confuse, and they change the way you compare prices, so this guide explains them with the printed numbers.</p>
@@UNITTABLE@@
<h2 id="meanings">What each column means</h2>
<ul>
<li><strong>Flat carpet area as per RERA:</strong> the usable area inside the flat. It is the number to compare across projects and to check against the registration.</li>
<li><strong>Sit-out:</strong> an open or semi-open space attached to the living room or a bedroom, listed separately.</li>
<li><strong>Dry balcony:</strong> a small utility balcony beside the kitchen, listed separately.</li>
<li><strong>Total carpet area:</strong> the flat carpet plus the sit-out and the dry balcony.</li>
<li><strong>Total saleable (40%):</strong> the total carpet area plus a 40% loading for common areas, which equals the total carpet multiplied by 1.4.</li>
</ul>
<h2 id="worked">A worked example</h2>
<p>Take the 744 sq ft 2 BHK. In metres the flat carpet is 60.53 sq m, the sit-out 5.97 sq m and the dry balcony 2.63 sq m, which add to 69.13 sq m, or 744.1 sq ft (our arithmetic). The 40% loading takes the sale area to 1,041.8 sq ft. So the same price can be described as a rate on 651.5, 744.1 or 1,041.8 sq ft, and the three rates are very different.</p>
<p>One printed detail to note: the dry balcony is shown as 24.2 sq ft on every plan, while its metric value differs from plan to plan (for example 2.63 sq m on one and 1.65 sq m on another). Use the sq m columns for arithmetic, and ask the sales team for the exact figures for your flat.</p>
<h2 id="how-to-compare">How to compare fairly</h2>
<ol>
<li>Ask for the total payable in writing.</li>
<li>Divide it by the RERA flat carpet area.</li>
<li>Do the same for any other project, using its RERA flat carpet area.</li>
<li>Add costs that are outside each total, such as parking and the maintenance deposit.</li>
</ol>
<h2 id="what-to-check">What to check</h2>
<ul>
<li>Check that the carpet area in the registration matches the area on the plan.</li>
<li>Ask whether the sit-out and the dry balcony are included in the price per sq ft.</li>
<li>Ask which area your agreement will state.</li>
</ul>
<p>See also <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet</a> and the general <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">cost sheet guide</a>.</p>
""" + CTA)

# ---------------------------------------------------------------- one page per carpet area
NOTES = {
    "741": ["This is the smallest of the three 2 BHK plans by total area, but it has the same bedroom, kitchen and dining sizes as the 744 sq ft plan.",
            "The sit-out is 10'4\" × 4'6\" and sits along the living room.",
            "A dry balcony of 3'5\" × 8'3\" sits beside the kitchen."],
    "744": ["The 744 sq ft plan shares its room sizes with the 741 sq ft plan; the difference is a slightly wider living room, 10'6\" × 14'6\", and a sit-out of 10'6\" × 4'6\".",
            "The kitchen is 8'4\" × 9'8\" and the dining area 8'5\" × 6'3\".",
            "The two bedrooms are 10'0\" × 10'9\" and 10'6\" × 10'9\"."],
    "779": ["The 779 sq ft plan is the largest 2 BHK, with a 12'11\" × 10'9\" bedroom and a kitchen of 8'4\" × 10'3\".",
            "The living room is 10'9\" × 14'6\" and the sit-out 10'9\" × 4'6\".",
            "The RERA flat carpet area is 686.6 sq ft, the highest of the 2 BHK plans."],
    "904": ["The 904 sq ft plan is the 3 BHK, with three bedrooms of about 10 ft by 10 ft.",
            "It has three toilets, a dining area of 8'5\" × 7'6\" and a sit-out of 10'3\" × 4'6\".",
            "The RERA flat carpet area is 813.8 sq ft."],
}
SUIT = {
    "741": "It suits a couple or a small family who want a new 2 BHK without paying for extra area. Check that the 10'0\" × 10'9\" bedroom suits your bed and wardrobe.",
    "744": "It suits a small family who want a slightly wider living room. Check the living room against your sofa and television wall.",
    "779": "It suits a family that wants a larger second bedroom and a bigger kitchen without moving to a 3 BHK.",
    "904": "It suits a family with two children, a joint household or someone working from home, who want a third bedroom.",
}
for k in ("741", "744", "779", "904"):
    u = U[k]
    t = f"{u['total'][1]:.0f} sq ft {u['kind']} at The Forestia, Chikhali"
    title = {"741": "741 sq ft 2 BHK Flat in Chikhali: Plan and Room Sizes", "744": "744 sq ft 2 BHK Flat in Chikhali: Plan and Room Sizes",
             "779": "779 sq ft 2 BHK Flat in Chikhali: Plan and Room Sizes", "904": "904 sq ft 3 BHK Flat in Chikhali: Plan and Room Sizes"}[k]
    kind_page = "2-bhk-floor-plans-the-forestia" if u["kind"] == "2 BHK" else "3-bhk-floor-plan-the-forestia"
    g(f"{k}-sq-ft-{u['kind'].split()[0]}-bhk-flat-in-chikhali", "plans", title,
      f"{u['total'][1]:.0f} sq ft {u['kind']} plan at The Forestia, Chikhali: room sizes, RERA flat carpet of {u['flat'][1]} sq ft, sit-out, dry balcony and who it suits.",
      [f"Total carpet area {u['total'][1]} sq ft ({u['total'][0]} sq m); RERA flat carpet {u['flat'][1]} sq ft.",
       f"Sit-out {u['sit'][1]} sq ft and dry balcony {u['dry'][1]} sq ft are added to reach the total.",
       f"The sale area is printed at {u['sale']:,} sq ft (40% loading).", "Room sizes are read from the developer's unit plan."],
      f"""
<h2 id="the-plan">The {u['total'][1]:.0f} sq ft {u['kind']} plan</h2>
<p>This is one of the unit plans printed in The Forestia's brochure for the Chikhali project. A home of {u['total'][1]} sq ft total carpet area here is a {u['kind']}.</p>
@@PLAN:{u['file']}@@
<h2 id="areas">Areas as printed</h2>
<ul>
<li><strong>RERA flat carpet area:</strong> {u['flat'][0]} sq m, {u['flat'][1]} sq ft.</li>
<li><strong>Sit-out:</strong> {u['sit'][0]} sq m, {u['sit'][1]} sq ft.</li>
<li><strong>Dry balcony:</strong> {u['dry'][0]} sq m, {u['dry'][1]} sq ft.</li>
<li><strong>Total carpet area:</strong> {u['total'][0]} sq m, {u['total'][1]} sq ft.</li>
<li><strong>Total saleable area at 40% loading:</strong> {u['sale']:,} sq ft.</li>
</ul>
<h2 id="rooms">Room sizes</h2>
@@ROOMTABLE:{k}@@
<h2 id="layout">What the layout shows</h2>
<ul>{''.join(f'<li>{n}</li>' for n in NOTES[k])}</ul>
<h2 id="who-it-suits">Who it suits</h2>
<p>{SUIT[k]}</p>
<h2 id="next">Next steps</h2>
<p>Ask for the plan of the exact flat with its number and floor, and the written cost sheet. Read <a href="/blog/floor-plans/{kind_page}/">all {u['kind']} plans</a>, <a href="/blog/floor-plans/carpet-area-vs-flat-carpet-the-forestia/">how the areas differ</a> and the <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet guide</a>.</p>
""" + CTA)
