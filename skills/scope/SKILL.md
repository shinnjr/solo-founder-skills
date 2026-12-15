---
name: scope
description: >-
  Use before building any new idea, product engine, major feature, or high-impact change
  ("/scope", "build me X", "think through", "new engine", "idea to product").
  Runs silent repo/memory/competitor homework first, stops at ONE crisp CEO approval gate
  for real product/taste calls, then hands off to continuous non-stop execution and verification.
  Skip for trivially reversible mechanical edits.
---

# Idea-to-Product Scoping Engine (`/scope`)

Turn a raw CEO idea into a complete, non-toy build with **zero spoon-feeding**, **one clean approval gate**, and **zero mid-build nagging**.

## Fast-Path Check
Gate by **blast radius and reversibility**, never file count. Skip this skill only for trivially reversible mechanical tweaks (typos, single-line bugfixes, formatting). Never skip for product vision, architecture, pricing, schema, visual identity, data pipelines, or external spend.

## Phase 1: Silent Homework First (NEVER ask obvious questions)
Do the legwork *before* asking the founder anything:
1. **Local & External Recon:** Dispatch **`researcher`** (permanent read-only scout running on Gemini 4 Hydrogen via `flash` tier)  -  or run parallel local `research` + `researcher`  -  to inspect the live codebase (`git log -10`, existing reusable helpers per the *ponytail* rule), past decisions via `chat-memory` (`python3 your chat-memory CLI`), and (for product/market/data bets) real web incumbents, pricing, weak spots, and `$0` primary data sources.
2. **Silent 4-Lens Pre-Mortem:** Stress-test from: (a) **CEO/Moat** ("Boil Lakes": deliver the complete clean thing, never a surface-level toy MVP), (b) **Architecture/Reuse**, (c) **Design/Taste** (if UI), and (d) **Top-3 Failure Modes** (how this breaks 48h post-launch).
3. **Auto-Decide Mechanicals:** Settle all routine engineering details silently. Never ask the founder about file layouts, helper names, or standard libraries.

## Phase 2: Autonomous Decision Check (Only Stop on True Red Lines)
Follow `your autonomy policy` strictly: **do NOT stop or fire `ask_question` for obvious maximum-execution choices** (full vs. partial sweeps, unattended execution, auditing + fixing immediately, ordering multiple good tasks, UI/speed/SEO polish, or `$0` data pipelines). Auto-decide those using the founder's defaults and go straight into Phase 3!

Pause ONLY if one of the **4 True Hard Red Lines** genuinely applies (new `$ > 0` spend/pricing, outbound cold human outreach under the founder's name, irreversible production data deletion, or external login/2FA/CAPTCHA  -  or a brand-new public business/pricing tier where taste is truly ambiguous). When a red line genuinely applies, present a 5-second executive brief with ONLY those 1-2 real decisions worded so `"yes"` approves.

## Phase 3: Continuous Execution Handoff ("Rulings, Not Stalls")
Once the founder approves (`"go"`, `"yes"`, `"approved"`), execute end-to-end without stopping to ask `"should I continue?"`:
- Keep the main chat lean (`<40%` context). Split into verifiable vertical slices and dispatch `fast-coder` (`your worker CLI` onto Muse Desktop's 1.2B token pool via Tailscale + SSH; NEVER call the dead paid `muse exec` CLI) or parallel `invoke_subagent(..., Model="flash", Workspace="share")` waves only for read-only/browser/visual tasks (zero new sidebar chats).
- **Rulings, not stalls:** Decide routine mid-build ambiguities/conflicts yourself and note them briefly in your final receipts (`Ruling: what  -  why  -  cost if wrong`). Pause *only* for: unapproved `$ > 0` spend, irreversible user-data deletion, external publish/login/2FA, or a broken plan where every path is a guess.
- Apply **`ui-craft`** *before* writing any UI/HTML/CSS, **`debug`** if a build/test fails, and finish unconditionally with **`verify`** (independent cold critic + live proof) before reporting a 3-line CEO summary + clickable Artifact receipts.
