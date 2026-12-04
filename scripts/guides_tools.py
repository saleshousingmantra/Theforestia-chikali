# -*- coding: utf-8 -*-
"""Calculators (static, client-side, illustrative) and buyer-process topic pages. No prices, dates or reviews are invented."""
import content as C
from content import g, CTA

CALC_JS = """<script>
(function(){
 var $=function(i){return document.getElementById(i)};
 var f=function(n){return '₹'+Math.round(n).toLocaleString('en-IN')};
 function emi(){var p=+$('c-price').value||0,d=+$('c-down').value||0,r=(+$('c-rate').value||0)/1200,n=(+$('c-years').value||0)*12;
  var loan=p*(1-d/100),e=r?loan*r*Math.pow(1+r,n)/(Math.pow(1+r,n)-1):loan/(n||1);
  $('o-loan').textContent=f(loan);$('o-emi').textContent=f(e);$('o-int').textContent=f(e*n-loan);$('o-down').textContent=f(p*d/100);$('o-inc').textContent=f(e/0.4)}
 function cost(){var ids=['k-base','k-floor','k-park','k-club','k-stamp','k-reg','k-gst','k-other'],t=0;
  ids.forEach(function(i){t+=+$(i).value||0});$('k-total').textContent=f(t);var a=+$('k-area').value||0;$('k-ps').textContent=a?f(t/a):'—'}
 ['c-price','c-down','c-rate','c-years'].forEach(function(i){if($(i))$(i).addEventListener('input',emi)});
 ['k-base','k-floor','k-park','k-club','k-stamp','k-reg','k-gst','k-other','k-area'].forEach(function(i){if($(i))$(i).addEventListener('input',cost)});
 if($('c-price'))emi();if($('k-base'))cost();
 var s=$('c-area-pick');if(s)s.addEventListener('change',function(){if(this.value){$('k-area').value=this.value;cost()}});
})();
</script>"""


def field(i, lab, val, step="1"):
    return f'<div class="cf"><label for="{i}">{lab}</label><input id="{i}" type="number" inputmode="decimal" min="0" step="{step}" value="{val}"></div>'


