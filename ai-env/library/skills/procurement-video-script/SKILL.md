---
name: procurement-video-script
description: >-
  Draft educational and coaching video script packages (1 Long-form YouTube video
  plus 3–4 YouTube Shorts / Reels) grounded in the Procurement Knowledge Vault via
  Obsidian. Use when the user asks to plan a Procurement video episode, write a
  YouTube script, turn a Knowledge Vault note or case into Shorts/Reels, craft
  Procurement hooks/titles/thumbnails, or repurpose a long Procurement lesson into
  short-form coaching clips.
---

# Procurement Video Script Studio

Turn one Procurement decision or method from the **Procurement Knowledge Vault** into a complete, publish-ready content package: **1 Long-form YouTube script (8–12 min)** + **3–4 Short-form scripts (YouTube Shorts / Reels, 35–55 sec)** with a clear Shorts-to-Longform bridge and strict source traceability.

## Operating Principles

1. **Vault-first truth.** Ground every method, formula, threshold, and case in `Procurement Knowledge Vault` (`START_HERE.md`, `10_Knowledge`, `20_Playbooks_and_Tools`, `30_Cases`, `40_Sources`). Use `obsidian-cli` when available, or read the verified Markdown notes directly.
2. **Never invent numbers, cases, or legal rules.** If a figure or real-world example is missing, ask the user or write the beat without fabricating data.
3. **Separate simulated data from real cases.** When using Northstar goods/services cases or classroom workbooks, label them clearly as simulated examples (`case mô phỏng`) both in the script notes and spoken phrasing. Flag consequential legal, tax, contract, or safety claims for specialist review.
4. **Write for the ear, not the eye.** Use natural Vietnamese spoken cadence with accurate English Procurement terms (`TCO`, `RFx`, `3-way match`, `MOQ`, `lead time`, `SLA`) for lookup. Avoid generic AI filler ("trong video hôm nay chúng ta sẽ cùng khám phá...", "đừng quên like và subscribe" in the first 30 seconds).
5. **Hub-and-Spoke by design.** Build the Long-form script in self-contained teaching beats so 3–4 Shorts/Reels emerge naturally with distinct hooks and standalone payoffs.
6. **Human-in-the-loop gate.** This skill drafts and audits scripts; it never publishes or modifies canonical `10_Knowledge` / `40_Sources` notes.

## Before You Write

1. **Check the voice profile:** Look for `voice-profile.md` in the user's video workspace or `assets/voice-profile-template.md`. Match the user's tone, forbidden phrases, and target audience (e.g., junior buyers, procurement managers, SME owners in Vietnam — agriculture, eggs, dairy, food distribution when relevant).
2. **Pull source notes from Obsidian:** Identify the exact Work Question / Decision and read the linked notes (`10_Knowledge/...`, `20_Playbooks_and_Tools/...`, `30_Cases/...`, `40_Sources/S-...`). Record exact wikilinks and revision/source IDs.
3. **Clarify only what is missing** (do not interrogate): target audience, episode goal (educate / coach / generate discussion), and whether a real Vietnam industry example should replace or sit alongside a Northstar simulated case.

## Workflow (1 Long-Form + 3–4 Shorts/Reels)

### Step 1: Packaging (Title + Thumbnail as ONE Unit)

Write **5 Title + Thumbnail pairings**, then recommend the **top 2**:
- **Length check:** Keep the core subject inside the first **40 characters** (mobile feed cut) and total title under **60 characters** (desktop search cut).
- **Zero duplication:** The thumbnail text (**max 3–4 short words**) must add contrast, stakes, or a number—never repeat the title verbatim.
- **Concrete over vague:** Prefer a specific decision, risk, or number over adjectives like "bí mật", "tối thượng", "đỉnh cao".

### Step 2: Hook Engineering (First 15s for YouTube / First 3s for Shorts)

Load `references/procurement-hook-formulas.md` and write **5 hook options** across distinct archetypes (e.g., *The Mistake*, *Contrarian Flip*, *The Warning*, *The Teardown/Mini-Case*, *Direct Address*).
Evaluate each hook on 5 criteria (weakest-link check):
- **Specificity:** Names a real Procurement object, number, or failure mode.
- **Address:** Speaks directly to the viewer's role/situation in the first 6 words.
- **Stakes:** Names what goes wrong (margin loss, stockout, fraud, cash crunch, audit fail).
- **Curiosity:** Opens a loop without answering it in the same sentence.
- **Brevity:** 15–30 Vietnamese words for YouTube opening line; 10–18 words for Shorts 0–3s.

