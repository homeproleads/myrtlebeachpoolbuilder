"""Site config for myrtlebeachpoolbuilder.com (Myrtle Beach / Horry County, South Carolina)."""

HORRY_WHEN = ("Horry County: When to get a Building Permit", "https://horrycountysc.gov/departments/code-enforcement/permits/building-permit/when-to-get-a-building-permit")
HORRY_AFF = ("Horry County Pool Fence Affidavit (2021 ISPSC)", "https://www.horrycountysc.gov/media/r2sebvu1/pool-fence-affidavit-2021-ispsc.pdf")
MB_CS = ("City of Myrtle Beach Construction Services Department", "https://www.cityofmyrtlebeach.com/departments/construction_services_department.php")
CONWAY = ("City of Conway Construction Services", "https://www.conwaysc.gov/departments/building/")
SURFSIDE = ("Town of Surfside Beach forms", "https://surfsidebeach.org/232/Forms")
GT = ("Georgetown County Swimming Pool and Spa Permit Checklist", "https://www.gtcountysc.gov/DocumentCenter/View/141/Swimming-Pool-and-Spa-Permit-Checklist-PDF")
SCLLR = ("SC Contractor's Licensing Board: Residential Swimming Pool Contractors", "https://llr.sc.gov/clb/clb_pools.aspx")

HORRY_BARRIER = ("Horry County requires pools to conform to the 2021 International Swimming Pool and Spa Code, to be enclosed by barriers and gates, and requires alarms on doors with direct access to the pool where the wall acts as a barrier. "
                 "Barriers, gates, and alarms are checked at the final pool inspection, and the pool may not be used until the county has approved all applicable inspections.")
UNINC = ("{n} is unincorporated, so building permits are issued by Horry County Code Enforcement rather than a city or town. " + HORRY_BARRIER)

