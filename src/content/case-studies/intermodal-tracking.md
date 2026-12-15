---
title: Planning System for Intermodal Logistics
summary: Product design, UX research, systems thinking
order: 1
company: Swift
logo: swift
accent: "#17468c"
cover: swift-cover.jpg
timeframe: "2022 to 2023"
role: Product designer
team: Software Engineer, Project Manager, UX Researcher, UI Designer
metadata: Simplifying intermodal planning and daily operations
tags: Enterprise · Logistics
cardTitle: Modernizing intermodal logistics
projectType: Enterprise workflow redesign
platform: Web
users: Customer service and operations staff
protected: true
---

CONTEXT

## The problem

At Swift, customer service reps had no reliable way to track a load's status. They had to check three or more separate systems, and often learned about delays only when a customer called, costing hours of avoidable rework each week. Research also surfaced a separate revenue risk: missing proof-of-delivery uploads.

DISCOVERY

## The approach

Working under a fixed deadline with one designer for most of the project, I partnered with the UX researcher who led it to interview 21 users across five departments, synthesized through affinity mapping into a journey map. We also visited a Swift operations site to observe workflows directly. As the deadline approached, I shifted to building a shared design system so the team could move from validated workflows straight into production-ready mockups.

<div class="photo-pair">

<figure>

![Swift intermodal yard building](../../assets/case-studies/swift/approach/yard-building.webp)

<figcaption>Swift intermodal yard visit.</figcaption>

</figure>

<figure>

![Trailers staged across the yard](../../assets/case-studies/swift/approach/yard-trailers.webp)

<figcaption>Trailers staged across the yard.</figcaption>

</figure>

</div>

<div class="photo-stack">

<figure>

![Journey mapping session board](../../assets/case-studies/swift/approach/journey-board.webp)

<figcaption>Journey mapping session on the load lifecycle, from customer request to delivery.</figcaption>

</figure>

<figure>

![Dispatch and driver workflow mapping board](../../assets/case-studies/swift/approach/dispatch-board.webp)

<figcaption>Dispatch and driver workflow mapping, with pain points marked for each step.</figcaption>

</figure>

</div>

<figure>

![Journey map](../../assets/case-studies/swift/key-decisions/scoping%20/CS%20Karla%20-%20User%20Journey%20Map%20v2.jpg)

<figcaption>Journey map of the load lifecycle, from customer request to delivery, with pain points for each phase.</figcaption>

</figure>

## My contribution

- Conducted research and synthesis alongside the UX researcher: conducted interviews, built the journey map, and identified the core problem and a separate revenue-risk finding
- Made the scoping call to flag the revenue-risk finding rather than expand the project
- Built the project's design system from the ground up
- Designed the interactive timeline, turning it from a display into a tool
- Designed the planning dashboard's workflow end-to-end
- Maintained design consistency across the team after a second designer joined mid-project


## Key decisions

<div class="decisions">


- **Scoping:** Identified a revenue-risk finding (proof-of-delivery uploads) outside the project scope and flagged it separately to keep the team focused.
- **Buy vs. build:** Used Vue Material as the foundation, then built custom components (drag-and-drop planning, live map) to hit the deadline.
- **Timeline as a tool:** Extended the status timeline to let users mark status, message, and receive alerts, closing the communication gap.

</div>


IDEATION
## Prioritizing features strategically


<figure>

![Swift ideation 2](../../assets/case-studies/swift/ideation/swift-ideation%202.jpg)

<figcaption>Drag and drop flow: what happens when a load is dropped on a driver who is already booked.</figcaption>

</figure>

<figure>

![Swift ideation 3](../../assets/case-studies/swift/ideation/swift-ideation%203.jpg)

<figcaption>Load list and driver list layouts, tested against driver availability windows.</figcaption>

</figure>



SOLUTION

## An experience that connects workflows

- **Consolidated order details dashboard**: order information, a live map, and an interactive timeline in one view

- **Planning dashboard**: designed the planning workflow end-to-end, including the drag-and-drop scheduling interaction



### Order Details Redesign

<figure>

<div class="compare">

![Legacy order screen](../../assets/case-studies/swift/before-after/Order%20Details-before.png)

![Modern order screen](../../assets/case-studies/swift/before-after/Order%20Details-after.jpg)

<input class="compare-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare the legacy terminal with the unified order view" />

</div>

<figcaption>Before and after: drag the handle to compare the legacy terminal with the unified order view.</figcaption>

</figure>

### Planning Redesign

<figure>

![Planning redesign screen 1](../../assets/case-studies/swift/the-solution/planning-1.png)<span class="marker m1">1</span><span class="marker m2">2</span>

<figcaption>
<ol class="callouts">
<li class="step-1"><span class="badge">1</span><span>Timeline shows load status at a glance</span></li>
<li class="step-2"><span class="badge">2</span><span>Live map shows facilities and drivers beside the schedule</span></li>
</ol>
</figcaption>

</figure>

<figure>

![Planning redesign screen 2](../../assets/case-studies/swift/the-solution/planning-3.png)

<figcaption>Edit plan: each stop with its ETA, and the driver's route on the map.</figcaption>

</figure>


<div class="outcome">

OUTCOME

## Pain points addressed, and what happened after

Our design addressed 80% of the identified pain points for customer service, 45% for planners, and 36% for driver managers, with reduced workflow complexity in order entry, plan assignment, search, and planning. The project was paused before launch due to company-wide cuts. In usability testing, users and the product owner responded positively to the timeline, alerts, and drag-and-drop planning, all seen as faster and clearer than the legacy workflow.

<div class="stats">

<div class="stat"><span class="stat-value">80%</span><span class="stat-label">Customer service pain points addressed</span></div>
<div class="stat"><span class="stat-value">45%</span><span class="stat-label">Planner pain points addressed</span></div>
<div class="stat"><span class="stat-value">36%</span><span class="stat-label">Driver manager pain points addressed</span></div>

</div>

</div>

REFLECTION

## What I'd scope differently

I'd scope this differently: focus early on the highest-revenue-risk problem instead of redesigning the full workflow at once. Doing everything in parallel created real overhead and, at times, overwhelmed the PO and stakeholders. A leaner, phased approach would have reduced that strain and gotten something in front of users sooner.
