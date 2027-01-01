# Evidence Ledger

A ruled ledger with one prominent result and visibly aligned units.

## Art direction

Put one result at reading distance. Make the supporting table open and quiet, with tabular numerals and one visible unit so that the audience can check the comparison.

An open table with no box grid and a green 5 px rule over the large result.

**Best fit** — Evidence reviews, KPI teaching, measurement, and compact data comparison.

A design reference for this template is Monochrome and Blue Professional. The teaching layouts, spacing, palette, and sample content here are original to this collection.

## Design tokens

| Role | Value |
| --- | --- |
| Slide background | `#F8F8F2` |
| Main text | `#222825` |
| Accent | `#326148` |
| Supporting surface | `#E9F0E8` |
| Secondary text | `#4C5B50` |
| Guides and rules | `#B9C4B9` |
| Text on the dark strip, where used | `#fff` |

- Display type — Source Sans 3, normal, weight about 620–720. Use 110–129 px for the cover and about 83 px for standard slide titles. Use the reference line height and stay clear of text collisions.
- Body type — Source Sans 3, 39–48 px, line-height about 1.25. Use semantic table headers and tabular numerals for comparable values. Source Sans 3 and Source Serif 4 are available on Google Fonts. Embed the character coverage needed by the lesson.
- Stage — fixed 1920 × 1080. Standard content inset is 94 px vertically and 112 px horizontally. Scale the whole stage in the browser. The reference HTML implements the layout and navigation with inline CSS and JavaScript.

## Layout recipes

1. **Title slide.** Set a heading beside one labeled metric. Reserve the strong color for the metric.
2. **Teach.** Explain the measurement rules with a ruled table. Make unit and sample scope explicit.
3. **Worked example.** Left-align the row labels and right-align numeric values. Put one result in the 418 px metric column.
4. **Practice.** Ask what extra evidence would justify a broader claim. Include the measurement scope in the question.
5. **Recap.** Use the teaching layout to put the takeaway first. Keep one response prompt or next action visible.

## Adapting to a new lesson

Start from the learning objective and replace the example content with the user's material. A speaking slide carries one reasoning step or question. A reading-first variant can add one brief explanation or evidence line beside the example. Split the lesson into additional slides when the type or line lengths would exceed the reference layout.

Use the accent for the same semantic job throughout the lesson. Keep measured values paired with a unit. Give practice prompts a concrete task and place model answers behind a reveal when the instructor wants learners to try first.

In a generated presentation, copy the complete Frontend Slides viewport CSS. Use an optional 240 ms opacity entrance and respect reduced motion. Inspect rendered slides at desktop and phone sizes, including any expanded answers.

The [HTML reference](template.html) demonstrates four English slides and opens offline. It includes keyboard navigation, optional text editing, and download of the edited copy. Select the approach in this file and adapt it to the user's content.
