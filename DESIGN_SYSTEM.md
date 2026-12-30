# Design system: case study layout

These rules govern every editorial case study (`layout: editorial` in the content frontmatter). They exist so that alignment, spacing, and composition do not drift again when a section is revised. Read this file before changing a case study layout, and follow it rather than adding one-off CSS.

Source of truth:
- Tokens, container, grid, patterns, figures, and components: `src/styles/case-study.css` (the **LAYOUT SYSTEM** section at the end of the file wins over earlier rules).
- Template and enlargement behavior: `src/pages/work/[slug].astro`.
- Content and markup: `src/content/case-studies/*.md`.
- Regression checks: `tests/layout/layout-check.py`. Visual captions: `tests/layout/qa-screenshots.py`.

## 1. Outer container and grid

- Container: 1200px maximum, centred (`.case-editorial .content`). Gutters are `clamp(24px, 4vw, 64px)` on both sides, so the content width is the same for the header, hero, chapters, visuals, and footer.
- Grid: 12 columns with a 24px column gap. The prose is the grid (`.case-editorial .prose`). Every block starts on column 1 unless a pattern places it.
- The header and footer use the same 1200px container and gutters on every page. The shared tokens are `--page-max` and `--page-inline` in `src/styles/global.css`, so the header name sits at the same position on the homepage, About, and case studies.
- Do not add a new container, reading-width wrapper, or padded box inside a chapter.

## 2. Approved layout patterns

Use only these. Do not create another pattern without a functional reason.

| Pattern | Use | Columns |
| --- | --- | --- |
| A. Standard narrative | Headings and paragraphs | Headings span 12. Paragraphs span 8, capped at 760px. Both start on column 1. Never centre a paragraph block. |
| B. Full-width showcase | The original product screenshot | Image spans 12. Lede paragraph spans 8. Caption aligns to the image. No padding around the image. |
| C. Equal comparison | Two alternatives | Two items of 6 columns each. Labels, titles, visuals, and text start on the same line. Visuals have equal widths and heights. |
| D. Image and supporting text | Interaction details | Image spans 7 (columns 1 to 7). Text spans 5 (columns 8 to 12). Both top-aligned. Image left, text right, on every desktop row. |
| E. Multi-column information | Stats, categories, findings | Three items of 4 columns each, or two items of 6 columns each. Same heading, gap, and type inside each item. |

Under 1024px every pattern stacks in reading order. The image comes first, then its text, and comparisons stack with equal widths.

## 3. Figures and captions

- One figure component: `figure.figure` > `div.figure-media` (the image) > `figcaption`.
- `figure` has no margin. The caption sits 8px below the image, inside the image column, and never affects the text column beside it.
- Image proportions are never changed. No stretching to match another image. Crops may have different aspect ratios.
- Overview screenshot: `figure.figure.figure-overview`. It has a 1px hairline so the white interface reads against the white page. No other decoration.
- Captions use 14px, muted colour, line-height 1.5. They do not look like body paragraphs.

## 4. Image enlargement

- The image itself is the trigger: `div.figure-media[role="button"][tabindex="0"][data-enlarge="<dialog-id>"]` with an `aria-label` that names the image.
- A small magnifier icon sits at the end of the caption line. It is decorative (`aria-hidden`). Do not use separate "View larger" buttons.
- Each trigger opens a native `<dialog class="enlarged" id="<dialog-id>">`. Enter and Space open it. Escape closes it. Focus returns to the trigger when it closes (native dialog behavior). Hover is never the only way to open it.
- The dialog has a visible Close button (`button.enlarged-close[data-close]`) and a title (`p.enlarged-title`).

## 5. Interaction detail component

Markup: `div.detail` > `figure.figure` (Pattern D image) + `div.detail-text` containing, in order:
1. `p.detail-marker`: for example `01 / Interaction detail`. 12px, uppercase, accent colour.
2. `h3`: the interaction heading, 24px.
3. One concise explanation (`p`).

Rules: the text is top-aligned with the image, never vertically centred. All details use the same image-left, text-right layout on desktop. Do not stretch images to equal heights to fill space.

## 6. Equal comparison component

Markup: `div.compare-pair` > two `div.compare-item` (add `is-selected` to the preferred one). Each item contains `p.compare-label`, `h4.compare-title`, `div.compare-visual` (role `img` with a description), and `p.compare-text`.

The visual is a vertical stack of `div.stage-node` items, with `div.stage-group` for a grouping level. Both visuals have the same height. Mark illustrative diagrams as illustrative in a `p.flow-note` directly below the comparison. Put the design conclusion directly after that note.

