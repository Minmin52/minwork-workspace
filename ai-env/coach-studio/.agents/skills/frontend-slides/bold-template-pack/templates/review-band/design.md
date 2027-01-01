# Review Band

A consistent score band leads into measured gaps and the next operating action.

## Art direction

Hold the first readout to a three-part score band. Carry the same order into each evidence slide, where zero-based bars show the gap and a single annotation names the action.

**Signature device.** A ruled score band with tabular figures and a thin shared target line on the evidence bars.

**Closest design in the live collection.** Evidence Ledger. Evidence Ledger pairs one result with a ruled table. Review Band repeats a triad of operational outcomes across a cover, trend view, and action strip. Each chart has a shared target reference.

## Color and type

| Role | Color |
| --- | --- |
| Canvas | #F7F9FA |
| Main ink | #17262E |
| Accent and labels | #215665 |
| Supporting surface | #E3EBEE |
| Secondary ink | #435866 |
| Rules | #9DADB5 |
| Focused surface | #E3EBEE |
| Ink on accent | #fff |

- Display — Source Sans 3, weight 620–710, 104–117 px on the cover and about 82 px on working slides. Fallback for serif titles is Georgia. Other titles fall back to Source Sans 3 and a system sans.
- Body — Source Sans 3, 39–47 px, 1.2–1.25 line height. Fallback is Segoe UI or a humanist sans. Source Sans 3 tabular figures or IBM Plex Mono support numerical labels. Mono falls back to Consolas.

## Grid and spacing

Use a fixed 1920 × 1080 stage with the complete Frontend Slides viewport CSS. Scale the whole surface uniformly. Use the 1696 px usable width for a three-cell band with shared 2 px horizontal rules. Put 33 px between the interior rules and subsequent cells. Reserve 210 px for bar labels and 137 px for values.

## Images and evidence

Start all comparative bars at zero. Use a single explicit scale, units, period, and target. Keep the action text outside the plot. Photos belong only on a case-detail slide where they serve as evidence.

The geometry and illustrative data were authored for this demo. Use the user's measurements and editorial assets in a fresh deck.

## Layouts

1. **Cover.** Put the reporting period and the main finding above the three measures.
2. **Section opener.** Use a three-part band to state what met, nearly met, or missed the expectations.
3. **Body.** Explain one metric definition and one plausible cause in adjacent columns.
4. **Comparison or evidence.** Draw a zero-based sequence with an explicit target marker and written values.
5. **Signature layout.** Connect a numeric gap to the owner and the next checkpoint.
6. **Closing.** Ask for one operational change and state the revisit point.

## Fit longer and denser content

**Longer title.** At 94 px the cover title may take two lines while the bound score band remains below. Shorten the introductory line if the title reaches a third line.

**Denser slide.** The default evidence slide supports four data rows. Add a fifth only if the labels remain one line and the target explanation stays visible.

Break a crowded slide at a meaningful step in the argument. Keep a visible unit, caption, or criterion wherever the audience must interpret an exhibit. Set the example data and all figures to match the current project.

## Motion and edit points

An optional 220 ms opacity entrance applies to the active frame. In reduced-motion mode the frame appears immediately. Keep slide switching and the fixed-stage transform free of transitions. Use the presentation controls or arrows to move between slides.

Open [the editable HTML example](template.html) for the six-layout reference. Edit and Save HTML support direct text replacement. In source, the data-edit attributes identify sample content. Replace the headings, values, captions, and image labels with the current brief.

## Source notes

Original composition and demo content. The installed Frontend Slides viewport base is included under its MIT license. The Google Fonts and their notices are embedded in the example.

- [Spotify Q3 2026 shareholder deck](https://s29.q4cdn.com/175625835/files/content_files/Q3-2026-Shareholder-Deck-FINAL.pdf) informed the general approach.
- [Alphabet Q2 2025 earnings slides](https://abc.xyz/assets/50/8b/e885573745098d3008a6fd9be34f/2025q2-alphabet-earnings-slides.pdf) informed the general approach.
- [Capacity by Pentagram](https://www.pentagram.com/work/capacity) informed the general approach.
