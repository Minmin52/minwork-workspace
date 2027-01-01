# Staged Skill Library

These 24 skills were removed from global loading to keep default sessions lean. They stay committed in `ai-env` so both machines (`minwork` and `oaoa`) have identical copies ready for per-repository assignment.

## Install into a Repository

Run from the target repository root:

```powershell
& D:\Workspace\ai-env\scripts\env-repo.ps1 Install -Client antigravity -SkillPath D:\Workspace\ai-env\library\skills\<skill-name> -Scope Repo
& D:\Workspace\ai-env\scripts\env-repo.ps1 Apply -Client antigravity
```

Replace `antigravity` with `codex` (or run `Apply` for both clients) as needed.

## Catalog (24 Skills)

### Tool Building (1)
- `cli-anything` — Build, refine, test, and validate CLI-Anything Python harnesses for GUI apps or source repositories.

### Slides & Data Visualization (5)
- `frontend-slides` — Create animated HTML slide decks or convert PPT/PPTX presentations to web slides.
- `slidev` — Create developer-focused web slide decks with Slidev (Markdown, Vue, Vite).
- `antv-g2-chart` — Build and debug statistical charts with AntV G2 v5 (`@antv/g2`).
- `antv-g6-graph` — Build and debug network/graph visualizations with AntV G6 v5 (`@antv/g6`).
- `diagram-design` — Create branded editorial HTML/SVG/PNG architecture, flow, chart, and schematic diagrams (54 visual types).

### UI, Design & Motion (9)
- `unslop` — Remove AI-looking UI patterns and redesign web interfaces with intentional styling.
- `frontend-design` — Aesthetic direction, palette, typography, and layout guidance for distinctive web UI.
- `web-design-guidelines` — Review UI code against Web Interface Guidelines (accessibility, UX, best practices).
- `emil-design-eng` — Design-engineering polish for UI components and micro-interactions.
- `animate` — Build web animations from scratch (tool choice, properties, easing, duration, exit).
- `animation-performance` — Keep web animations within frame budget (compositor-only, GPU layers, jank debugging).
- `choreograph` — Coordinate staggered lists, hero entrances, view swaps, and multi-element motion.
- `improve-animations` — Read-only motion audit and prioritized improvement roadmap for a codebase.
- `review-animations` — Review animation and motion code against high craft standards.

### GSAP (8)
- `gsap-core` — Core GSAP API (`to`, `from`, `fromTo`, easing, stagger, `matchMedia`).
- `gsap-frameworks` — GSAP integration for Vue, Nuxt, Svelte, and SvelteKit.
- `gsap-performance` — GSAP animation performance optimization.
- `gsap-plugins` — GSAP plugins (`ScrollToPlugin`, `ScrollSmoother`, `Flip`, `Draggable`, `SplitText`, SVG/physics).
- `gsap-react` — GSAP integration for React and Next.js (`useGSAP`, `gsap.context`).
- `gsap-scrolltrigger` — Scroll-linked animations with GSAP ScrollTrigger.
- `gsap-timeline` — Sequencing and choreographing GSAP timelines.
- `gsap-utils` — GSAP utility helpers (`clamp`, `mapRange`, `normalize`, `interpolate`, `snap`, `wrap`).

### Domain-Specific: Procurement (1)
- `procurement-video-script` — Draft YouTube long-form and Shorts/Reels scripts grounded in the Procurement Knowledge Vault.