## 7. Typography tokens

Font: Inter only. Colours: the existing palette (`--fg`, `--body`, `--muted`, `--accent`, `--border`, `--tint`). Do not add fonts or colours.

| Token | Desktop (≥1280px) | 1024–1279px | 600–1023px | Under 600px |
| --- | --- | --- | --- | --- |
| Hero title `--fs-hero` | 72px / 1.08, 600 | 64px | 56px | 40px |
| Chapter heading `--fs-chapter` | 40px / 1.2, 600 | 40px | 34px | 30px |
| Decision heading `--fs-decision` | 28px / 1.3, 600 | 28px | 28px | 24px |
| Interaction heading | 24px / 1.3, 600 | 24px | 24px | 24px |
| Small heading `--fs-small` | 18px / 1.4, 600 | 18px | 18px | 18px |
| Body `--fs-body` | 17px / 1.6, 400 | 17px | 17px | 17px |
| Caption `--fs-caption` | 14px / 1.5 | 14px | 14px | 14px |
| Marker `--fs-marker` | 12px, 500, uppercase, 0.08em tracking | same | same | same |

Markers (chapter and interaction) are visually subordinate to headings. Keep text contrast at WCAG AA or better.

## 8. Spacing tokens (8px base)

| Relationship | Value |
| --- | --- |
| Marker to heading | 8px |
| Heading to paragraph | 16px |
| Paragraph to paragraph | 16px |
| Text to associated visual | 24px |
| Image to caption | 8px |
| Related content groups | 32px |
| Interaction detail sections | 48px |
| Design decisions (decision heading after text) | 64px |
| Major chapters (chapter marker after text) | 96px |
| Reflection items | 24px |

Rules: one gap is set by one margin, the top margin of the following block. Prose children have no bottom margin, because grid items do not collapse margins. Larger spacing signals a change of topic. Under 600px the chapter gap is 96px and the decision gap is 64px, unchanged.

## 9. Responsive breakpoints

- 1280px: hero steps down to 64px below this width.
- 1024px: the interaction detail is 7/5 at and above this width. The rail comparison is side by side at and above this width.
- 1119px and below: the logistics journey runs top to bottom.
- 1023px and below: detail and comparison stack. Chapter heading 34px.
- 599px and below: single column, hero 40px, chapter 30px, decision 24px, chapter gap 96px.
- Other breakpoints in the shared stylesheet belong to other case study layouts; do not add new ones to the editorial layout without updating this file.

## 10. Alignment requirements

- Header name, hero title, metadata, chapter markers, headings, paragraphs, visuals, captions, reflection items, and footer all start on the content's left edge.
- Outer margins are equal on both sides at every width.
- Headings and standard paragraphs share one left boundary. A reading-width paragraph is never centred.
- Comparison columns are equal width and start on the same line.
- Interaction images and text blocks share a top edge.
- Captions align with their image's left edge.

## 11. Prohibited layout techniques

- Negative margins, `calc()` breakouts, and viewport-width (`100vw`) offsets to escape the container.
- Absolute positioning or transforms to place content. The only exception is the decorative enlargement icon.
- Section-specific offsets, `!important`, and inline `style` values for spacing or width.
- Independently centred reading-width containers. Paragraphs start on the grid.
- Default figure margins and padding around images.
- Stretching or cropping a product screenshot to fit a fixed frame.
- Duplicate definitions of a rule in several places. Add it once, in the layout system section.
- Decorative cards, shadows around content, gradients, and extra conceptual diagrams.

## 12. Verifying a change

Run the layout checks against a running dev server (`astro dev --background`, or the `portfolio-dev` launch configuration):

```bash
python3 tests/layout/layout-check.py --report /tmp/layout-report.json
python3 tests/layout/qa-screenshots.py --out ~/Desktop/swift-layout-qa
```

The checks cover: no horizontal overflow; balanced outer margins; the 1200px cap; shared left edges for the header, hero, headings, paragraphs, figures, and footer; the reading width; the 7/5 detail split; top alignment; caption alignment; intrinsic image proportions; comparison widths and heights; and the approved spacing and type values at 1920, 1440, 1280, 1024, 768, and 390px. A build passing is not sufficient evidence: look at the captures with the grid guide on.

## 13. Component-level rules

These rules apply inside components: hero, metadata, role, subsections, and diagrams. They sit on top of the page-level tokens in sections 1 to 12.

