## Development

When starting the dev server, use background mode:

```
astro dev --background
```

Manage the background server with `astro dev stop`, `astro dev status`, and `astro dev logs`.

## Documentation

Full documentation: https://docs.astro.build

Consult these guides before working on related tasks:

- [Adding pages, dynamic routes, or middleware](https://docs.astro.build/en/guides/routing/)
- [Working with Astro components](https://docs.astro.build/en/basics/astro-components/)
- [Using React, Vue, Svelte, or other framework components](https://docs.astro.build/en/guides/framework-components/)
- [Adding or managing content](https://docs.astro.build/en/guides/content-collections/)
- [Adding styles or using Tailwind](https://docs.astro.build/en/guides/styling/)
- [Supporting multiple languages](https://docs.astro.build/en/guides/internationalization/)

## Case study layout and design system

Editorial case study layouts follow [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md). Read it before changing any case study layout, and comply with it whenever you modify portfolio layouts.

- Put all editorial layout rules in `src/styles/case-study.css`, in the LAYOUT SYSTEM section. Do not add editorial CSS to the template's `<style>` blocks or to components.
- Reuse the existing patterns (A to E), figure and detail components, and tokens. Do not create new layout patterns or section-specific offsets, negative margins, transforms, or absolute positioning (the decorative enlargement icon is the only exception).
- Images are triggers for the enlarged view (`div.figure-media[data-enlarge]`); do not add "View larger" buttons.
- After any layout change, run `python3 tests/layout/layout-check.py` against the running dev server and fix failures before reporting the change. Inspect the captures from `python3 tests/layout/qa-screenshots.py` with the grid guide on.
- Component rules (DESIGN_SYSTEM.md, section 13) apply inside components: hero sequence, metadata, role grid, subsections, and the logistics journey. Do not add new spacing to a component without checking those rules.
- Do not commit, push, or deploy layout changes without the user's approval.
