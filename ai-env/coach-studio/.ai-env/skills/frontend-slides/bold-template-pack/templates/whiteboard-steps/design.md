# Whiteboard Steps

A spare whiteboard with cobalt baselines and visible worked values.

## Art direction

Teach the transformation one line at a time. The board is nearly blank until the calculation arrives, with cobalt reserved for operators and the final result.

A 5 px top rule across the expression. Worked values use tabular numerals and share a baseline.

**Best fit** — Worked calculations, formulas, operations examples, and numerical reasoning.

A design reference for this template is Swiss Modern and Cobalt Grid. The teaching layouts, spacing, palette, and sample content here are original to this collection.

## Design tokens

| Role | Value |
| --- | --- |
| Slide background | `#F8FAFF` |
| Main text | `#16263E` |
| Accent | `#244AA1` |
| Supporting surface | `#EAF1FC` |
| Secondary text | `#4F5D73` |
| Guides and rules | `#B1BFD8` |
| Text on the dark strip, where used | `#fff` |

- Display type — Source Sans 3, normal, weight about 620–720. Use 110–129 px for the cover and about 83 px for standard slide titles. Use the reference line height and stay clear of text collisions.
- Body type — Source Sans 3, 39–48 px, line-height about 1.25. Use semantic table headers and tabular numerals for comparable values. Source Sans 3 and Source Serif 4 are available on Google Fonts. Embed the character coverage needed by the lesson.
- Stage — fixed 1920 × 1080. Standard content inset is 94 px vertically and 112 px horizontally. Scale the whole stage in the browser. The reference HTML implements the layout and navigation with inline CSS and JavaScript.

## Layout recipes

1. **Title slide.** Place the title and outcome above a single board line. Use the expression as a preview of the reasoning.
2. **Teach.** State the rule in one sentence. Place a compact symbolic expression on a separate ruled line.
3. **Worked example.** Show the input, divisor, and result in three equal-width columns, with a visible unit on each value that needs one.
4. **Practice.** Pose a new set of numbers under the same visual structure. Reveal the expected result after discussion.
5. **Recap.** Use the teaching layout to put the takeaway first. Keep one response prompt or next action visible.

## Adapting to a new lesson

Start from the learning objective and replace the example content with the user's material. A speaking slide carries one reasoning step or question. A reading-first variant can add one brief explanation or evidence line beside the example. Split the lesson into additional slides when the type or line lengths would exceed the reference layout.

Use the accent for the same semantic job throughout the lesson. Keep measured values paired with a unit. Give practice prompts a concrete task and place model answers behind a reveal when the instructor wants learners to try first.

In a generated presentation, copy the complete Frontend Slides viewport CSS. Use an optional 240 ms opacity entrance and respect reduced motion. Inspect rendered slides at desktop and phone sizes, including any expanded answers.

The [HTML reference](template.html) demonstrates four English slides and opens offline. It includes keyboard navigation, optional text editing, and download of the edited copy. Select the approach in this file and adapt it to the user's content.