Present the **top 2 hooks** with a 1-line diagnosis of why they win.

### Step 3: Long-Form YouTube Script (8–12 Minutes)

Follow this beat structure using `assets/video-package-template.md`:
1. **Hook (0:00–0:15):** Confirm the title promise, open the tension, and tease the concrete tool/checklist shown in the video. No channel intro, no subscribe pitch.
2. **The Turn (0:15–0:45):** State in 1 sentence what decision the viewer will be able to make by the end, then start immediately.
3. **Core Teaching Beats (3–4 beats):**
   - *Beat 1 — The Hidden Trap / Baseline:* Why the common habit fails.
   - *Beat 2 — The Method / Decision Rule:* Pulled from `10_Knowledge`, explained plainly.
   - *Beat 3 — Worked Case:* Pulled from `30_Cases` (labeled if simulated) or Vietnam sector context.
   - *Beat 4 — Actionable Tool / Control:* Pulled from `20_Playbooks_and_Tools` (checklist, TCO table, approval gate).
   - Mark **every beat** with `[ON SCREEN: ...]` (table, diagram, Excel range, slide callout) so it is never a static talking head.
4. **Coaching Payoff & Single Close:** Give **one** coaching prompt or practical exercise (e.g., "Mở lại 3 PO gần nhất của bạn và kiểm tra...") + **one** CTA.
5. **Runtime estimate:** Estimate duration at **140–150 Vietnamese words/minute**.

### Step 4: 3–4 Shorts / Reels Scripts (35–55 Seconds Each)

Never dump raw clips from the long video. Write **3–4 standalone vertical scripts** mapped to the same Topic Pillar:
- **Short 1 — Myth / Mistake (Reach & VVSA):** Contrarian or costly mistake hook.
- **Short 2 — Quick Framework (Saves):** 1 decision rule or 3-step checklist in 45 seconds.
- **Short 3 — Risk / Mini-Case (Trust & Shares):** 1 concrete control failure and how to stop it.
- **Short 4 (Optional) — Coaching Q&A (Comments):** 1 realistic buyer dilemma asking viewers how they would decide.

For every Short, enforce:
- **New 0–3s hook** (assumes zero prior context; no welcome-back intro).
- **4-column table:** `Time | Spoken Audio | On-Screen Text (safe zone, different words from audio) | Visual / Shot`.
- **Escalation & Payoff:** Cut/visual reset every 3–5 seconds; deliver the promised rule before drop-off.
- **Loop point:** Optional closing line that feeds back into frame 1.
- **Shorts-to-Longform Bridge (3 surfaces):**
  1. *In-video callout* (last 4–5s, naming the exact concrete extra in the long video—not just "xem bản dài").
  2. *Pinned comment* template with timestamp/extra value.
  3. *End-frame text* label (safe zone).

### Step 5: Obsidian Output & Verification Gate

- Format output using `assets/video-package-template.md` with YAML frontmatter (`type: video-package`, `status: scripted`, `pillar`, `audience`, `sources`, `contains_simulation`) so it works with **Obsidian Bases** (`.base`).
- Save only to the user's designated content/video folder—never overwrite canonical vault notes.
- Include a **Source & Accuracy Check** listing: verified vault notes, simulated elements, and any legal/tax/commercial assumptions requiring review.
- End every run with: **"Chốt gói kịch bản này hay bạn muốn chỉnh hook / góc tiếp cận nào?"**

## Modes

- **"Lên khung series / content pillars"** → Map `START_HERE.md` Work Questions & `00_Indexes/Decisions` into 4–6 weekly Topic Pillars (each = 1 Long + 3 Shorts).
- **"Viết gói kịch bản tập [X]"** → Run Steps 1–5 end-to-end.
- **"Tách Shorts/Reels từ tập dài"** → Run Step 4 on an existing script or transcript.
- **"Sửa hook / title"** → Run Steps 1–2 only and critique weak beats.

## References & Assets

- `references/procurement-hook-formulas.md`: Procurement-adapted hook archetypes (Vietnamese + English terms) and anti-patterns.
- `assets/video-package-template.md`: Obsidian-ready Markdown skeleton for 1 Long-form + 3–4 Shorts + Bridge + Source Check.
- `assets/voice-profile-template.md`: Reusable persona and spoken-voice profile for the user.
