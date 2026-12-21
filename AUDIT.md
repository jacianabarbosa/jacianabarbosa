# Profile refinement review

## Findings and decisions

The starting revision was c66f2c3, with a clean working tree. The repository is
jacianabarbosa/jacianabarbosa. No other repository was modified.

| Finding | Refinement |
| --- | --- |
| Astronomy dominated the opening message | Software development and UX now lead; React and TypeScript appear in the animated introduction |
| Experience was understated | The introduction uses the owner-confirmed experience and IFCE degree without seniority labels |
| Repeated animated separators and simultaneous effects competed | Kept one separator; removed shooting stars and moving waves; reduced stars from 75 to 28 |
| Spacecraft always crossed in front of the planet | Separate clipped front/back layers share a 24-second trajectory |
| Mobile banner occupied too much vertical space | Reduced its viewBox height from 580 to 490 while retaining readable text |
| Technology badges lacked context | Replaced the logo row with three concise categories describing actual practice |
| Photo attribution was hidden | Added a visible source credit |
| Validation was only local | Added a read-only validation workflow; contribution refresh validates before committing |

## Editorial scope

The profile remains in English. The introduction connects interface development,
requirements and UX, then separates citizen science from professional work.
The only featured project remains Lia. Its public README was checked; no web
interface, scientific accuracy or successful discoveries are claimed. The
illustration is explicitly conceptual. Corporate project details and future
portfolio plans are not published. Social links and the exact italic footer
are preserved.

## Technical scope and verification

- No new runtime dependencies or remote image services.
- Desktop and mobile banners are approximately 51.6 KiB each, down from 61.3.
- Typing assets are approximately 50.3 KiB each, down from 57.2.
- The existing contribution data and generation algorithm are unchanged.
- The two available contribution workflow runs completed successfully before
  this refinement. The revised workflow has not run remotely yet.
- Contribution write permission is scoped to the publishing job, with a
  five-minute timeout; the separate validation workflow has read-only access
  and does not persist checkout credentials.
- Python validation and whitespace checks pass.
- Chromium checks covered 1100 px desktop, 1366 px notebook, 390 px dark mobile
  and 375 px light mobile. No broken images, missing internal destinations or
  horizontal overflow were detected in the checked layouts.
- Theme switching, mobile picture selection and replay were exercised.
- Reduced-motion visibility was checked for both banners, both typing variants,
  both project illustrations and the divider.
- Orbital snapshots at 6 and 18 seconds show the probe behind and in front of
  the planet respectively.

## Changed files

- README.md: positioning, technology categories, section names, visible credit.
- ASSETS.md: current animation behavior and photo reuse documentation.
- scripts/build_banner.py and assets/banner{,-mobile}.svg: refined composition.
- scripts/build_typing.py and assets/typing{,-light}.svg: professional phrases
  with a longer reading interval.
- scripts/validate.py: checks both project illustration variants and avoids
  presenting a local asset budget as a proxy guarantee.
- preview/index.html: regenerated from README.md.
- .github/workflows/contributions.yml: job-scoped permissions, timeout,
  validation before the existing automated commit.
- .github/workflows/validate.yml: new read-only checks on pushes and PRs.
- AUDIT.md: this review. No files were removed.

## Sources

