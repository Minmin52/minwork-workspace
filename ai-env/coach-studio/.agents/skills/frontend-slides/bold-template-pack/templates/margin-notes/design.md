# Margin Notes

A warm editorial page with a wide text measure and a quiet annotation rail.

## Art direction

Treat the stage like a well-typeset textbook spread. A single green rule creates a margin that can interrupt the reading rhythm with one genuinely useful annotation.

A 453 px annotation rail with a 3 px rule and 35 px inset. The main text carries the story in serif display type.

**Best fit** — Reading lessons, definitions, argument analysis, and annotation-led lectures.

A design reference for this template is Paper & Ink and Soft Editorial. The teaching layouts, spacing, palette, and sample content here are original to this collection.

## Design tokens

| Role | Value |
| --- | --- |
| Slide background | `#FAF4E8` |
| Main text | `#202927` |
| Accent | `#456253` |
| Supporting surface | `#F0ECE1` |
| Secondary text | `#4F5D53` |
| Guides and rules | `#A4ACA0` |
| Text on the dark strip, where used | `#fff` |

- Display type — Source Serif 4, normal, weight about 620–720. Use 110–129 px for the cover and about 83 px for standard slide titles. Use the reference line height and stay clear of text collisions.
- Body type — Source Sans 3, 39–48 px, line-height about 1.25. Use semantic table headers and tabular numerals for comparable values. Source Sans 3 and Source Serif 4 are available on Google Fonts. Embed the character coverage needed by the lesson.
- Stage — fixed 1920 × 1080. Standard content inset is 94 px vertically and 112 px horizontally. Scale the whole stage in the browser. The reference HTML implements the layout and navigation with inline CSS and JavaScript.

## Layout recipes

1. **Title slide.** Align the lesson title and one-line objective on the left. Bottom-align one short annotation beside the title block.
2. **Teach.** Set the definition in the main column. Use a single margin question to help learners test the definition.
3. **Worked example.** Place one quotation or source extract in 65 px serif text. Label what the quotation demonstrates in the annotation rail.
4. **Practice.** Leave a short sentence or passage on the left and a single thinking prompt on the right.
5. **Recap.** Use the teaching layout to put the takeaway first. Keep one response prompt or next action visible.

## Adapting to a new lesson

Start from the learning objective and replace the example content with the user's material. A speaking slide carries one reasoning step or question. A reading-first variant can add one brief explanation or evidence line beside the example. Split the lesson into additional slides when the type or line lengths would exceed the reference layout.

Use the accent for the same semantic job throughout the lesson. Keep measured values paired with a unit. Give practice prompts a concrete task and place model answers behind a reveal when the instructor wants learners to try first.

In a generated presentation, copy the complete Frontend Slides viewport CSS. Use an optional 240 ms opacity entrance and respect reduced motion. Inspect rendered slides at desktop and phone sizes, including any expanded answers.

The [HTML reference](template.html) demonstrates four English slides and opens offline. It includes keyboard navigation, optional text editing, and download of the edited copy. Select the approach in this file and adapt it to the user's content.
