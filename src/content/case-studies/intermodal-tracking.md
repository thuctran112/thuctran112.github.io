---
title: Modernizing intermodal logistics
summary: Product design, UX research, systems thinking
order: 1
company: Swift
logo: swift
accent: "#17468c"
cover: swift-cover.jpg
layout: editorial
lede: Redesigning fragmented operational workflows beyond the limitations of a legacy transportation system.
client: Knight-Swift
timeframe: "2022–2023"
role: Product Designer
team: Design, research, product & engineering
metadata: Simplifying intermodal planning and daily operations
tags: Enterprise · Logistics
projectType: Enterprise product design
platform: Enterprise web
users: Customer service, planners & driver managers
status: Paused pre-launch
protected: true
---

<p class="confidential">Some project details and visual assets are omitted or anonymized to respect confidentiality agreements.</p>

<p class="phase-label">PROJECT OVERVIEW AND ROLE</p>

## My role

<div class="section-intro">I worked within a cross-functional team of designers, a UX researcher, product and project stakeholders, and engineers.</div>

<div class="areas">

<div class="area">

### Research and information architecture

I took part in information inventory and architecture work, worked with the UX researcher on operational workflows, and confirmed the journey and requirements with the product owner.

</div>

<div class="area">

### Interaction and workflow design

I took primary responsibility for the Order Details concepts, designed the interactive timeline, and designed the planning dashboard workflow end to end.

</div>

<div class="area">

### Design system

I established a shared design system on Vue Material and helped maintain consistency as the team grew.

</div>

</div>

### The proposed experience

A connected workspace for managing shipment progress, scheduling appointments, interpreting geographic information, and coordinating planning activities.

<p class="phase-label">THE LOGISTICS CHALLENGE</p>

## One shipment, many possible journeys

Intermodal transportation combines multiple modes of transportation, typically trucks and trains, to move a shipment from its origin to its destination.

<div class="journey-panel">
<section class="journey" aria-labelledby="journey-straight">
<h4 class="journey-title" id="journey-straight">Straightforward journey</h4>
<p class="journey-note">One rail movement.</p>
<ol class="journey-track">
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19Z M-16 19V-2H16V19 M-16 5H16 M-16 12H16"/><path d="M-30 19H30"/></svg></span><span class="journey-label">Origin</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg></span><span class="journey-label">Truck pickup</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg></span><span class="journey-label">Rail transport</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg></span><span class="journey-label">Truck delivery</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19H-25Z M-15 19V-2H15V19"/><path d="M-7 7L-1 13 10 1"/></svg></span><span class="journey-label">Destination</span></li>
</ol>
</section>
<section class="journey" aria-labelledby="journey-multi">
<h4 class="journey-title" id="journey-multi">Multi-stage journey</h4>
<p class="journey-note">Two rail movements, a terminal transfer, and a temporary hold.</p>
<ol class="journey-track">
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19Z M-16 19V-2H16V19 M-16 5H16 M-16 12H16"/><path d="M-30 19H30"/></svg></span><span class="journey-label">Origin</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg></span><span class="journey-label">Truck pickup</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg></span><span class="journey-label">Rail leg A</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#85633B" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-29-11H25 M18-18L25-11 18-4 M29 12H-25 M-18 5L-25 12-18 19"/></svg></span><span class="journey-label">Terminal transfer</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg></span><span class="journey-label">Rail leg B</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#85633B" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-29" y="-17" width="58" height="29" rx="2"/><path d="M-22-10H22 M-22-3H22 M-22 4H22 M-33 21H33 M-23 21V28 M23 21V28"/></svg></span><span class="journey-label">Staging yard</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg></span><span class="journey-label">Truck delivery</span></li>
<li class="journey-link" aria-hidden="true"></li>
<li class="journey-stop"><span class="journey-node"><svg class="journey-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19H-25Z M-15 19V-2H15V19"/><path d="M-7 7L-1 13 10 1"/></svg></span><span class="journey-label">Destination</span></li>
</ol>
</section>
</div>

Throughout the journey, customer service, planners, operations teams and driver managers coordinate appointments, resources, shipment progress and operational exceptions. Every additional stage can introduce new locations, events, tasks and responsibilities.

<p class="disclaimer">Illustrative scenarios only. Intermediate stops and transportation sequences vary by shipment.</p>