- [Lia public documentation](https://github.com/jacianabarbosa/lia-astrometry)
- [Existing successful contribution run](https://github.com/jacianabarbosa/jacianabarbosa/actions/runs/50607385855)
- [Original photograph](https://esahubble.org/images/heic1520a/)
- [ESA/Hubble reuse terms](https://esahubble.org/copyright/)

## Remaining limits and publication checks

The local preview approximates GitHub; it does not reproduce GitHub's HTML
sanitizer, image proxy, caching or every browser. Check actual GitHub light,
dark and mobile rendering after publication, especially picture selection and
SVG animation. The preview intentionally implements only the Markdown subset
used in this README. Social links were preserved, not authenticated against
LinkedIn or Instagram. Its calendar labels are small on narrow screens.
Third-party workflow actions remain on existing major-version tags rather than
immutable commit pins. No credentials were added or exposed. No commit, push,
history rewrite or global Git configuration change was performed.

Open preview/index.html for the functional preview. Before/after screenshots
and the comparison page are review artifacts outside the repository, avoiding
large review-only images in the published portfolio.


## Follow-up round

Four further findings, each verified in Chromium before and after the change.

| Finding | Correction |
| --- | --- |
| The photograph was documented as CC BY 4.0 | It is public domain. Wikimedia records the file as `Copyrighted: False` and `AttributionRequired: false`: it was made for NASA by STScI, and the CC BY 4.0 terms on esahubble.org cover ESA/Hubble material from 2009 onwards, which this 2010-released STScI image is not. The credit stays as good practice |
| The credit ran to two wrapped lines of link text under the banner, louder than the headline below it | Shortened to one quiet line; the full record stays in ASSETS.md |
| The illustration caption sat flush against the paragraph after it | Wrapped in `<p>`, which GitHub renders as its own block |
| Reduced-motion alternatives never took effect | See below |

### Reduced motion did not work

The inline `@media (prefers-reduced-motion: reduce)` rules were never applied.
Chromium does not pass that preference into an SVG rendered as an `<img>`,
which is the only way GitHub serves these assets. Measured by emulating the
preference and diffing frames: the banner changed 2087 pixels with the
preference set versus 2095 without it, and typing 602 versus 538 — unchanged
within noise. The page's own `matchMedia` did flip to true, so the emulation
was reaching the browser; the preference simply stops at the image boundary.
The same rule does work when the SVG is opened as a document, which is the
likely reason it appeared verified.

The page has to make the choice, so each animation is now wrapped in a
`<picture>` whose first sources carry `media="(prefers-reduced-motion: reduce)"`.
GitHub keeps `media` on `<source>` — confirmed against the live profile, where
the existing dark/light sources survive verbatim.
`scripts/build_static_variants.py` derives the static files from the animated
ones, so they cannot drift.

Result across the whole page at 1000 px, dark: 1706 pixels in motion normally,
0 with the preference set. All eight combinations of motion, theme and width
select the right file, with no horizontal overflow.

### Added checks

`scripts/validate.py` now fails if a static variant animates, or if an animated
asset is served without a reduced-motion `<source>`. The second check
immediately found the divider, which had been missed.

### Third round

| Finding | Correction |
| --- | --- |
| The credit wrapped to two lines on mobile, orphaning "domain, recoloured)" | Reordered to one line that holds at 375 px |
| "Dec" and "Jan" overlapped above the contribution grid | Month labels now require a 24 px gap; the 53-week window opens mid-month, so the stub collided with the next label. All 13 months are still shown |

Checked at 1280, 1366, 390 and 375 px in both themes: no horizontal overflow
in any of them. Every asset regenerates byte-identically from its script, so
nothing on disk has drifted from its generator. External links resolve;
esahubble.org and LinkedIn reject a default curl agent but answer 200 and 999
respectively to a browser one, which is bot filtering rather than a dead link.
Both workflows declare read-only permissions at the top level. No credentials
anywhere in the tree.

### Changed in this round

- README.md: shortened credit, `<p>`-wrapped caption, reduced-motion sources.
- ASSETS.md: corrected licence; documented why the inline query fails.
- scripts/build_static_variants.py: new, derives the seven static variants.
- scripts/build_typing.py: also writes the two static typing files.
- scripts/build_contributions.py: cell flare moved to an overlay so the data
  cell stays readable when the flare is removed.
- scripts/validate.py: the two checks above.
- preview/template.html: resolves compound media queries, so the preview
  agrees with the browser instead of forcing `all`.
- assets/: eight new `*-static*.svg` files.

## Contribution section removed

GitHub renders its own contribution calendar on the profile page, directly
below the README, so the illustrated one restated it a few hundred pixels
higher. Two graphs of the same data invite comparison and find none worth
making, and the duplication read as padding rather than craft.

Removing the section also retires what fed it: the daily workflow, the
generator, and the four SVGs. Left in place, the workflow would have kept
committing an asset nothing displayed, and those bot commits are what put
`github-actions[bot]` in the contributors sidebar.

What was removed:

- README.md: the `## Contributions` section.
- .github/workflows/contributions.yml: the daily refresh.
- scripts/build_contributions.py: the generator.
- assets/contributions{,-light,-static,-light-static}.svg.

Also updated: `scripts/build_static_variants.py` and `scripts/validate.py` no
longer name those files; `ASSETS.md` drops the table row, the rebuild command
and the removal guide this round carried out; `preview/template.html` drops the
note about generated data. The remaining generators need no network access or
token, so a full rebuild is now offline. Validation passes with no warnings and
every asset still regenerates byte-identically.

The nav links never pointed at the section, so no anchor broke.

## Restructured into sections by area

The README carried one `## Featured project`, and that project was Lia:
Python, astrometry, Gaia DR3. Read end to end by someone hiring for front-end
work, the portfolio argued for a scientific programmer. The front-end claim
lived only in prose.

Projects are now grouped by area. `## Front-end` comes first and `## Scientific
computing` holds Lia, so the two read as parallel bodies of work rather than
one discipline with the other mentioned in passing. New projects drop into
whichever section they belong to; the shape to copy is kept as an HTML comment
inside the front-end section.

The front-end section describes the work rather than announcing that projects
are coming. A heading with a placeholder under it draws the eye to the absence;
a heading with substance under it does not, and the text stays true once
projects sit beneath it.

### Opening

The banner reads "Computer Scientist · Software Developer · Citizen Astronomer"
and the line directly under it read "Software development · Front-end
engineering · UX" — two stacks of roles saying nearly the same thing, with
"front-end" appearing only in the quieter of the two. The line is gone. The
banner is unchanged, so the first paragraph of About me now opens on "React and
TypeScript interfaces" to carry that weight.

### Lia

The three bold labels (Implementation, Scope, Built with) read as a datasheet.
The first two are now prose that says what the pipeline does and why the tests
matter on a ranking problem. "Built with" stays a label, which is what it is.

### Checks

`#featured-project` no longer existed once the heading changed, so the
navigation's Projects button pointed nowhere; it now points at `#front-end`.
All four anchors resolve against the headings. No horizontal overflow at 1000
or 375 px, in either theme. Motion measured across a full cycle with irregular
sampling: the banner moves, the Lia illustration moves across 694 px, and with
`prefers-reduced-motion: reduce` every animated image swaps to its static
variant and nothing moves at all.
