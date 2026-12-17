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
client: Knight-Swift Transportation
timeframe: "2022–2023"
role: Product designer
team: Cross-functional design, research, product, and engineering team
metadata: Simplifying intermodal planning and daily operations
tags: Enterprise · Logistics
projectType: Enterprise workflow redesign
platform: Web application
users: Customer service representatives, planners, and driver managers
status: Paused before launch
protected: true
---

<p class="confidential">Certain project details and visual assets have been omitted or anonymized to respect confidentiality agreements. This case study focuses on my design approach, responsibilities, and contributions.</p>

<p class="phase-label">PROJECT OVERVIEW AND ROLE</p>

## My role

<div class="section-intro">I worked within a cross-functional team of designers, a UX researcher, product and project stakeholders, and engineers.</div>

### Research and information architecture

- I took part in the information inventory and information architecture exercises.
- I collaborated with the UX researcher to understand operational workflows.
- I confirmed the shipment journey and business requirements with the product owner.

### Interaction and workflow design

- I took primary responsibility for sketching and developing the Order Details design concepts.
- I designed the interactive shipment timeline.
- I designed the planning dashboard workflow end-to-end.

### Design system

- I established a shared design system, using Vue Material as a foundation.
- I helped maintain design consistency as the team expanded.

## The proposed product

The proposed Order Details screen gives employees one workspace for a shipment:

- Order context: identifiers, status, and billing at the top.
- The shipment journey: transportation stages in order, from pickup to delivery.
- Expandable stages: details appear when they are needed.
- Appointment scheduling inside each stage, with three states: Schedule, Pending confirmation, and Confirmed.
- A map beside the stages, showing the locations involved in the shipment.

<p class="phase-label">THE LOGISTICS CHALLENGE</p>

## One shipment, many possible journeys

Intermodal transportation combines multiple modes of transportation, typically trucks and trains, to move a shipment from its origin to its destination. Throughout the journey, customer service, planners, operations teams and driver managers coordinate appointments, resources, shipment progress and operational exceptions.

<div class="routes">

<div class="route">

<h3>Straightforward journey</h3>

<p class="route-note">One rail movement.</p>

<ol class="route-steps">
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19Z M-16 19V-2H16V19 M-16 5H16 M-16 12H16"/><path d="M-30 19H30"/></svg><span class="step-label">Origin</span><span class="step-sub">Shipper</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg><span class="step-label">Truck pickup</span><span class="step-sub">First-mile transport</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg><span class="step-label">Rail transport</span><span class="step-sub">Long-distance journey</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg><span class="step-label">Truck delivery</span><span class="step-sub">Last-mile transport</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19H-25Z M-15 19V-2H15V19"/><path d="M-7 7L-1 13 10 1"/></svg><span class="step-label">Destination</span><span class="step-sub">Delivery</span></li>
</ol>

</div>

<div class="route">

<h3>Multi-stage journey</h3>

<p class="route-note">Two rail movements, a terminal transfer, and a temporary hold.</p>

<ol class="route-steps">
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19Z M-16 19V-2H16V19 M-16 5H16 M-16 12H16"/><path d="M-30 19H30"/></svg><span class="step-label">Origin</span><span class="step-sub">Shipper</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg><span class="step-label">Truck pickup</span><span class="step-sub">First-mile transport</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg><span class="step-label">Rail leg A</span><span class="step-sub">First rail movement</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#85633B" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-29-11H25 M18-18L25-11 18-4 M29 12H-25 M-18 5L-25 12-18 19"/></svg><span class="step-label">Terminal transfer</span><span class="step-sub">By truck</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-26" y="-25" width="52" height="43" rx="8"/><path d="M-17-17H17V-2H-17Z M-21 18L-29 28 M21 18L29 28 M-24 24H24"/><circle cx="-13" cy="9" r="2.5" fill="currentColor"/><circle cx="13" cy="9" r="2.5" fill="currentColor"/></svg><span class="step-label">Rail leg B</span><span class="step-sub">Second rail movement</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#85633B" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-29" y="-17" width="58" height="29" rx="2"/><path d="M-22-10H22 M-22-3H22 M-22 4H22 M-33 21H33 M-23 21V28 M23 21V28"/></svg><span class="step-label">Staging yard</span><span class="step-sub">Temporary hold</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><rect x="-30" y="-18" width="37" height="32" rx="2"/><path d="M7-9H20L30 2V14H7 M13-9V2H29"/><circle cx="-18" cy="16" r="6" fill="white"/><circle cx="21" cy="16" r="6" fill="white"/><path d="M-22-10H-1 M-22-3H-1"/></svg><span class="step-label">Truck delivery</span><span class="step-sub">Last-mile transport</span></li>
<li><svg class="step-icon" viewBox="-36 -36 72 72" aria-hidden="true" fill="none" stroke="#315C78" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M-25 19V-11L0-27 25-11V19H-25Z M-15 19V-2H15V19"/><path d="M-7 7L-1 13 10 1"/></svg><span class="step-label">Destination</span><span class="step-sub">Delivery</span></li>
</ol>

