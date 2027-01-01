# Object Study

A full-height image plate and deliberate detail crops tell a product story.

## Art direction

Show one object at a time. Let a full-height photograph carry the cover and use tighter crops on later slides to explain material or form with precise captions.

**Signature device.** A single embedded photograph changes scale from whole object to feature detail without changing the subject.

**Closest design in the live collection.** Soft Editorial. Soft Editorial layers type and pastel surfaces in editorial compositions. Object Study gives the product a full-height image plate and uses fixed crops with factual feature captions.

## Color and type

| Role | Color |
| --- | --- |
| Canvas | #F6F3EC |
| Main ink | #202B35 |
| Accent and labels | #375A73 |
| Supporting surface | #E1E7E9 |
| Secondary ink | #4A5A65 |
| Rules | #9EA9AD |
| Focused surface | #E1E7E9 |
| Ink on accent | #fff |

- Display — Source Serif 4, weight 620–710, 104–117 px on the cover and about 82 px on working slides. Fallback for serif titles is Georgia. Other titles fall back to Source Sans 3 and a system sans.
- Body — Source Sans 3, 39–47 px, 1.2–1.25 line height. Fallback is Segoe UI or a humanist sans. Source Sans 3 tabular figures or IBM Plex Mono support numerical labels. Mono falls back to Consolas.

## Grid and spacing

Use a fixed 1920 × 1080 stage with the complete Frontend Slides viewport CSS. Scale the whole surface uniformly. On the cover, use an 814 px text plate and a 1106 px image plate that touches the top, bottom, and right edges. At detail layouts, give the photograph about 58% of the inner width.

## Images and evidence

Use an owned or licensed image at a minimum of about 1200 px wide. Embed it as a local data URI, keep the whole subject visible on the cover, and assign each crop a specific feature and caption. State which dimensions or results are prototype values.

The embedded lamp photograph is an original generated asset for the fictional concept. Replace the --product-photo CSS value and the image labels when adapting the demo.

## Layouts

1. **Cover.** Set a short headline on the left. Show the complete object on the right with a factual caption.
2. **Section opener.** Define the constraint that shaped the object, using a small side note.
3. **Body.** Place one object detail beside the associated use and material choice.
4. **Comparison or evidence.** Present two variants with the same measures, units, and measurement status.
5. **Signature layout.** Crop close to one physical detail and connect it to a functional claim.
6. **Closing.** Close with the use case and one next review or testing step.

## Fit longer and denser content

**Longer title.** Use a title up to three short lines. Switch to the 77 px long-title variant inside the cover plate and move supporting details into the body if the title reaches three lines.

**Denser slide.** Use up to four material rows or technical facts on a full-width page. Give the photograph one short caption and use a separate slide for long specifications.

Break a crowded slide at a meaningful step in the argument. Keep a visible unit, caption, or criterion wherever the audience must interpret an exhibit. Set the example data and all figures to match the current project.

## Motion and edit points

An optional 220 ms opacity entrance applies to the active frame. In reduced-motion mode the frame appears immediately. Keep slide switching and the fixed-stage transform free of transitions. Use the presentation controls or arrows to move between slides.

Open [the editable HTML example](template.html) for the six-layout reference. Edit and Save HTML support direct text replacement. In source, the data-edit attributes identify sample content. Replace the headings, values, captions, and image labels with the current brief.

## Source notes

Original composition and demo content. The installed Frontend Slides viewport base is included under its MIT license. The Google Fonts and their notices are embedded in the example.

- [Poetry Foundation by Pentagram](https://www.pentagram.com/work/poetry-foundation) informed the general approach.
