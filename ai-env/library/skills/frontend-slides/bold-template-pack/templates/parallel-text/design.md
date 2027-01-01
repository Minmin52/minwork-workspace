# Parallel Text

An aligned reading spread with a plum gutter and line-level emphasis.

## Art direction

Build a paired reading rhythm. The learner should find the matching example and explanation by looking across the stage once. Give the accent to the target phrase.

A plum vertical rule and soft tint anchor the explanation column. The paired lines start on one baseline.

**Best fit** — Language teaching, English usage, paraphrasing, paired readings, and vocabulary.

A design reference for this template is Soft Editorial and Notebook Tabs. The teaching layouts, spacing, palette, and sample content here are original to this collection.

## Design tokens

| Role | Value |
| --- | --- |
| Slide background | `#F9F4ED` |
| Main text | `#211D24` |
| Accent | `#783E58` |
| Supporting surface | `#F1E2E9` |
| Secondary text | `#604F5C` |
| Guides and rules | `#C2A8B3` |
| Text on the dark strip, where used | `#fff` |

- Display type — Source Serif 4, normal, weight about 620–720. Use 110–129 px for the cover and about 83 px for standard slide titles. Use the reference line height and stay clear of text collisions.
- Body type — Source Sans 3, 39–48 px, line-height about 1.25. Use semantic table headers and tabular numerals for comparable values. Source Sans 3 and Source Serif 4 are available on Google Fonts. Embed the character coverage needed by the lesson.
- Stage — fixed 1920 × 1080. Standard content inset is 94 px vertically and 112 px horizontally. Scale the whole stage in the browser. The reference HTML implements the layout and navigation with inline CSS and JavaScript.

## Layout recipes

1. **Title slide.** Use one paired phrase below the title. Give each side a clear label.
2. **Teach.** Use two short pairs to show the difference in meaning. Highlight the phrase that changes.
3. **Worked example.** Introduce the situation above one pair. Follow with one sentence that connects the phrase to the situation.
4. **Practice.** Give learners one prompt and reveal a model response after they try it.
5. **Recap.** Use the teaching layout to put the takeaway first. Keep one response prompt or next action visible.

## Adapting to a new lesson

Start from the learning objective and replace the example content with the user's material. A speaking slide carries one reasoning step or question. A reading-first variant can add one brief explanation or evidence line beside the example. Split the lesson into additional slides when the type or line lengths would exceed the reference layout.

Use the accent for the same semantic job throughout the lesson. Keep measured values paired with a unit. Give practice prompts a concrete task and place model answers behind a reveal when the instructor wants learners to try first.

In a generated presentation, copy the complete Frontend Slides viewport CSS. Use an optional 240 ms opacity entrance and respect reduced motion. Inspect rendered slides at desktop and phone sizes, including any expanded answers.

The [HTML reference](template.html) demonstrates four English slides and opens offline. It includes keyboard navigation, optional text editing, and download of the edited copy. Select the approach in this file and adapt it to the user's content.
