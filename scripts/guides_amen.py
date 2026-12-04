# -*- coding: utf-8 -*-
"""Amenity guides built from the brochure's own amenity lists. Sizes, hours and fees are not in the brochure: they are questions to ask."""
import content as C
from content import g, CTA

ASK = ('<h2 id="questions">What to ask the sales team</h2><ul><li>Is this ready at possession, or in a later phase?</li><li>Is it included in maintenance, or chargeable?</li>'
       '<li>How far is it from the wing you are considering?</li><li>Who operates and staffs it after handover, and what are the hours?</li></ul>')
LINKS = '<p>See the full <a href="/blog/the-forestia/the-forestia-amenities/">amenity list</a> and the <a href="/blog/the-forestia/the-forestia-overview/">project overview</a>.</p>'
NOTE = '<p class="note">The brochure lists amenities but not their sizes or timings. Images are supplied by the developer and the final design may differ.</p>'

g("swimming-pool-gyms-and-clubhouse-the-forestia", "amen",
  "Swimming Pool, Gyms and Clubhouse at The Forestia, Chikhali",
  "The Forestia's swimming pool, indoor and open-air gyms and multipurpose hall or clubhouse: what the brochure lists and what to ask before you book.",
  ["The brochure lists a swimming pool, an indoor gym, an open-air gym and a multipurpose hall or clubhouse.",
   "A co-working space and a waiting lounge are also listed.",
   "Size, depth, equipment and timings are not given, so ask.",
   "Check which facilities are chargeable."],
  """
<h2 id="whats-listed">What is listed</h2>
<p>The Forestia's brochure lists a swimming pool, an indoor gym, an open-air gym and a multipurpose hall or clubhouse among its 30+ amenities. The renders show a pool with a wave-patterned tiled wall and a clubhouse building next to a children's play area.</p>
@@IMG:swimming-pool@@
<h2 id="swimming-pool">Swimming pool</h2>
<p>The brochure does not give the pool's size or depth. Ask whether there is a shallow area for children, whether the pool is heated, how it is cleaned and who supervises it. Ask the timings, and whether the pool is open to residents only. Safety matters more than size, so ask about railings, lifeguard cover and rules for children.</p>
<h2 id="gyms">Indoor gym and open-air gym</h2>
<p>A project that lists both an indoor gym and an open-air gym is offering two kinds of workout. Ask for the equipment list of the indoor gym, whether a trainer is on staff, and the opening hours. For the open-air gym, ask what equipment it holds, whether it is shaded and where it sits relative to the play area.</p>
<h2 id="clubhouse">Multipurpose hall and clubhouse</h2>
@@IMG:clubhouse@@
<p>The multipurpose hall or clubhouse is the indoor community space. Ask its capacity, whether it is air-conditioned, whether catering is allowed, the booking charge and the closing time for events. Ask also what else the clubhouse building contains, because the brochure does not say.</p>
<h2 id="co-working">Co-working space and waiting lounge</h2>
<p>A co-working space helps people who work from home some days. Its value depends on seats that can be booked, fast and stable internet and a quiet area for calls. A waiting lounge is a small seating area for visitors and delivery pickups. Ask where each is and whether use is free.</p>
""" + ASK + LINKS + NOTE + CTA)