<div class="split pattern-d">

<div class="split-left">

## Beyond replacing a legacy system

</div>

<div class="split-right">

Knight-Swift initiated a modernization effort to replace its aging AS/400 intermodal transportation system. The goals were operational efficiency, revenue growth, and a better daily working experience for employees.

The work extended beyond the software. Employees used AS/400, Excel spreadsheets, personal notes, external railway websites, and calls with other departments to get through their days. Stakeholders did not yet have a complete picture of the scope. The product owner identified the Order Details screen as the starting point, because employees used it frequently throughout their workflows. The first milestone was to redesign the Order Details experience and the planning journey for executive review and approval.

**Project status:** paused before launch, because of company-wide cuts.

</div>

</div>

<p class="phase-label">RESEARCH AND FINDINGS</p>

## Understanding the work beyond the system

<div class="research-stats wide">
<div class="research-stat"><span class="research-stat-num">21</span><span class="research-stat-label">users interviewed</span></div>
<div class="research-stat"><span class="research-stat-num">5</span><span class="research-stat-label">departments</span></div>
<div class="research-stat"><span class="research-stat-num">On-site</span><span class="research-stat-label">observation at a Swift operations facility</span></div>
</div>

The research, led by the UX researcher with the design team, also included journey mapping and affinity mapping. Working with the researcher, I looked at how employees used Order Details, what information they needed, and how they communicated with other departments.

Customer service responsibilities extended across the whole shipment.

<div class="stage-grid wide" role="list">
<div class="stage" role="listitem"><span class="stage-num">01</span><h4>Receive request</h4><p class="goal"><span class="tag-label">User goal</span> respond promptly to customer needs.</p><p class="pain"><span class="tag-label">Pain point</span> waiting for operations to confirm capacity.</p></div>
<div class="stage" role="listitem"><span class="stage-num">02</span><h4>Book the shipment</h4><p class="goal"><span class="tag-label">User goal</span> accept suitable shipments.</p><p class="pain"><span class="tag-label">Pain point</span> incomplete customer and capacity data.</p></div>
<div class="stage" role="listitem"><span class="stage-num">03</span><h4>Schedule the shipment</h4><p class="goal"><span class="tag-label">User goal</span> coordinate dates and resources.</p><p class="pain"><span class="tag-label">Pain point</span> overbooking risk, and updates not shared.</p></div>
<div class="stage" role="listitem"><span class="stage-num">04</span><h4>Track the shipment</h4><p class="goal"><span class="tag-label">User goal</span> monitor progress and exceptions.</p><p class="pain"><span class="tag-label">Pain point</span> checking several tools for status.</p></div>
<div class="stage" role="listitem"><span class="stage-num">05</span><h4>Confirm delivery</h4><p class="goal"><span class="tag-label">User goal</span> verify completion and documentation.</p><p class="pain"><span class="tag-label">Pain point</span> missing proof of delivery.</p></div>
</div>

<p class="flow-note">A simplified summary of the customer service journey map. It is a retrospective summary, not the original map.</p>

<div class="photo-pair wide">

<figure>

![Swift intermodal yard building, from a site visit](../../assets/case-studies/swift/approach/yard-building.webp)

<figcaption>Swift intermodal yard visit.</figcaption>

</figure>

<figure>

![Trailers staged across the yard, from a site visit](../../assets/case-studies/swift/approach/yard-trailers.webp)

<figcaption>Trailers staged across the yard.</figcaption>

</figure>

</div>

## Four systemic challenges

<p class="flow-note">A retrospective synthesis of the documented research, not the original research framework.</p>

<div class="findings wide">
<div>
<span class="finding-num">01</span>
<h3>Fragmented information</h3>
<p>Employees gathered and verified shipment information across several systems, often switching tools and updating records by hand.</p>
</div>
<div>
<span class="finding-num">02</span>
<h3>Limited decision-making visibility</h3>
<p>Employees lacked enough visibility into driver capacity, container availability, and operational resources when booking and scheduling.</p>
</div>
<div>
<span class="finding-num">03</span>
<h3>Reactive communication</h3>
<p>Employees relied on follow-up emails and phone calls to learn about changes and exceptions.</p>
</div>
<div>
<span class="finding-num">04</span>
<h3>Operational accountability and revenue risk</h3>
<p>Gaps in delivery verification and required documents could stop completed shipments from being closed and paid.</p>
</div>
</div>

