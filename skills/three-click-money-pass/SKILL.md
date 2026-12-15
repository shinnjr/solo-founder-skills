---
name: three-click-money-pass
description: >-
  Run "The 3-Click Money Pass" (backed by The Sophie Test) on any product domain
  to turn a noisy data dashboard or cluttered landing page into a 2-to-3-click,
  zero-jargon, conversion-first money workflow.
---

# The 3-Click Money Pass

**North Star ("The Sophie Test"):** Can a cold stranger open the front door, immediately understand how they make money here, click their lane, and be inside the real working product in 2 to 3 clicks without ever asking *"what does this number mean?"*

Origin: Proven on `app.example.com/lenders` (went from a noisy metric dump to a 3-lane predictive call desk with Close Score Math, 500 free starting credits, and 1-field email signup).

## The 6 Non-Negotiable Rules

1. **Strip Vanity Metrics & Developer Jargon Off the Front Door:**
   - Kill aggregate noise ("262 deals, $111M", internal schema names, technical terms like "delayed financing") that does not tell a buyer how to make money in the next 5 minutes.
   - As little text as possible. Every headline, card, and button must answer: *why click this and how does it make me money?*
   - Use `humanizer` on every visible string. Zero em-dashes (`-`) or en-dashes (`-`).

2. **One Clear Job on the Landing Page -> 2-3 Clicks to Action:**
   - The only job of `/` (or the vertical front door) is to get the visitor to click into their money lane.
   - Cut link/button sprawl. Put secondary filters, power tools, and bells-and-whistles into a clean left-hand column or drawer inside the app, never on the landing hero.

3. **Organize Around Buyer Money Lanes (Job-to-be-Done):**
   - Split the entry around how the buyer actually thinks about making money (for example: **Fast-Close / Urgent Lane** vs. **Biggest Checks** vs. **Full List**), with clear differentiation between tiers/credits so they know why one lane costs more than another.

4. **Honest Claims + Show-Your-Work Math:**
   - Never overclaim or imply unverified borrower/buyer intent (e.g., never say "asked for quotes today" unless they actually did).
   - Instead, rank with honest predictive signals and **show the math** directly in the UI (e.g. "Close Score Math" / visible scoring factors) so buyers trust why the top rows sit at #1.

5. **Zero-Friction Onboarding (1-Field Email + Generous Free Credits):**
   - Let cold buyers test-drive the real desk in seconds.
   - 1-field email signup (new email -> instant session + generous starting credits + welcome email; returning email -> 1-click magic link). No long forms, no sales calls.

6. **Surgical Iteration (Never Overcorrect):**
   - When tuning an existing page, preserve what is already working (locked brand wordmarks like `brand.`, working fast-track lanes, good copy).
   - Build via `your worker CLI` (when delegating edits), verify live with Playwright screenshots + `verify`, and deploy straight to production.