CONFIG = dict(
  domain="myrtlebeachpoolbuilder.com",
  name="Myrtle Beach Pool Builder",
  city="Myrtle Beach", county="Horry County", state="South Carolina", state_abbr="SC",
  phone_display="", phone_tel="",
  form_subject="New Myrtle Beach pool lead",
  license_footer="Contractor licensing can be verified with the South Carolina Department of Labor, Licensing and Regulation (LLR), including the Residential Builders Commission and the Contractor's Licensing Board.",
  license_verify_phrase="verify each contractor's South Carolina license with LLR (the Residential Builders Commission or the Contractor's Licensing Board)",
  hero_lead="Tell us about your project and we'll connect you with licensed, insured local pool contractors who serve Myrtle Beach and nearby Grand Strand communities. Free quotes, no obligation.",
  home_services_h2="Pool Projects We Help Grand Strand Homeowners Plan",
  home_local_h2="Planning a Pool on the Grand Strand",
  home_local_html="""<p>The Grand Strand is a coastal market, and coastal ground can behave differently from inland sites. Low-lying lots near the Intracoastal Waterway, marshes, and tidal creeks may have groundwater close to the surface, which can affect excavation. Salt air is also hard on metal, so it is worth asking what equipment, fasteners, and finishes a contractor recommends near the coast.</p>
<p>Permitting is split among several offices. The City of Myrtle Beach Construction Services Department handles permits inside the city, North Myrtle Beach, Surfside Beach, and Conway have their own building departments, unincorporated Horry County is served by Horry County Code Enforcement, and Murrells Inlet is in Georgetown County. Horry County requires pool barriers that meet the International Swimming Pool and Spa Code, so plan the fence or barrier as part of the project, not an afterthought.</p>
<p class="fine">Sources: <a href="https://www.cityofmyrtlebeach.com/departments/construction_services_department.php" rel="nofollow noopener" target="_blank">City of Myrtle Beach Construction Services</a>; <a href="https://www.horrycountysc.gov/media/r2sebvu1/pool-fence-affidavit-2021-ispsc.pdf" rel="nofollow noopener" target="_blank">Horry County Pool Fence Affidavit</a>; <a href="https://thepoolplanner.com/pools/south-carolina/" rel="nofollow noopener" target="_blank">The Pool Planner on coastal South Carolina builds</a>.</p>""",
  cta_text="Send one request and get connected with a local pool contractor serving Myrtle Beach and Horry County.",
  hire_cards=[
    ("Check the license", "In South Carolina, building, servicing, or repairing a residential pool at or above the $10,000 licensing threshold requires either a General Contractor license with the Swimming Pools classification from the Contractor's Licensing Board or a Residential Builder license from the S.C. Residential Builders Commission. Ask for the license number and look it up with LLR."),
    ("Ask for proof of insurance", "Request a current certificate of general liability insurance, and workers' compensation coverage where it applies."),
    ("Get the scope in writing", "Compare written quotes that spell out the pool size, finish, decking, equipment, the pool barrier or fence, permits, and payment schedule."),
    ("Confirm who pulls the permit", "Around Myrtle Beach, pool permits come from the city or town, Horry County Code Enforcement, or Georgetown County, depending on your address. Make sure the contract says who is responsible."),
  ],
  project_types=["New inground concrete / gunite pool", "New fiberglass pool", "New vinyl liner pool", "Pool + spa",
                 "Pool fence / safety barrier", "Pool remodel / resurfacing"],
  services=[
    ("Inground Concrete / Gunite Pools", "Concrete pools are formed on site, so the shape, depth, tanning ledge, and attached spa can be designed around your yard. They offer the most design freedom and typically take the longest to build of the three main inground types."),
    ("Fiberglass Pools", "A pre-formed fiberglass shell is delivered and lowered into the excavation, which usually shortens the installation. Shapes and sizes are limited to the manufacturer's models, and the delivery needs clear access to the backyard."),
    ("Vinyl Liner Pools", "Vinyl liner pools are built with a wall frame and a fitted liner, and they usually have the lowest upfront cost of the three main inground types. The liner is replaced periodically over the life of the pool."),
    ("Pool + Spa Combinations", "An attached or raised spa can be added to many pool designs. Spas add plumbing, equipment, and often a heater, which can affect the permit and the price."),
    ("Pool Fences and Safety Barriers", "Every pool needs a code-compliant barrier. Horry County requires barriers and gates that meet the International Swimming Pool and Spa Code, inspected before the final pool inspection. Ask whether the contractor includes the barrier in the quote or leaves it to you."),
    ("Pool Remodel / Resurfacing", "Resurfacing, new tile and coping, equipment upgrades, and full remodels for existing pools. In South Carolina, residential pool service and repair at or above the licensing threshold also requires a licensed contractor."),
  ],
  services_title="Pool Services in Myrtle Beach, SC: Gunite, Fiberglass, Vinyl, Spas & Remodels",
  services_desc="Compare inground concrete (gunite), fiberglass, and vinyl pools, pool and spa combos, pool barriers, and resurfacing in Myrtle Beach and Horry County, SC. Get connected with licensed local pool contractors.",
  services_lead="A plain-language guide to the pool projects homeowners around Myrtle Beach commonly ask about. Myrtle Beach Pool Builder connects you with licensed, insured local contractors who do this work.",
  services_extra_html="""<section class="svc"><h2>Coastal Considerations</h2>
<p>If your lot is low-lying or close to the water, ask contractors how they handle groundwater during excavation. Near the ocean, ask about corrosion-resistant equipment and hardware. If your property is in a flood zone, ask the permitting office whether extra requirements apply before you finalize the design.</p></section>""",
  areas_title="Pool Builder Service Areas: Myrtle Beach, North Myrtle Beach, Conway & More",
  areas_desc="Pool contractor referrals for Myrtle Beach, North Myrtle Beach, Surfside Beach, Conway, Carolina Forest, Socastee, Little River, and Murrells Inlet, South Carolina.",
  areas_lead="We connect homeowners in these Grand Strand communities with licensed, insured local pool contractors.",
  areas=[
    dict(slug="myrtle-beach", name="Myrtle Beach", county="Horry County",
      intro="Myrtle Beach is the heart of the Grand Strand, with neighborhoods running from the oceanfront back across the Intracoastal Waterway. Lots range from small beach-area yards to larger properties west of the waterway, and vacation-rental homes add their own questions about safety barriers and scheduling around guests.",
      permit="Inside Myrtle Beach city limits, building permits are handled by the City of Myrtle Beach Construction Services Department, which has staff dedicated to residential permits and plans. The city publishes a pool application and requirements document for pool projects. Addresses outside city limits are handled by the surrounding jurisdiction, often Horry County Code Enforcement.",
      permit_src=MB_CS,
      notes=["Confirm whether your property is inside city limits, since that decides which office issues the permit.",
             "If the home is a short-term rental, ask about barrier and alarm requirements and plan construction around bookings.",
             "Smaller lots near the beach may limit pool size and equipment placement; ask for a site plan showing setbacks."]),
    dict(slug="north-myrtle-beach", name="North Myrtle Beach", county="Horry County",
      intro="North Myrtle Beach stretches along the northern Grand Strand, with beach sections and neighborhoods along the Intracoastal Waterway. Many homes here are second homes or rentals, so owners often want a pool that is easy to maintain between visits.",
      permit="Pools inside North Myrtle Beach city limits are permitted by the city. The city's Planning and Development Department handles building permits and inspections. Properties outside city limits are permitted by Horry County Code Enforcement.",
      permit_src=("Horry County: When to get a Building Permit (for unincorporated areas)", "https://horrycountysc.gov/departments/code-enforcement/permits/building-permit/when-to-get-a-building-permit"),
      notes=["Ask the contractor who will schedule city inspections at each stage of the build.",
             "If you are not local year-round, agree on how updates and inspection scheduling will be handled.",
             "Plan the pool barrier early; it generally must be in place before the pool is approved for use."]),
    dict(slug="surfside-beach", name="Surfside Beach", county="Horry County",
      intro="Surfside Beach is a small town on the southern Grand Strand, known as \"The Family Beach,\" between Myrtle Beach and Garden City. Many residential streets have modest lots, so pool size, setbacks, and barrier placement are worth working out early.",
      permit="Pools inside Surfside Beach town limits are permitted by the Town of Surfside Beach, which publishes its building permit application among its forms. Properties outside town limits are permitted by Horry County Code Enforcement.",
      permit_src=SURFSIDE,
      notes=["On smaller lots, ask the contractor to show setbacks and the barrier location on the site plan.",
             "Ask whether the quote includes the pool fence or barrier.",
             "Check for HOA or deed restrictions in your neighborhood."]),
    dict(slug="conway", name="Conway", county="Horry County",
      intro="Conway is the Horry County seat, inland on the Waccamaw River. It has a historic downtown, older neighborhoods, and newer subdivisions on its edges, and it is also home to Horry County Code Enforcement's office.",
      permit="Pools inside Conway city limits are permitted by the City of Conway Construction Services Department, which lists a homeowner application for fences, sheds, and spas/pools and an Affidavit for Pool Permits among its resources. The city also explains how to check whether a property is in its jurisdiction. Properties outside city limits are permitted by Horry County Code Enforcement.",
      permit_src=CONWAY,
      notes=["Use the city's jurisdiction guidance if you are unsure whether your address is inside Conway.",
             "Older lots may have mature trees or limited side access for excavation equipment.",
             "Ask whether the pool permit affidavit is something you or the contractor signs."]),
    dict(slug="carolina-forest", name="Carolina Forest", county="Horry County (unincorporated)",
      intro="Carolina Forest is a large master-planned area west of Myrtle Beach and east of Conway, developed mostly under a master plan created with Horry County. It is made up of many neighborhoods, many with homeowners' associations, so design review is often part of a pool project here.",
      permit=UNINC.format(n="Carolina Forest"),
      permit_src=HORRY_AFF,
      notes=["Check your HOA's architectural guidelines and submit plans for approval before construction.",
             "Newer subdivision lots may have drainage easements; make sure the pool and deck stay clear of them.",
             "Ask the contractor whether they will prepare the documents your HOA requires."]),
    dict(slug="socastee", name="Socastee", county="Horry County (unincorporated)",
      intro="Socastee is an unincorporated community southwest of Myrtle Beach along the Intracoastal Waterway. It includes older neighborhoods, newer subdivisions, and homes near the waterway, where low ground and drainage can be part of the site evaluation.",
      permit=UNINC.format(n="Socastee"),
      permit_src=HORRY_AFF,
      notes=["On lots near the waterway or low areas, ask contractors whether groundwater could affect excavation.",
             "Check whether your property is in a flood zone and ask the county about any added requirements.",
             "Plan the barrier and any door alarms before the final inspection."]),
    dict(slug="little-river", name="Little River", county="Horry County (unincorporated)",
      intro="Little River is an unincorporated community at the northern end of the Grand Strand, near the North Carolina line, with a working waterfront along the Intracoastal Waterway. Homes range from waterfront properties to inland neighborhoods and larger rural lots.",
      permit=UNINC.format(n="Little River"),
      permit_src=HORRY_AFF,
      notes=["Waterfront lots may have additional shoreline or setback considerations; ask the county before finalizing placement.",
             "Ask contractors whether travel to the north end of the Grand Strand affects scheduling.",
             "On larger lots, decide early whether to fence the pool or rely on another compliant barrier."]),
    dict(slug="murrells-inlet", name="Murrells Inlet", county="Georgetown County (unincorporated)",
      intro="Murrells Inlet, known for its MarshWalk, is an unincorporated community about 13 miles south of Myrtle Beach. It is in Georgetown County, not Horry County, so pool permits there go through a different county office.",
      permit="Because Murrells Inlet is unincorporated Georgetown County, pool permits are handled by the Georgetown County Building Division. The county requires a Swimming Pool and Spa Permit Checklist with the building permit application, including a survey showing the pool location, with the water's edge at least 5 feet from side and rear property lines and no encroachment into drainage, utility, or other easements. Barrier plans must comply with the International Swimming Pool and Spa Code, and engineering is required for raised pools and spas.",
      permit_src=GT,
      notes=["Tell contractors your property is in Georgetown County so they plan for that county's submittal requirements.",
             "Near the marsh, ask about groundwater and flood zone requirements.",
             "Georgetown County requires the contractor to certify that the work will not alter existing drainage on the property."]),
  ],
  faq_title="Pool Building FAQ for Myrtle Beach & Horry County, SC: Permits, Licensing, Costs",
  faq_desc="Answers about pool permits and barriers in Horry County and Myrtle Beach, South Carolina pool contractor licensing, and published South Carolina pool cost ranges with sources.",
  faq_h1="Pool Building FAQ: Myrtle Beach &amp; Horry County",
  faq_lead="Common questions about permits, barriers, licensing, and costs for inground pools on the Grand Strand.",
  faqs=lambda D: [
    ("Do I need a permit to build a pool near Myrtle Beach?",
     "In-ground pools are permitted work. Which office issues the permit depends on your address: the City of Myrtle Beach Construction Services Department inside the city, the town or city building department in North Myrtle Beach, Surfside Beach, or Conway, Horry County Code Enforcement in unincorporated Horry County, and Georgetown County for Murrells Inlet. Horry County's permit exemptions cover only certain prefabricated swimming pools less than 24 inches deep.",
     [MB_CS, HORRY_WHEN]),
    ("What pool barrier rules apply in Horry County?",
     "Horry County requires all swimming pools to conform to the 2021 International Swimming Pool and Spa Code and to be enclosed by barriers and gates. Doors with direct access to the pool, where the wall acts as a barrier, must be equipped with an alarm. Barriers, gates, and alarms are inspected at the final pool inspection, and the pool may not be used until the county approves all applicable inspections. Homeowners sign a Pool Fence Affidavit acknowledging these requirements.",
     [HORRY_AFF]),
    ("What license should a pool contractor have in South Carolina?",
     "According to the SC Contractor's Licensing Board, building, servicing, or repairing a residential pool at or above the $10,000 licensing threshold requires either a General Contractor license with the Swimming Pools classification or a Residential Builder license from the S.C. Residential Builders Commission. Ask for the license number and verify it with LLR.",
     [SCLLR]),
    ("Does coastal ground affect pool construction?",
     "It can. Coastal sites in South Carolina can have groundwater close to the surface, and published cost guides note that coastal builds may add dewatering. Ask contractors what they expect on your lot and how unexpected groundwater or soil conditions would be priced.",
     [("The Pool Planner: How Much Does a Pool Cost in South Carolina?", "https://thepoolplanner.com/pools/south-carolina/")]),
    ("Is Murrells Inlet permitted by Horry County?",
     "No. Murrells Inlet is in Georgetown County, so pool permits there go through the Georgetown County Building Division, which has its own Swimming Pool and Spa Permit Checklist.",
     [GT]),
    ("Is Myrtle Beach Pool Builder a pool contractor?",
     "No. " + D + " We do not design, build, or repair pools, and we do not provide quotes ourselves. Contractors you are connected with set their own prices and terms.",
     []),
    ("What does it cost to use this referral service?",
     "Nothing. Requesting quotes through this site is free for homeowners.",
     []),
  ],
  cost_html="""
<section id="costs"><h2>Typical Pool Cost Ranges in South Carolina</h2>
<p>These are published third-party estimates, not quotes from this site or from any specific contractor. Published sources differ widely, so treat them as rough typical ranges. Your price depends on size, finishes, decking, site conditions, and add-ons.</p>
<div class="table-wrap"><table>
<thead><tr><th>Item</th><th>Published typical range</th><th>Source</th></tr></thead>
<tbody>
<tr><td>Inground pool, Myrtle Beach (typical)</td><td>About $70,000&ndash;$125,000</td><td><a href="https://premierpoolsandspas.com/inground-pool-cost-myrtle-beach/" rel="nofollow noopener" target="_blank">Premier Pools &amp; Spas Myrtle Beach</a></td></tr>
<tr><td>Vinyl liner (Myrtle Beach)</td><td>About $50,000&ndash;$85,000</td><td><a href="https://premierpoolsandspas.com/inground-pool-cost-myrtle-beach/" rel="nofollow noopener" target="_blank">Premier Pools &amp; Spas Myrtle Beach</a></td></tr>
<tr><td>Fiberglass (Myrtle Beach)</td><td>About $65,000&ndash;$105,000</td><td><a href="https://premierpoolsandspas.com/inground-pool-cost-myrtle-beach/" rel="nofollow noopener" target="_blank">Premier Pools &amp; Spas Myrtle Beach</a></td></tr>
<tr><td>Concrete / gunite (Myrtle Beach)</td><td>About $90,000&ndash;$150,000</td><td><a href="https://premierpoolsandspas.com/inground-pool-cost-myrtle-beach/" rel="nofollow noopener" target="_blank">Premier Pools &amp; Spas Myrtle Beach</a></td></tr>
<tr><td>16&times;32 pool with basic deck (South Carolina, Southeast rates)</td><td>Vinyl $27,300&ndash;$71,100; fiberglass $35,000&ndash;$81,300; gunite $47,800&ndash;$106,900</td><td><a href="https://thepoolplanner.com/pools/south-carolina/" rel="nofollow noopener" target="_blank">The Pool Planner</a></td></tr>
</tbody></table></div>
<p>The Pool Planner notes that its South Carolina figures use regional Southeast rates and do not include coastal ground conditions, which is one reason local quotes can differ from published ranges.</p>
</section>""",
)
