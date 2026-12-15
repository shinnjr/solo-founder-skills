---
name: ui-craft
description: >-
  Use BEFORE writing or editing any frontend UI, landing page, dashboard, HTML, or CSS,
  AND before shipping site changes. Enforces Series-D design direction, surface-mode craft,
  Radical Simplicity, anti-AI-slop rules, and real Playwright + pixel-vision verification
  (user-sim) with a >= 98/100 ship bar.
---

# UI Craft & Visual Proof (`/ui-craft`)

Prevent AI slop *before* line 1 of CSS, then prove the rendered pixels and click paths work before claiming done.

## 1. Pre-Code Art Direction (BEFORE Writing HTML/CSS)
1. **Pick the Surface Mode:**
   - **Persuade / Experience** (homepages, marketing, storefronts): Committed distinct brand world; the opening viewport must state the offer clearly, expose the real working primary action (not just a decorative link), and show proof only this product has.
   - **Operate / Read** (dashboards, atlases, desks, archives): Usable product shell first - the visual world lends *only* typography, palette, density, and one signature move (never a gimmicky costume or toy chrome).
2. **Lock Brand World & Radical Simplicity on `/`:**
   - Inspect and honor the target site's existing design tokens - never clone another Product brand's palette or fall back to dark-slate/navy + neon blue/green templates. **The brief wins.** Refinement preserves incumbent identity; redesign replaces it.
   - On `/`: max `4` top nav links + `1` primary CTA, `3-8` word headline, `<= 15`-word subhead, max `3` clean sections, generous whitespace; move deep catalogs, builders, calculators, FAQs, and archives onto inner routes.
3. **Craft Floor (Non-Negotiable):**
   - Contrast `>= 4.5:1` body (`>= 3:1` large); on tinted surfaces, tint secondary text from that hue rather than muddy gray. Body measure `65-75ch`, balanced headings, more space above a heading than below it.
   - Zero uppercase monospace eyebrows, emoji icons, nested cards-in-cards, zero-offset neon glow halos, AI-slop copy tells (run all user-facing headlines, subheads, body copy, CTAs, and empty states through the **`humanizer`** skill: ZERO em-dashes `-` or en-dashes `-` anywhere, zero `"It's not X, it's Y"`, dramatic one-line closers, forced triads, or sales buzzwords), or invented prices (`$29`/`$499`).

## 2. Fast Zero-LLM Playwright Check (Inner Loop)
- **5 Core Sites** (`lake-app`, `data-mall`, `property-app`, `internal-desk`, `founder-site`):
  ```bash
  cd user-sim && uv run user-sim collect-fleet --fleet configs/fleet_<site>.yaml --out-dir runs/check-<site>
  ```
- **Any Other Page / Local App:** Capture real desktop (`1440x900`) and mobile (`390x844`) Playwright screenshots + console/network/overflow check directly.
- Visually inspect the saved desktop and mobile PNGs with `read_file` (or invoke the read-only **`design-director`** custom subagent for a cold Series-D visual grade) and fix every deterministic defect before spending full fleet quota.

## 3. Full Pixel-Vision & Focus-Group Sweep (`run_workflow`)
For core-site changes, run `user-sim/workflows/fleet_sim.py` via `run_workflow`:
- Single site (default, ~75% lower quota): `Args={"site": "<slug>"}`
- Full 5-site fleet (pre-launch only): `Args={"fleet_file": "configs/fleet.yaml"}`

## 4. Immutable Ship Bar
- **Score `>= 98/100`** (`0` P0/P1 defects; never weaken `configs/design_rubric.md`).
- **Rendered truth:** `0px` horizontal overflow (`1440x900`, `390x844`, `320px`), `>= 24x24px` tap targets, real form labels, `0` console/4xx-5xx errors, zero clipped/orphaned words, and every visible link/tab/CTA delivers its label's promise.
- **Visible proof to the founder:** Copy final desktop + mobile screenshots into the Artifact directory and embed/link them (or give a live URL) - never ask the founder to open localhost blind.