### Hierarchy
- Labels and markers are subordinate to headings. Their size is 12px uppercase, and they never compete with a heading.
- Subsection headings are subordinate to chapter headings. Chapter 40px, subsection 24px, small content heading 20px.
- A heading and its description are one group: 8px for a marker to its heading, 16px from a heading to its description.
- Related elements sit closer together than unrelated ones. Larger gaps mark a change of topic.

### Hero sequence
One clear sequence, with the navigation separated from the project information:
- Navigation to back link: 56px (the approved 48 to 64px range).
- Back link to project label: 32px.
- Project label to title: 16px.
- Title to description: 24px.
- Description to hero image: 32px.

The back link reads "All projects" with a leading arrow, in muted supporting-text size. There is no standalone logo or extra badge on editorial case studies.

### Project metadata
- Three columns and two rows on desktop and tablet, two columns on phones. Six fields only.
- Label to value: 8px. Rows: 24px apart. Values use 15px body text; labels use 12px uppercase.
- The confidentiality statement is one sentence in caption typography, 24px below the metadata. The first chapter follows it after 32px, because that statement is an introduction, not a chapter.

### Role grid and subsections
- Contributions use a shared heading row and a shared description row, through CSS subgrid. Headings start on one line, and descriptions start on one line, whatever the heading length.
- Spacing after the role grid is measured from its tallest column: 56px before the next subsection heading.
- Subsection headings are 24px, with 16px to their paragraph.
- On phones each contribution is its own group, with 32px between groups and no shared rows.

### Logistics journey
The journey is one reusable component: `section.journey` with a title, an optional note, and an ordered track of stops and connectors.
- A stop is a fixed-width cell (84px). The icon (40px, one size for every icon) sits centred above its primary label.
- A connector is a real element that fills the space between two stops. Its line runs at the icon centre, and it stops at least 8px short of each icon. Lines never cross an icon.
- Labels occupy their own cells and wrap naturally. Adjacent labels never touch.
- Both journeys share the same stop width, so origin and destination centres match in both scenarios.
- Both journeys sit in one panel with a 32px internal padding (16px on phones) and a hairline divider between them. Stop-level secondary labels are removed unless they add context that the primary label does not.
- Below 1120px the journey runs top to bottom, with the same icon size and connector clearance. It never shrinks the desktop diagram.

### Visual overlap and spacing
- Icons, connectors, and text each occupy distinct layout space. Nothing overlaps unintentionally.
- Spacing after a multi-column component is measured from its tallest item.
- Repeated components use identical spacing logic. Do not apply one margin to every element to get consistency.
- Avoid redundant labels, repeated descriptions, and decorative components.

### Verification
`tests/layout/layout-check.py` checks the rules in this section at six widths: hero gaps, metadata grid and gaps, the role heading and description rows, subsection gap and size, and the journey's icon sizes, endpoint centres, connector clearance, and label separation. Visual hierarchy still needs a screenshot review. Capture the sections with `tests/layout/component-captures.py` and compare before and after.

## 14. Homepage

The homepage uses the same header, footer, container, gutters, and typography as the rest of the portfolio. Its own rules:

### Header
- Name on the left, Work, About, and Résumé on the right. No tagline, on any page. The same container and gutters on every page.
- The name is not a heading. The page's own `h1` carries the page's main message, so each page has exactly one `h1`.

### Hero
- Headline: `h1`, "I make complicated things feel obvious.", taking at least 55% of the content width (seven of twelve columns).
- Supporting description: a single paragraph in the right-hand columns (nine to twelve), top-aligned with the headline. On tablet and phones it stacks under the headline.
- Location: small, uppercase, muted, and smaller than the description. It is subordinate, not a second headline.
- No badges, decorative illustrations, or animation in the hero.

### Selected work
- Order: Swift as the full-width flagship, then Mastercard and EuroCTP as one pair, then ChargePoint and Beni as one pair.
- Every card is a five-row subgrid: image, company line, title, description, and call to action. Cards in the same row share each row line, so descriptions and titles start on one line whatever their length.
- Paired cards are separated by 32px, and rows by 64px.
- Spacing inside a card: image to company line 24px; company line to title 16px (the title's own margin); title to description 8px.
- Non-featured covers use a 16:10 frame. The Swift cover keeps its own proportions and is never cropped.
- Descriptions add context. They do not repeat the card title.
- On phones every card takes the full width, in order, with no column gap (twelve columns and eleven gaps would otherwise overflow a 342px column).
- Header on phones: the name is 20px and stays on one line beside the navigation.

### Verification
`tests/layout/homepage-check.py` checks the header and footer edges, the single `h1`, the hero proportions, the featured width, paired-card alignment, card spacing, image proportions, and the 64px row gap at six widths.