g("rooftop-amenities-the-forestia", "amen",
  "Rooftop Amenities at The Forestia: Stargazing Deck, Library",
  "The Forestia's rooftop amenities: stargazing deck, amphitheatre, gazebo seating, co-working space, library and toddler play area, with what to check.",
  ["The brochure lists six rooftop amenities.",
   "They are a stargazing deck, an amphitheatre, gazebo seating, a co-working space, a library and a toddler play area.",
   "Ask about access, safety railings, lighting and timings for a rooftop.",
   "Check which wings the rooftop serves."],
  """
<h2 id="whats-listed">What is listed</h2>
<p>The Forestia treats the rooftop as an amenity level of its own. The brochure lists a stargazing deck, an amphitheatre, gazebo seating, a co-working space, a library and a toddler play area under "Rooftop amenities". A rooftop gives open sky and views, but it also needs careful safety and management.</p>
@@IMG:rooftop-amenities-aerial@@
<h2 id="stargazing">Stargazing deck</h2>
<p>A stargazing deck is an open area for looking at the night sky. Ask how it is lit (dim lighting is better for stars), the opening hours and whether groups can book it. Ask how the deck is protected with railings or a parapet, and how it handles wind.</p>
<h2 id="amphitheatre">Amphitheatre and gazebo seating</h2>
<p>These are places for gatherings, small performances and quiet evenings. Ask how many people the amphitheatre holds, whether amplified sound is allowed and until when, since sound carries from a rooftop to the flats below. Ask about shade and drainage for the gazebo seating in the monsoon.</p>
<h2 id="library-and-coworking">Library and co-working space</h2>
<p>A rooftop library and co-working space are quiet indoor areas. Ask whether they are enclosed and air-conditioned, how many seats they have and how internet and power are provided.</p>
<h2 id="toddler-play">Toddler play area</h2>
@@IMG:yoga-and-play-lawn@@
<p>Ask the surface under the equipment, the shade and the fencing, and how the area is supervised. A rooftop play area needs high railings and a secure door, so ask about both.</p>
<h2 id="access">Access and safety</h2>
<ul>
<li>How residents reach the rooftop, and whether it is open to every wing.</li>
<li>Railing height, glass or mesh barriers and lighting.</li>
<li>Rules for children, timings and who holds the key or controls access.</li>
</ul>
""" + ASK + LINKS + NOTE + CTA)

g("kids-play-and-family-spaces-the-forestia", "amen",
  "Kids Play Zones and Family Spaces at The Forestia Chikhali",
  "Play area, jungle-themed play zone, toddler area and family spaces at The Forestia Chikhali: what the brochure lists and what to check on a visit.",
  ["The brochure lists a children's play area, a jungle-themed play zone and a rooftop toddler play area.",
   "A gazebo, a barbeque zone and a guest room serve families and gatherings.",
   "Check surfaces, shade, fencing and visibility from seating.",
   "Ask whether play areas are away from roads and parking."],
  """
<h2 id="whats-listed">What is listed</h2>
<p>For families with children, The Forestia lists a children's play area, a jungle-themed play zone and, on the rooftop, a toddler play area. The renders show colourful play equipment, a patterned play mat and swings beside the clubhouse.</p>
@@IMG:jungle-themed-play-zone@@
<h2 id="play-area">Children's play area</h2>
<p>Look at the surface first: soft rubber or sand is safer than concrete. Ask whether there are separate areas for toddlers and older children, whether there is shade for the afternoon and whether the area is fenced away from the entrance and the parking.</p>
<h2 id="jungle-zone">Jungle-themed play zone</h2>
<p>The theme matches the project's "Live Exotic. Live Forestia." identity. Ask what the zone contains, how it is maintained and how it is lit in the evening.</p>
<h2 id="family-spaces">Spaces for the family</h2>
<ul>
<li><strong>Gazebo and barbeque zone:</strong> for weekend gatherings. Ask about booking and fuel rules for the barbeque.</li>
<li><strong>Multipurpose hall:</strong> for birthdays and festivals. See <a href="/blog/amenity-guides/swimming-pool-gyms-and-clubhouse-the-forestia/">pool, gyms and clubhouse</a>.</li>
<li><strong>Guest room:</strong> the brochure lists a guest room. Ask how it is booked and priced.</li>
<li><strong>Driver's room:</strong> the brochure lists a driver's room, a thoughtful facility for households with a driver.</li>
</ul>
<h2 id="visit">What to look at on a visit</h2>
<ul>
<li>Stand where a parent would sit and check you can see the whole play area.</li>
<li>Check the gate and railing around the play area.</li>
<li>Ask what is built and what is still to come, since renders show the finished design.</li>
</ul>
""" + ASK + LINKS + NOTE + CTA)

