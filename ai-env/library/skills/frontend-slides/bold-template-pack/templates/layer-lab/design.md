# Layer Lab

Staggered layers separate inputs, assumptions, and the result they support.

## Art direction

Use paper-green layer strips to reveal how one statement depends on the layer beneath it. Each layer steps right to show a change in reasoning, with the edge aligned on a fixed increment.

**Signature device.** Three stepped, full-width word layers distinguish observed inputs, assumptions, and output.

**Closest design in the live collection.** Whiteboard Steps. Whiteboard Steps transforms quantities across a common baseline. Layer Lab stacks kinds of reasoning and isolates the changed assumption so learners can see which conclusion updates.

## Color and type

| Role | Color |
| --- | --- |
| Canvas | #F4F5EA |
| Main ink | #20301D |
| Accent and labels | #475A31 |
| Supporting surface | #E8EBD8 |
| Secondary ink | #515B49 |
| Rules | #A1AD93 |
| Focused surface | #E8EBD8 |
| Ink on accent | #fff |

- Display — Source Sans 3, weight 620–710, 104–117 px on the cover and about 82 px on working slides. Fallback for serif titles is Georgia. Other titles fall back to Source Sans 3 and a system sans.
- Body — Source Sans 3, 39–47 px, 1.2–1.25 line height. Fallback is Segoe UI or a humanist sans. Source Sans 3 tabular figures or IBM Plex Mono support numerical labels. Mono falls back to Consolas.

## Grid and spacing

Use a fixed 1920 × 1080 stage with the complete Frontend Slides viewport CSS. Scale the whole surface uniformly. Keep the left cover column slightly narrower. Align up to three strata at offsets of 0, 51, and 102 px. Use 17 px vertical separation and a 5 px coloured edge.

## Images and evidence

Put the real measured input at the top and a compact assumption below it. Use a table only for like-for-like values. Diagram labels should describe the role of each layer as well as its content.

The geometry and illustrative data were authored for this demo. Use the user's measurements and editorial assets in a fresh deck.

## Layouts

1. **Cover.** Use a title beside the three layer labels and a short phrase for each.
2. **Section opener.** Introduce the dependency with one rule and one guiding question.
3. **Body.** Fill the three layers with one worked input, assumption, and output.
4. **Comparison or evidence.** Compare two assumptions using identical input and units.
5. **Signature layout.** Show which exact layer changes and what the new estimate becomes.
6. **Closing.** Ask the learner to state the assumption beside the estimate.

## Fit longer and denser content

**Longer title.** Allow a two- to three-line cover title at 94–117 px and preserve the 76 px gutter. Shorten layer captions to one or two lines on the cover.

**Denser slide.** Use a full-width layer stack for two lines per strip or a four-row sensitivity table. Add a separate slide if the layers need multiple alternative assumptions.

Break a crowded slide at a meaningful step in the argument. Keep a visible unit, caption, or criterion wherever the audience must interpret an exhibit. Set the example data and all figures to match the current project.

## Motion and edit points

An optional 220 ms opacity entrance applies to the active frame. In reduced-motion mode the frame appears immediately. Keep slide switching and the fixed-stage transform free of transitions. Use the presentation controls or arrows to move between slides.

Open [the editable HTML example](template.html) for the six-layout reference. Edit and Save HTML support direct text replacement. In source, the data-edit attributes identify sample content. Replace the headings, values, captions, and image labels with the current brief.

## Source notes

Original composition and demo content. The installed Frontend Slides viewport base is included under its MIT license. The Google Fonts and their notices are embedded in the example.

- [Marp Core themes](https://github.com/marp-team/marp-core/blob/main/themes/README.md) informed the general approach.
- [Shower HTML presentation templates](https://github.com/shower/shower) informed the general approach.