def li(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


EMI_NOTES = ('<h2 id="formula">How the EMI is worked out</h2><p>The calculator uses the standard reducing-balance formula: EMI = P × r × (1 + r)^n / ((1 + r)^n − 1), where P is the loan amount, r is the monthly interest rate (the yearly rate divided by 12 and by 100) and n is the number of monthly instalments. Banks may round differently, add processing fees or change the rate over time, so your bank\'s schedule is the one that counts.</p>'
             '<h2 id="faq">Quick answers</h2><p><strong>Does a longer tenure save money?</strong> It lowers the monthly EMI but raises the total interest you pay over the loan.</p>'
             '<p><strong>What is the 40% figure?</strong> A common rule of thumb that total EMIs should stay below about 40% of take-home income. Lenders set their own limits.</p>'
             '<p><strong>Are maintenance and parking included?</strong> No. Add them from the cost sheet using the <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a>.</p>')

g("home-loan-emi-calculator", "tool", "Home Loan EMI Calculator for a Chikhali Flat",
  "Free home loan EMI calculator for a flat at The Forestia, Chikhali or anywhere in Pune: enter price, down payment, rate and tenure. Figures are illustrative.",
  ["Fill in your total payable, down payment, rate and tenure.", "The default numbers are an example; the cost sheet totals for The Forestia are on the price page.",
   "A longer tenure lowers the EMI but raises total interest.", "Your bank's offer will differ."],
  '<h2 id="calc">Home loan EMI calculator</h2><p>The starting value is only an example: replace it with the total value from the cost sheet (see the Forestia price page for the listed totals). All numbers are illustrative.</p>'
  '<form class="calc" onsubmit="return false">' + field("c-price", "Home price or total payable (₹), example value", 10000000, "1000") + field("c-down", "Down payment (%)", 20, "1") + field("c-rate", "Interest rate (% a year)", 9, "0.05") + field("c-years", "Loan tenure (years)", 20, "1") +
  '<dl class="out" aria-live="polite"><div><dt>Loan amount</dt><dd id="o-loan"></dd></div><div><dt>Monthly EMI</dt><dd id="o-emi"></dd></div><div><dt>Total interest</dt><dd id="o-int"></dd></div><div><dt>Down payment</dt><dd id="o-down"></dd></div><div><dt>Income at 40% EMI rule</dt><dd id="o-inc"></dd></div></dl></form>'
  '<p class="note">The 40% income figure is a common rule of thumb, not a lender decision. Maintenance, parking and other charges are not included.</p>'
  '<h2 id="how">How to use it</h2>' + li(["Start with the total payable from the cost sheet, not the base price.", "Try 8%, 9% and 10% to see how a rate change affects the EMI.", "Compare 15, 20 and 25 year tenures: a longer tenure lowers the EMI but raises total interest.", "Keep a buffer for registration, parking, deposits and interiors, which are usually paid from your own funds."]) +
  EMI_NOTES + '<p>Related: <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">price and cost sheet</a> and <a href="/blog/buying-guides/how-to-read-a-flat-cost-sheet/">how to read a flat cost sheet</a>.</p>' + CALC_JS + CTA)

g("total-flat-cost-calculator", "tool", "Total Flat Cost Calculator: Price Plus Charges",
  "Add the base price, parking, club charges, stamp duty, registration, GST and deposits from your cost sheet to see the total payable and the rate per sq ft.",
  ["Type every line of your written cost sheet.", "Compare the total per sq ft of RERA flat carpet area across projects.",
   "Nothing is pre-filled except example carpet areas from the brochure.", "Charges vary, so use your own cost sheet."],
  '<h2 id="calc">Total flat cost calculator</h2><p>Add up everything on the cost sheet. We pre-fill no amounts, because stamp duty, registration, GST and other charges depend on your case and change over time. Type the amounts from your own cost sheet, then choose an area to divide by.</p>'
  '<form class="calc" onsubmit="return false">' + field("k-base", "Base price (₹)", 0, "1000") + field("k-floor", "Floor rise and other price add-ons (₹)", 0, "1000") + field("k-park", "Parking (₹)", 0, "1000") + field("k-club", "Club and amenity charges (₹)", 0, "1000") +
  field("k-stamp", "Stamp duty (₹)", 0, "1000") + field("k-reg", "Registration (₹)", 0, "1000") + field("k-gst", "GST where applicable (₹)", 0, "1000") + field("k-other", "Maintenance deposit and other charges (₹)", 0, "1000") +
  '<div class="cf"><label for="c-area-pick">Fill the area from a printed plan</label><select id="c-area-pick"><option value="">Choose an area</option><option value="649.2">2 BHK, RERA flat carpet 649.2 sq ft</option><option value="651.5">2 BHK, RERA flat carpet 651.5 sq ft</option><option value="686.6">2 BHK, RERA flat carpet 686.6 sq ft</option><option value="813.8">3 BHK, RERA flat carpet 813.8 sq ft</option></select></div>'
  + field("k-area", "Area to divide by (sq ft)", 649.2, "0.1") +
  '<dl class="out" aria-live="polite"><div><dt>Total payable</dt><dd id="k-total"></dd></div><div><dt>Total per sq ft of the area above</dt><dd id="k-ps"></dd></div></dl></form>'
  '<h2 id="how">How to use it</h2>' + li(["Ask the sales team for every line of the cost sheet in writing.", "Divide by the RERA flat carpet area to compare projects fairly; the total carpet area includes the sit-out and dry balcony, so it gives a lower rate.", "Keep interiors and moving costs separate in your budget."]) +
  '<h2 id="items">What usually appears on a cost sheet</h2>' + li(["Base price: an area multiplied by a rate. Ask which area.", "Floor rise, view or corner premiums, if any.", "Parking, which is often charged separately.", "Club and amenity charges and a maintenance deposit.", "Stamp duty, registration and GST where applicable; rates change, so confirm current figures with a registered professional."]) +
  '<p>Related: <a href="/blog/calculators/home-loan-emi-calculator/">home loan EMI calculator</a> and <a href="/blog/floor-plans/carpet-area-vs-flat-carpet-the-forestia/">carpet area versus flat carpet area</a>.</p>' + CALC_JS + CTA)

# ---------------------------------------------------------------- buyer-process topic pages
g("the-forestia-brochure", "topic", "The Forestia Brochure: What It Shows and What It Leaves Out",
  "What the Forestia Chikhali brochure contains, from project facts and unit plans to the location chart, and the details it does not give that you should ask for.",
  ["The brochure covers project facts, amenities, unit plans, retail layout and a location chart.", "It gives no possession date or map coordinates; prices and the MahaRERA number come from the developer's cost sheet.",
   "Two printed details need confirming: a plan titled 3BHK that is a 2 BHK, and a constant dry-balcony figure.", "Ask for the sales team's current brochure and cost sheet in writing."],
  """
<h2 id="inside">What is inside</h2>
<p>The Forestia brochure shared with us by the sales team is a coffee-table style document. It opens with the project line "Live Exotic. Live Forestia." and describes 2 and 3 BHK homes and retail shops on 2 acres, with 3 towers of 21 floors, 5 wings and 30+ amenities. Later pages show renders, the amenity lists, the typical, first-floor and ground-floor layouts, the unit plans, a location chart and the developer pages.</p>
@@IMG:aerial-view@@
<h2 id="useful">What is useful for a buyer</h2>
<ul>
<li><strong>Unit plans with room sizes:</strong> four plans print the size of every room and four areas. Read them in <a href="/blog/floor-plans/2-bhk-floor-plans-the-forestia/">2 BHK floor plans</a> and the <a href="/blog/floor-plans/3-bhk-floor-plan-the-forestia/">3 BHK floor plan</a>.</li>
<li><strong>The typical floor layout:</strong> it shows the wings, lifts and the 7th, 12th and 17th refuge floors. See the <a href="/blog/floor-plans/typical-floor-layout-the-forestia/">typical floor guide</a>.</li>
<li><strong>The location chart:</strong> category-wise distances, which we group in <a href="/blog/locality/getting-around-chikhali/">getting around Chikhali</a>.</li>
<li><strong>The amenity lists:</strong> grouped on our <a href="/blog/the-forestia/the-forestia-amenities/">amenities page</a>.</li>
</ul>
<h2 id="missing">What it does not give</h2>
<p>The brochure states no possession date and no map coordinates. The total value of each home and the MahaRERA registration number (PM1260002602656) come from the developer's cost sheet. These details matter most before you pay a token, so confirm each in writing: the <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">cost sheet</a>, the <a href="/blog/the-forestia/the-forestia-rera-details/">registration number</a> and the declared date. A brochure is marketing material; the registration and the agreement are the documents that bind the promoter.</p>
<h2 id="check">Details to confirm with the sales team</h2>
<ul>
<li>The unit plan page headed "3BHK" in the brochure is actually a 2 BHK plan; ask which plan the heading was meant for.</li>
<li>Every plan prints the dry balcony as 24.2 sq ft although its size in metres differs between plans. Ask which figure is correct, because it feeds into the total carpet area.</li>
<li>Whether the renders show the final design, the final planting and the final finishes.</li>
</ul>
<h2 id="how-to-use">How to use a brochure well</h2>
<ol>
<li>Note every number you rely on, and the page it came from.</li>
<li>Ask for the same number in the cost sheet or the agreement draft.</li>
<li>Compare unit plans by the RERA flat carpet area, not by the headline size.</li>
<li>Visit the site and the sales gallery, and compare what you see with the renders.</li>
</ol>
<p>For a quick summary of the project read the <a href="/blog/the-forestia/the-forestia-overview/">overview</a>.</p>
""" + CTA)

g("the-forestia-possession-date", "topic", "The Forestia Chikhali Possession Date: How to Find It",
  "The Forestia Chikhali possession date: the brochure gives none, so here is where to find the declared date on MahaRERA and what to ask before you book.",
  ["The brochure does not state a possession date.", "The date that counts is the one declared on the project's MahaRERA registration.",
   "Ask for the date and the payment-linked construction stages in writing.", "Do not rely on a verbal date."],
  """
<h2 id="status">What we know</h2>
<p>The Forestia brochure does not state a possession date, and we do not publish one. Any date you hear from anyone should be checked against the project's registration. A date quoted verbally has no legal weight; the date in the registration and in the agreement for sale does.</p>
<h2 id="where">Where to find the declared date</h2>
<ol>
<li>Ask the sales team for the MahaRERA registration number. See <a href="/blog/the-forestia/the-forestia-rera-details/">RERA details</a>.</li>
<li>Open the <a href="https://maharera.maharashtra.gov.in/" target="_blank" rel="noopener">MahaRERA website</a> and search the project.</li>
<li>Read the proposed date of completion and any extension recorded against it.</li>
<li>Check whether the registration covers all three towers or only some.</li>
</ol>
<h2 id="phases">Towers, wings and phases</h2>
<p>The Forestia has 3 towers and 5 wings. Ask whether they are built together or in phases, and which wing you are considering. A home in a later wing can have a later date. The <a href="/blog/floor-plans/typical-floor-layout-the-forestia/">typical floor layout</a> shows how the wings are arranged.</p>
<h2 id="payments">Linking payments to progress</h2>
<ul>
<li>Ask for the payment schedule and whether instalments are linked to construction stages.</li>
<li>Compare each stage with what you can see on site before you pay.</li>
<li>Keep every receipt and the demand letters together.</li>
</ul>
<h2 id="delay">If a date slips</h2>
<p>The agreement for sale sets out what happens if possession is delayed. Read that clause before you sign, and ask a lawyer to explain what it means in your case. The <a href="/blog/buying-guides/new-launch-flat-buying-checklist/">new-launch checklist</a> lists the other documents to read.</p>
<h2 id="ask">Questions to ask</h2>
<ul>
<li>What is the date on the registration, and is any extension recorded?</li>
<li>Which towers are first, and where is my wing in the order?</li>
<li>What does the agreement say about delay and refund?</li>
</ul>
""" + CTA)

g("the-forestia-site-visit-checklist", "topic", "The Forestia Site Visit Checklist: What to Look At",
  "A checklist for visiting The Forestia Chikhali: what to check at the site, the sales gallery and on the road, with questions to ask and documents to request.",
  ["Visit at your own commute hours, not only on a quiet weekend.", "Compare what you see with the renders and the plans.",
   "Ask for the cost sheet, registration number and plan of your exact flat.", "Take notes and photographs."],
  """
<h2 id="before">Before you go</h2>
<ul>
<li>Read the <a href="/blog/the-forestia/the-forestia-overview/">project overview</a> and decide which home type you want: see <a href="/blog/buying-guides/2-bhk-vs-3-bhk-the-forestia/">2 BHK vs 3 BHK</a>.</li>
<li>Open the unit plan you are interested in so you can compare it with the sales gallery model.</li>
<li>Plan to arrive by road at the hour you would travel to work.</li>
</ul>
<h2 id="road">On the road</h2>
<ol>
<li>Drive from the Pune-Nashik Highway (about 1.6 km on the developer's chart) to the site on Dehu-Alandi Road and note the road width and traffic.</li>
<li>Look for the bus stand (about 500 m on the chart) and note the walk.</li>
<li>Check how the road looks after rain if you can.</li>
</ol>
<h2 id="site">At the site</h2>
<ul>
<li>Which towers are built, which are under way and which have not started.</li>
<li>The level of the road, the entrance and the retail street; see the <a href="/blog/the-forestia/the-forestia-retail-shops/">retail shops guide</a>.</li>
<li>Where the amenities are planned, compared with the <a href="/blog/the-forestia/the-forestia-amenities/">amenity list</a>.</li>
<li>Noise, dust and neighbouring land use.</li>
</ul>
<h2 id="gallery">In the sales gallery</h2>
<ul>
<li>Compare the model flat with the printed room sizes. Measure a room if you can.</li>
<li>Ask which fittings and finishes are included and which are shown only for display.</li>
<li>Ask for the plan of your exact flat with its number and floor, and which way it faces.</li>
</ul>
<h2 id="papers">Documents to request</h2>
<ul>
<li>The written cost sheet and payment plan; see <a href="/blog/how-to-read-a-flat-cost-sheet-placeholder/">how to read a cost sheet</a>.</li>
<li>The MahaRERA registration number and the declared possession date.</li>
<li>A draft of the agreement for sale to read at home.</li>
</ul>
<h2 id="after">After the visit</h2>
<p>Write down what you saw and what you were told, then test your budget with the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a>. Visit two other projects the same way before you decide.</p>
""".replace("/blog/how-to-read-a-flat-cost-sheet-placeholder/", "/blog/buying-guides/how-to-read-a-flat-cost-sheet/") + CTA)

g("home-loan-checklist-for-a-chikhali-flat", "topic", "Home Loan Checklist for a New Flat in Chikhali, Pune",
  "A practical home loan checklist for buying a new flat in Chikhali: documents to gather, what to compare between lenders and how to test your EMI.",
  ["Gather income, identity and bank documents before you approach lenders.", "Compare the total cost of the loan, not only the headline rate.",
   "Check whether the project is on a lender's approved list.", "Test your EMI with the calculator, and keep a cash buffer."],
  """
<h2 id="start">Start with the budget</h2>
<p>Decide what you can pay as a down payment and what monthly EMI you can carry. A common rule of thumb keeps total EMIs below about 40% of take-home income, but each lender sets its own limits. Use the <a href="/blog/calculators/home-loan-emi-calculator/">EMI calculator</a> with the total payable from your written <a href="/blog/the-forestia/the-forestia-price-and-cost-sheet/">cost sheet</a>.</p>
<h2 id="documents">Documents to gather</h2>
<ul>
<li>Identity and address proof for every applicant.</li>
<li>Recent salary slips and bank statements, or income-tax returns and business proofs if self-employed.</li>
<li>Details of existing loans and cards.</li>
<li>The cost sheet, the allotment or booking details and, later, the agreement for sale.</li>
</ul>
<h2 id="compare">What to compare between lenders</h2>
<ul>
<li>The interest rate, whether it floats, and how the lender passes on changes.</li>
<li>Processing fees, legal and technical charges and any prepayment or foreclosure charges.</li>
<li>The tenure options and how part payments are handled.</li>
<li>How the lender releases money for an under-construction flat: usually in stages linked to construction.</li>
</ul>
<h2 id="project">Check the project too</h2>
<p>Lenders look at the project as well as the buyer. Ask the sales team which banks have approved The Forestia. Read the <a href="/blog/the-forestia/the-forestia-rera-details/">RERA details</a> page and verify the registration before you sign a sanction letter.</p>
<h2 id="costs">Costs outside the loan</h2>
<p>The loan rarely covers everything. Budget for the down payment, stamp duty and registration, parking, club and maintenance deposits, and moving and interiors. The <a href="/blog/calculators/total-flat-cost-calculator/">total flat cost calculator</a> adds the lines of your cost sheet.</p>
<h2 id="mistakes">Mistakes to avoid</h2>
<ul>
<li>Comparing only the headline rate and ignoring fees.</li>
<li>Stretching the EMI to the limit so that a rate rise becomes a problem.</li>
<li>Paying a large token before the loan eligibility is clear.</li>
</ul>
<p>Our figures are general guidance, not financial advice. Confirm terms with your lender and a registered professional.</p>
""" + CTA)