</div>

</div>

Every additional stage can introduce new locations, events, tasks and responsibilities.

<p class="disclaimer">Illustrative scenarios only. Intermediate stops and transportation sequences vary by shipment.</p>

## Beyond replacing a legacy system

Knight-Swift initiated a modernization effort to replace its aging AS/400 intermodal transportation system. The goals were operational efficiency, revenue growth, and a better daily working experience for employees.

The work extended beyond the software. Employees used AS/400, Excel spreadsheets, personal notes, external railway websites, and calls with other departments to get through their days. Stakeholders did not yet have a complete picture of the scope. The product owner identified the Order Details screen as the starting point, because employees used it frequently throughout their workflows. The first milestone was to redesign the Order Details experience and the planning journey for executive review and approval.

**Project status:** paused before launch, because of company-wide cuts.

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
<div class="stage" role="listitem"><span class="stage-num">01</span><h4>Receive request</h4><p><strong>Goal:</strong> respond promptly to customer needs.</p><p><strong>Pain point:</strong> waiting for operations to confirm capacity.</p></div>
<div class="stage" role="listitem"><span class="stage-num">02</span><h4>Book the shipment</h4><p><strong>Goal:</strong> accept suitable shipments.</p><p><strong>Pain point:</strong> incomplete customer and capacity data.</p></div>
<div class="stage" role="listitem"><span class="stage-num">03</span><h4>Schedule the shipment</h4><p><strong>Goal:</strong> coordinate dates and resources.</p><p><strong>Pain point:</strong> overbooking risk, and updates not shared.</p></div>
<div class="stage" role="listitem"><span class="stage-num">04</span><h4>Track the shipment</h4><p><strong>Goal:</strong> monitor progress and exceptions.</p><p><strong>Pain point:</strong> checking several tools for status.</p></div>
<div class="stage" role="listitem"><span class="stage-num">05</span><h4>Confirm delivery</h4><p><strong>Goal:</strong> verify completion and documentation.</p><p><strong>Pain point:</strong> missing proof of delivery.</p></div>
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
<h3>01. Fragmented information</h3>
<p>Employees gathered and verified shipment information across several systems, often switching tools and updating records by hand.</p>
</div>
<div>
<h3>02. Limited decision-making visibility</h3>
<p>Employees lacked enough visibility into driver capacity, container availability, and operational resources when booking and scheduling.</p>
</div>
<div>
<h3>03. Reactive communication</h3>
<p>Employees relied on follow-up emails and phone calls to learn about changes and exceptions.</p>
</div>
<div>
<h3>04. Operational accountability and revenue risk</h3>
<p>Gaps in delivery verification and required documents could stop completed shipments from being closed and paid.</p>
</div>
</div>

<p class="phase-label">PRIORITIZATION AND SCOPE</p>

## Balancing impact, effort, and product scope

The team ran a feature prioritization workshop with the product owner, using an impact-versus-effort matrix. It was a collaborative activity.

Research surfaced a dependency that shaped the scope question. Missing proof of delivery was a revenue risk. Drivers signed and uploaded delivery documents through a separate driver-facing platform, while the Order Details screen showed only whether an attachment existed. Improving visibility inside the intermodal system would not necessarily resolve the upstream submission.

<div class="dependency" role="list" aria-label="Simplified dependency, not the actual integration architecture">
<div class="dep-step" role="listitem"><span class="dep-label">1. Driver-facing platform</span><span>Drivers sign and upload delivery documents.</span></div>
<div class="dep-arrow" aria-hidden="true">→</div>
<div class="dep-step" role="listitem"><span class="dep-label">2. Document availability</span><span>Depends on the upstream submission.</span></div>
<div class="dep-arrow" aria-hidden="true">→</div>
<div class="dep-step" role="listitem"><span class="dep-label">3. Order Details</span><span>Shows only an attachment status.</span></div>
</div>

