# Content review on 21 October 2026

Reviewed curriculum.json, listening.json, the detailed roadmap and Lesson 10 student/key specifications, and Lesson 1 to 4 student/key specifications. This is content QA, not visual render approval.

## Repairs applied

- The Lesson 10 writing prompt now requires recommending the Garden. Its supplied route, scoring criteria and model all use that destination. The former instruction permitted choosing a destination whose route was not supplied.
- Speaking preparation, Task 2 and the examiner prompts now explicitly use the visitor's quietest-morning requirement and the Garden recommendation. The route question and factual table remain consistent.
- Corrected the model's stated whitespace word count from 93 to 89.
- Roadmap prerequisite support threshold now uses 70 percent, since lessons do not all contain six retrieval items.
- Roadmap now refers to each key's actual practical criteria instead of claiming a shared 10 point check that is not present in all keys.
- Updated create_root_specs.py and regenerated only RoadmapDetailed and the two Lesson 10 JSON specifications.

## Checks passed

- Exactly ten curriculum lessons; local 10 is the four-skill cumulative assessment.
- Proposed weeks are 3 lessons, 2 lessons, 3 lessons, 2 lessons and match curriculum.json.
- Receptive marks: Listening 10 times 2 equals 20; Reading 10 times 2 equals 20, with R5 split into two distinct one-point facts.
- Productive marks: Writing 3 times 7 plus 3 times 3 equals 30; Speaking the same equals 30. Total 100.
- Target allocation: Month 3 is 14 plus 14 plus 21 plus 21 equals 70; prior foundations are 6 plus 6 plus 9 plus 9 equals 30. The primary-target interpretation is explicitly stated.
- One-to-one administration totals 5 plus 15 plus 20 plus 25 plus 20 plus 5 equals 90 minutes. Speaking sub-stages total 20. One-examiner group administration formula 70 plus 20N is mathematically correct; the six-learner example is 190 minutes.
- The Garden, Museum and Gallery table supports all ten reading answers. Writing and speaking supplied facts support the model, route and contingency.
- Lesson 1 to 4 original readings contain 117, 120, 121 and 118 whitespace-separated words. Writing models contain 84, 85, 88 and 91 words respectively. Each class stage list totals 90 minutes and treats home writing separately.
- Lesson 1 to 4 closed retrieval, vocabulary, guided, controlled, reading, noticing and exit answers match the tasks. Open tasks have models or observable criteria. Each has five chunks, pronunciation work, practical cards, home writing and Day 1/3/7/14/30 review.
- Independently reopened the official British Council pages for An invitation to a party, Changing a meeting time and Changing plans. The corresponding questions and supplied answers match their embedded official transcripts.

## Remaining production checks

- Listening media playback and exact durations remain unverified in listening.json at this review point. The parent is checking these separately. Transcript correctness does not itself verify successful classroom playback.
- All DOCX/PDF files still require render inspection. In particular, inspect default response lines: 78 underscore characters at 13 pt may wrap beyond the A4 text width. The intended seven-page student layouts may expand where vocabulary and grammar share a page.
- The Lesson 1 final task is best interpreted as a 60 to 90 second direction exchange with questions and checks, consistent with the curriculum overview, rather than requiring a long uninterrupted monologue for a short route.

Official transcript sources checked:

- https://learnenglish.britishcouncil.org/free-resources/listening/a2/invitation-party
- https://learnenglish.britishcouncil.org/free-resources/listening/a2/changing-meeting-time
- https://learnenglish.britishcouncil.org/free-resources/listening/a2/changing-plans