<p class="phase-label">PRIORITIZATION AND SCOPE</p>

## Balancing impact, effort, and product scope

The team ran a feature prioritization workshop with the product owner, using an impact-versus-effort matrix. It was a collaborative activity.

<div class="split pattern-b">

<div class="split-left">

Research surfaced a dependency that shaped the scope question. Missing proof of delivery was a revenue risk. Drivers signed and uploaded delivery documents through a separate driver-facing platform, while the Order Details screen showed only whether an attachment existed. Improving visibility inside the intermodal system would not necessarily resolve the upstream submission.

</div>

<div class="split-right">

<div class="dependency" role="list" aria-label="Simplified dependency, not the actual integration architecture">
<div class="dep-step" role="listitem"><span class="dep-label">1. Driver-facing platform</span><span>Drivers sign and upload delivery documents.</span></div>
<div class="dep-arrow" aria-hidden="true">→</div>
<div class="dep-step" role="listitem"><span class="dep-label">2. Document availability</span><span>Depends on the upstream submission.</span></div>
<div class="dep-arrow" aria-hidden="true">→</div>
<div class="dep-step" role="listitem"><span class="dep-label">3. Order Details</span><span>Shows only an attachment status.</span></div>
</div>

<p class="flow-note">A simplified conceptual dependency, not the actual integration architecture.</p>

</div>

</div>

<p class="phase-label">ORDER DETAILS</p>

## Designing the Order Details experience

Three decisions shaped the screen. Each one starts from the research or the operational problem behind it.

### Translating operational complexity into structure

Fragmented information meant employees gathered and verified details from several systems, so the first question was which information belonged on one screen. Working with the UX researcher, I took part in inventorying the AS/400 information and the additional needs the research uncovered. After confirming requirements with the product owner, I took primary responsibility for sketching the layouts that followed.

Understanding shipment progress meant separating the overall shipment status from the status of each transportation stage and the events inside it. That separation became the basis for the interaction model.

<div class="categories">
<div class="category"><h4>Order identifiers</h4><p>Order, BOL, PO, and seal numbers</p></div>
<div class="category"><h4>Carried by</h4><p>Container or trailer, and driver status</p></div>
<div class="category"><h4>Codes</h4><p>Shipper, consignee, bill-to, and load codes</p></div>
<div class="category"><h4>Companies and contacts</h4><p>Shipper, consignee, and load contacts</p></div>
<div class="category"><h4>Load properties</h4><p>Pieces, weight, hazmat, and temperature</p></div>
<div class="category"><h4>Loading and drop</h4><p>Loading instructions and drop types</p></div>
<div class="category"><h4>Times and schedules</h4><p>Pickup and delivery windows, rail cut-off</p></div>
<div class="category"><h4>Railbill</h4><p>Quote, rail route, and plan number</p></div>
<div class="category"><h4>Events and alerts</h4><p>Dispatches, stop-offs, ETAs, and notifications</p></div>
</div>

<p class="flow-note">A summary of the information inventory, grouped for this case study. It is not the original affinity map.</p>

### Balancing information visibility with technical complexity

Rail moves raised a question of information relevance: how many levels of grouping the screen should add, and what retrieving and flagging the events would cost. I developed design explorations that added a grouping level for rail events.

<div class="compare-pair">
<div class="compare-item is-selected">
<p class="compare-label">Preferred</p>
<h4 class="compare-title">Individual transportation stages</h4>
<div class="compare-visual" role="img" aria-label="Vertical structure: truck pickup, rail leg 1, rail leg 2, and truck delivery are separate stages.">
<div class="stage-node">Truck pickup</div>
<div class="stage-node is-rail">Rail leg 1</div>
<div class="stage-node is-rail">Rail leg 2</div>
<div class="stage-node">Truck delivery</div>
</div>
<p class="compare-text">Each rail leg is its own stage. People can open the leg they need without an extra grouping level.</p>
</div>
<div class="compare-item">
<p class="compare-label">Not preferred</p>
<h4 class="compare-title">Additional grouping level</h4>
<div class="compare-visual" role="img" aria-label="Vertical structure with a grouping level: rail leg 1 and rail leg 2 sit inside a combined rail journey between the truck stages.">
<div class="stage-node">Truck pickup</div>
<div class="stage-group">
<span class="stage-group-label">Combined rail journey</span>
<div class="stage-node is-rail">Rail leg 1</div>
<div class="stage-node is-rail">Rail leg 2</div>
</div>
<div class="stage-node">Truck delivery</div>
</div>
<p class="compare-text">Rail legs sit under a combined rail journey. Retrieving, flagging, and displaying many routine events beneath it was anticipated to add complexity.</p>
</div>
</div>