<p class="flow-note">A simplified conceptual dependency, not the actual integration architecture.</p>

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

<div class="pair wide">

<figure>

![Early wireframe of the Order Details screen, with its information grouped into a timeline and map layout](../../assets/case-studies/swift/visuals-v2/15a-lofi-redacted.png)

<figcaption>Early wireframe. Redacted historical design, supplied by the designer.</figcaption>

</figure>

<figure>

![High-fidelity proposal of the Order Details screen, with appointment controls and shipment context](../../assets/case-studies/swift/visuals-v2/06-order-details-redacted.png)

<figcaption>High-fidelity proposal. Redacted historical design, supplied by the designer.</figcaption>

</figure>

</div>

### Balancing information visibility with technical complexity

Rail moves raised a question of information relevance: how many levels of grouping the screen should add, and what retrieving and flagging the events would cost. I developed design explorations that added a grouping level for rail events. The team preferred a flatter structure.

<div class="split split-even rail-compare wide">

<div class="split-left">

#### Individual transportation stages (preferred)

Each rail leg is its own stage. People can open the leg they need without an extra grouping level.

</div>

<div class="split-right">

#### Additional grouping level (not preferred)

Rail legs sit under a combined rail journey. Retrieving, flagging, and displaying many routine events beneath it added complexity.

</div>

</div>

<p class="flow-note">A retrospective summary of the rail-event explorations, not the original artifacts.</p>

Employees generally had limited need to interact with individual routine events while a shipment was traveling by rail, so the flatter structure fit that need. This was a design-stage consideration. Engineering did not formally validate the performance concern, and the team made the final call.

Information density was the other pressure inside each stage. Employees needed to see progress without reading every operational event. I explored showing the most recent past event and the nearest upcoming event by default, with more detail on expansion. Contextual details and actions would sit within the relevant stage. These default visibility rules are proposals from the wireframes. The final prototype does not confirm them.

### Designing around the shipment journey

Fragmented navigation meant people moved between screens to follow one shipment, and the task they needed could sit far from the progress it depended on. I designed the interactive shipment timeline so stages, their events, and related tasks sit together. Vertical scrolling felt like a natural way to move through a multi-stage shipment. Appointment scheduling lives inside each stage, with three states: Schedule, Pending confirmation, and Confirmed.

Employees were not always familiar with the ZIP codes, facilities, and locations in a shipment. The timeline sits beside a map of those locations, so people can interpret a location without leaving the screen or looking it up in a separate tool.

<p class="phase-label">THE PROPOSED EXPERIENCE</p>

## Final product experience

<figure class="product-shot">

![Order Details screen: order context at the top, the shipment's transportation stages with appointment scheduling, and the map area, which is withheld](../../assets/case-studies/swift/visuals-v2/06-order-details-redacted.png)

<figcaption>Redacted screenshot supplied by the designer. Identifying values are removed, and the map area is withheld.</figcaption>

</figure>

- **Order context.** Identifiers, status, and billing grouped at the top.
- **Journey sequence.** Transportation stages in order.
- **Expandable stages.** Details appear when needed.
- **In-context appointment tasks.** Scheduling fields inside each appointment.
- **Workflow states.** Schedule, Pending confirmation, and Confirmed.
- **Map placement.** Geographic context beside the stages.

The stages, the appointment fields, and the three states appear in this screen. How transitions between the states behave has not been independently verified. Default event visibility and filters for notes, rail events, and other event types are proposals, and this screen does not show them.

<p class="phase-label">PLANNING DASHBOARD</p>

## Making complex planning workflows more intuitive

The planning dashboard combines schedule information, geographic context, and drag-and-drop shipment assignment. I designed its workflow end-to-end, including the drag-and-drop interaction. Booking and scheduling decisions depended on resource availability and coordination across operational roles.

<p class="phase-label">DESIGN SYSTEM, OUTCOMES AND REFLECTION</p>

## Building a foundation for consistent delivery

The fixed delivery deadline pushed the team toward reuse. I established a shared design system on Vue Material rather than designing every component from scratch. That left design effort for shipment timelines, mapping, and planning. As the team grew, I helped keep the experience consistent.

## Evaluating the proposed experience

The project did not reach production, so no operational results are available.

In usability testing, users and the product owner responded positively to the timeline, the alerts, and drag-and-drop planning. They saw these as "faster and clearer than the legacy workflow." That is qualitative design-stage feedback, not a measured improvement.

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
