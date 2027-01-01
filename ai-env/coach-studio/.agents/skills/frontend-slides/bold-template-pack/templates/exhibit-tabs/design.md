# Exhibit Tabs

A dark exhibit surface lets the presenter read each source in the same frame.

## Art direction

Use dark slate as the room around one illuminated exhibit. Large serif quotation text and a mint active rule keep attention on the evidence being discussed.

**Signature device.** A shared exhibit frame switched by three keyboard-accessible source tabs.

**Closest design in the live collection.** Notebook Tabs. Notebook Tabs uses coloured tabs at the edge of a static page. Exhibit Tabs switches evidence sources inside a shared reading frame and pairs context with each reading.

## Color and type

| Role | Color |
| --- | --- |
| Canvas | #172028 |
| Main ink | #F2F4EB |
| Accent and labels | #A0D4C3 |
| Supporting surface | #22313C |
| Secondary ink | #C2D1D3 |
| Rules | #5A737C |
| Focused surface | #2A4250 |
| Ink on accent | #172028 |

- Display — Source Serif 4, weight 620–710, 104–117 px on the cover and about 82 px on working slides. Fallback for serif titles is Georgia. Other titles fall back to Source Sans 3 and a system sans.
- Body — Source Sans 3, 39–47 px, 1.2–1.25 line height. Fallback is Segoe UI or a humanist sans. Source Sans 3 tabular figures or IBM Plex Mono support numerical labels. Mono falls back to Consolas.

## Grid and spacing

Use a fixed 1920 × 1080 stage with the complete Frontend Slides viewport CSS. Scale the whole surface uniformly. Use a cover split near 1:1 with a 100 px gutter. Move into one full-width exhibit at the evidence slide. The three tabs sit on a ruled row and preserve the same body inset.

## Images and evidence

Use one original excerpt or photo crop at a time and a one-line source caption. Provide context in the active exhibit, and include a short text summary when the source is visual.

The geometry and illustrative data were authored for this demo. Use the user's measurements and editorial assets in a fresh deck.

## Layouts

1. **Cover.** Place the question at left and the first exhibit at right.
2. **Section opener.** Name the interpretive step and outline what qualifies as evidence.
3. **Body.** Explain how to link a quote or observation to a cautious finding.
4. **Comparison or evidence.** Show one source full width with the exact context and implication.
5. **Signature layout.** Switch between source panels with matching tabs. Use arrow keys, Home, and End when tabs are focused.
6. **Closing.** Name the hypothesis and one next observation.

## Fit longer and denser content

**Longer title.** Wrap a longer title to no more than three lines at 94 px. Keep the quote under about 100 characters on that cover. Move a long exhibit to the full-width evidence layout.

**Denser slide.** Use up to three exhibits, each with a heading, one excerpt or figure, and up to two brief context lines. Expand to another slide for more evidence.

Break a crowded slide at a meaningful step in the argument. Keep a visible unit, caption, or criterion wherever the audience must interpret an exhibit. Set the example data and all figures to match the current project.

## Motion and edit points

An optional 220 ms opacity entrance applies to the active frame. In reduced-motion mode the frame appears immediately. Keep slide switching and the fixed-stage transform free of transitions. Use the presentation controls or arrows to move between slides.

Open [the editable HTML example](template.html) for the six-layout reference. Edit and Save HTML support direct text replacement. In source, the data-edit attributes identify sample content. Replace the headings, values, captions, and image labels with the current brief.

## Source notes

Original composition and demo content. The installed Frontend Slides viewport base is included under its MIT license. The Google Fonts and their notices are embedded in the example.

- [Marp Core themes](https://github.com/marp-team/marp-core/blob/main/themes/README.md) informed the general approach.
- [Shower HTML presentation templates](https://github.com/shower/shower) informed the general approach.
- [Capacity by Pentagram](https://www.pentagram.com/work/capacity) informed the general approach.
