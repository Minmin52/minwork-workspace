# Timeline Track

An unbroken terracotta track with aligned milestones, dates, and short handover notes.

## Art direction

Make relative order immediately visible with one clean horizontal line. Label dates above short action names and keep visual weight in the actual milestones.

A single axis with three marker dots. Use a filled dot for the milestone that anchors the question.

**Best fit** — Chronologies, project milestones, handovers, sequences, and time-based lessons.

A design reference for this template is Notebook Tabs and Stencil & Tablet. The teaching layouts, spacing, palette, and sample content here are original to this collection.

## Design tokens

| Role | Value |
| --- | --- |
| Slide background | `#FBF7F0` |
| Main text | `#282221` |
| Accent | `#994D3A` |
| Supporting surface | `#F2E1D9` |
| Secondary text | `#61504A` |
| Guides and rules | `#C0A89B` |
| Text on the dark strip, where used | `#fff` |

- Display type — Source Sans 3, normal, weight about 620–720. Use 110–129 px for the cover and about 83 px for standard slide titles. Use the reference line height and stay clear of text collisions.
- Body type — Source Sans 3, 39–48 px, line-height about 1.25. Use semantic table headers and tabular numerals for comparable values. Source Sans 3 and Source Serif 4 are available on Google Fonts. Embed the character coverage needed by the lesson.
- Stage — fixed 1920 × 1080. Standard content inset is 94 px vertically and 112 px horizontally. Scale the whole stage in the browser. The reference HTML implements the layout and navigation with inline CSS and JavaScript.

## Layout recipes

1. **Title slide.** Introduce the sequence above an axis with three plain-language stages.
2. **Teach.** Show dates using one consistent naming format. Label the elapsed time separately from the order.
3. **Worked example.** Show the revised sequence, keeping unaffected milestone positions and wording recognizable.
4. **Practice.** Ask learners to update the downstream plan after a change to a milestone.
5. **Recap.** Use the teaching layout to put the takeaway first. Keep one response prompt or next action visible.

## Adapting to a new lesson

Start from the learning objective and replace the example content with the user's material. A speaking slide carries one reasoning step or question. A reading-first variant can add one brief explanation or evidence line beside the example. Split the lesson into additional slides when the type or line lengths would exceed the reference layout.

Use the accent for the same semantic job throughout the lesson. Keep measured values paired with a unit. Give practice prompts a concrete task and place model answers behind a reveal when the instructor wants learners to try first.

In a generated presentation, copy the complete Frontend Slides viewport CSS. Use an optional 240 ms opacity entrance and respect reduced motion. Inspect rendered slides at desktop and phone sizes, including any expanded answers.

The [HTML reference](template.html) demonstrates four English slides and opens offline. It includes keyboard navigation, optional text editing, and download of the edited copy. Select the approach in this file and adapt it to the user's content.