<p class="flow-note">Illustrative comparison of the two structures. It is not the original exploration artifacts.</p>

The team preferred the flatter structure. Employees generally had limited need to interact with individual routine events while a shipment was traveling by rail, so the flatter structure fit that need. This was a design-stage consideration. Engineering did not formally validate the performance concern, and the team made the final call.

Information density was the other pressure inside each stage. Employees needed to see progress without reading every operational event. I explored showing the most recent past event and the nearest upcoming event by default, with more detail on expansion. Contextual details and actions would sit within the relevant stage. These default visibility rules are proposals from the wireframes. The final prototype does not confirm them.

### Designing around the shipment journey

A shipment could involve multiple rail movements, transfers, appointments, and intermediate stops. Rather than treating these as isolated data points, I designed an interactive timeline that organized information and tasks around the shipment's journey.

After exploring different layouts, we selected a vertical structure because it accommodated varying journey lengths and supported a natural scrolling experience. Expandable stages allowed employees to access operational details without overwhelming the overall view.

We also positioned a map alongside the timeline. Employees were not always familiar with facility locations or ZIP codes, and integrated geographic information was intended to reduce the need to switch to external mapping tools.

<p class="phase-label">THE PROPOSED EXPERIENCE</p>

## A shipment timeline that doubles as a workspace

<p class="showcase-lede">Bringing shipment progress, operational tasks, and geographic context into a single connected experience.</p>

<figure class="figure figure-overview">
<div class="figure-media" role="button" tabindex="0" data-enlarge="enlarge-overview" aria-label="Enlarge image: Original high-fidelity Order Details screen">