g("wellness-gardens-and-yoga-the-forestia", "amen",
  "Yoga, Aroma Garden and Wellness Amenities at The Forestia",
  "The Forestia's yoga and meditation zone, aroma garden, acupressure walkway, decorative water body and gazebo: what is listed and what to ask.",
  ["The brochure lists a yoga and meditation zone, an aroma garden and an acupressure walkway.",
   "A decorative water body and a gazebo add to the landscaped areas.",
   "The project's theme is forest-style living; ask how much of the planting is real green space.",
   "Ask who maintains the landscaping."],
  """
<h2 id="whats-listed">What is listed</h2>
<p>The Forestia's identity is built on forest-style living, and its wellness amenities follow the theme: a yoga and meditation zone, an aroma garden, an acupressure walkway, a decorative water body and a gazebo.</p>
@@IMG:yoga-lawn@@
<h2 id="yoga">Yoga and meditation zone</h2>
<p>A yoga zone needs a quiet, level, shaded space away from traffic. The renders show a lawn with yoga mats and exercise balls. Ask where the zone is, whether it is covered for the monsoon and whether classes are organised.</p>
<h2 id="aroma-garden">Aroma garden</h2>
<p>An aroma garden uses fragrant plants. Ask what is planted, whether the plants are mature at handover and who looks after them. Planting takes time to grow, so ask for the landscape plan.</p>
<h2 id="acupressure">Acupressure walkway</h2>
<p>An acupressure walkway is a path of textured stones for walking barefoot. Ask its length and the surface, and whether it is suitable for older residents.</p>
<h2 id="water-body">Decorative water body and gazebo</h2>
@@IMG:gazebo-seating@@
<p>A decorative water body adds sound and a cooler feel, but it needs pumps and cleaning. Ask who maintains it, whether it is safe for children and how water is recycled. The gazebo is a shaded place to sit; ask about seating and lighting.</p>
<h2 id="sports">A sports court</h2>
<p>The renders also show a walkway beside a green court enclosed with mesh. The brochure's amenity list does not name a court, so ask what the space is for.</p>
@@IMG:sports-court-walkway@@
""" + ASK + LINKS + NOTE + CTA)

g("safety-and-utilities-the-forestia", "amen",
  "Safety and Utilities at The Forestia: STP, EV Charging, PNG",
  "The Forestia's safety and utilities: 24×7 security and CCTV, video door phone, fire safety, STP, EV charging, DG backup, piped PNG and solar water heating.",
  ["The brochure lists 24×7 security with CCTV, multi-tier security, video door phone and intercom.",
   "Utilities include a sewage treatment plant, DG set backup, piped PNG and solar water heating.",
   "EV charging points are marked chargeable.",
   "Ask what each covers and how it is billed."],
  """
<h2 id="whats-listed">What is listed</h2>
<p>These are the amenities you notice least on a visit and rely on most every day. The Forestia's brochure lists 24×7 security with CCTV surveillance, multi-tier security, a video door phone, an intercom, a fire safety system, a DG set for power backup, EV charging points (chargeable), a piped PNG connection from Mahanagar Gas, a sewage treatment plant, a solar water heating system, a garbage disposal system and DTH services.</p>
@@IMG:entrance-lobby@@
<h2 id="security">Security</h2>
<p>Ask how many guards are on duty, how visitors are verified, who monitors the cameras and how long recordings are kept. "Multi-tier security" suggests several layers, such as a gate, a lobby and the door phone; ask what each layer is. The video door phone lets you see a visitor before opening the door.</p>
<h2 id="fire-safety">Fire safety</h2>
<p>The floor layouts show fire lifts, fire towers and refuge floors on the 7th, 12th and 17th. Ask for the fire approval and when the fire system is tested.</p>
<h2 id="power">Power backup and EV charging</h2>
<p>The brochure lists a DG set for power backup but does not say what it covers. Ask whether it supports lifts and common areas only, or flats as well, and what the charge is. EV charging points are listed as chargeable, so ask how many there are, where, and how charging is metered and billed.</p>
<h2 id="water-and-waste">Sewage treatment, water heating and waste</h2>
<p>A sewage treatment plant (STP) treats wastewater for reuse such as gardening or flushing; ask how the treated water is used and who operates the plant. The solar water heating system supplies hot water; ask whether it serves every flat. For garbage, ask how waste is segregated and collected.</p>
<h2 id="png">Piped PNG</h2>
<p>A piped PNG connection is a gas supply from Mahanagar Gas, avoiding cylinders. Ask when the connection will be active, the connection charge and the deposit.</p>
""" + ASK + LINKS + NOTE + CTA)