![Original high-fidelity Order Details screen: order context at the top, the shipment's transportation stages with appointment scheduling, and the map beside the stages](../../assets/case-studies/swift/order-details/order-details-after.jpg)

</div>
<figcaption>Original high-fidelity screenshot of the Order Details screen. <svg class="figure-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M10.5 7.5v6M7.5 10.5h6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></figcaption>
</figure>

<dialog class="enlarged" id="enlarge-overview" aria-labelledby="enlarge-overview-title">
<p class="enlarged-title" id="enlarge-overview-title">Original high-fidelity screenshot of the Order Details screen</p>

![Original high-fidelity Order Details screen: order context at the top, the shipment's transportation stages with appointment scheduling, and the map beside the stages](../../assets/case-studies/swift/order-details/order-details-after.jpg)

<button type="button" class="enlarged-close" data-close>Close</button>
</dialog>

<div class="detail">
<figure class="figure">
<div class="figure-media" role="button" tabindex="0" data-enlarge="enlarge-scheduling" aria-label="Enlarge image: Scheduling in context">

![Scheduling in context: the expanded pickup appointment with its date and time windows and a three-state confirmation control](../../assets/case-studies/swift/order-details/detail-scheduling-in-context.png)

</div>
<figcaption>Expanded pickup appointment, from the original screenshot. <svg class="figure-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M10.5 7.5v6M7.5 10.5h6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></figcaption>
</figure>
<div class="detail-text">
<p class="detail-marker">01 / Interaction detail</p>
<h3>Scheduling in context</h3>
<p>Appointment scheduling is embedded directly within the relevant shipment stage, keeping operational tasks connected to the shipment journey.</p>
<p>The confirmation control shows Schedule, Pending confirmation, or Confirmed.</p>
</div>
</div>

<dialog class="enlarged" id="enlarge-scheduling" aria-labelledby="enlarge-scheduling-title">
<p class="enlarged-title" id="enlarge-scheduling-title">Expanded pickup appointment</p>

![Scheduling in context: the expanded pickup appointment with its date and time windows and a three-state confirmation control](../../assets/case-studies/swift/order-details/detail-scheduling-in-context.png)

<button type="button" class="enlarged-close" data-close>Close</button>
</dialog>

<div class="detail">
<figure class="figure">
<div class="figure-media" role="button" tabindex="0" data-enlarge="enlarge-stages" aria-label="Enlarge image: Managing information density">

![Collapsed rail transportation stages, each with an expansion control](../../assets/case-studies/swift/order-details/detail-collapsed-stages.png)

</div>
<figcaption>Collapsed transportation stages, from the original screenshot. <svg class="figure-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M10.5 7.5v6M7.5 10.5h6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></figcaption>
</figure>
<div class="detail-text">
<p class="detail-marker">02 / Interaction detail</p>
<h3>Managing information density</h3>
<p>Individual transportation stages can expand when additional detail is needed, keeping the overall journey manageable.</p>
</div>
</div>

<dialog class="enlarged" id="enlarge-stages" aria-labelledby="enlarge-stages-title">
<p class="enlarged-title" id="enlarge-stages-title">Collapsed transportation stages</p>

![Collapsed rail transportation stages, each with an expansion control](../../assets/case-studies/swift/order-details/detail-collapsed-stages.png)

<button type="button" class="enlarged-close" data-close>Close</button>
</dialog>

<div class="detail">
<figure class="figure">
<div class="figure-media" role="button" tabindex="0" data-enlarge="enlarge-map" aria-label="Enlarge image: Geographic context">

![Map and facility popup: the facility information and the route segment beside the stages](../../assets/case-studies/swift/order-details/detail-geographic-context.png)

</div>
<figcaption>Facility information and route segment, from the original screenshot. <svg class="figure-icon" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M10.5 7.5v6M7.5 10.5h6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></figcaption>
</figure>
<div class="detail-text">
<p class="detail-marker">03 / Interaction detail</p>
<h3>Geographic context</h3>
<p>Integrated mapping helps employees interpret unfamiliar facilities and shipment locations without leaving the operational workspace.</p>
</div>
</div>

<dialog class="enlarged" id="enlarge-map" aria-labelledby="enlarge-map-title">
<p class="enlarged-title" id="enlarge-map-title">Facility information and route segment</p>

![Map and facility popup: the facility information and the route segment beside the stages](../../assets/case-studies/swift/order-details/detail-geographic-context.png)

<button type="button" class="enlarged-close" data-close>Close</button>
</dialog>

The stages, the appointment fields, and the three states appear in this screen. How transitions between the states behave has not been independently verified. Default event visibility and filters for notes, rail events, and other event types are proposals, and this screen does not show them.

<p class="phase-label">PLANNING DASHBOARD</p>

## Making complex planning workflows more intuitive

The planning dashboard combines schedule information, geographic context, and drag-and-drop shipment assignment. I designed its workflow end-to-end, including the drag-and-drop interaction. Booking and scheduling decisions depended on resource availability and coordination across operational roles.

<p class="phase-label">DESIGN SYSTEM, OUTCOMES AND REFLECTION</p>

## Building a foundation for consistent delivery

The fixed delivery deadline pushed the team toward reuse. I established a shared design system on Vue Material rather than designing every component from scratch. That left design effort for shipment timelines, mapping, and planning. As the team grew, I helped keep the experience consistent.

## Evaluating the proposed experience

The project did not reach production, so no operational results are available.

In usability testing, users and the product owner responded positively to the timeline, the alerts, and drag-and-drop planning. They described these as faster and clearer than the legacy workflow. That is qualitative design-stage feedback, not a measured improvement.

## What I would approach differently today

<ol class="takeaways">
<li>
<h3>Define scope beyond the interface.</h3>
<p>The project showed how difficult it is to define the scope of an interconnected enterprise product. The screen was only one part of the work, and the operational workflows around it set the real boundaries.</p>
</li>
<li>
<h3>Identify cross-system dependencies earlier.</h3>
<p>I would make cross-platform dependencies explicit, and assess significant business risks earlier, before committing to a broad delivery scope. The proof-of-delivery problem is the example I would start from.</p>
</li>
<li>
<h3>Deliver value through phased modernization.</h3>
<p>I would work through a more phased strategy and look for smaller opportunities that could be evaluated incrementally. This is a reflection, not a claim that the original strategy was wrong, given the constraints at the time.</p>
</li>
</ol>
