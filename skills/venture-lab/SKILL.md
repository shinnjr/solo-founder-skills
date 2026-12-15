---
name: venture-lab
description: >-
  Permanent Global Venture Lab v2 for discovering standalone, automated, multi-source
  aggregated-data and picks-and-shovels businesses ("/venture-lab", "find a business to clone",
  "search the globe for zero-cost clones", "what should we spin up next"). Enforces the
  4-Moat Aggregated-Data Constitution, automated pre-flight checks (live demand + RDAP anchor
  age + anti-doc-scrape), and a Mandatory 3-Seat Independent Hostile Council before any idea
  can ever promote or reach the founder.
---

# Global Venture Lab v2 (`/venture-lab`)

**Iron Law:** NEVER pitch a business idea to the founder from LLM memory, single-endpoint scraping, or a single `flash` critic pass. Every candidate MUST clear **automated pre-flight checks (`preflight_check.py`)**, execute a **real live operational probe**, pass **all 3 independent hostile seats** (Stage 6A fast kill-gate `mbb-auditor` + `trust-red-teamer` on `flash`, escalating ONLY survivors to Stage 6B full-strength `venture-killer` on `inherit`), and exit `0` from `verify_venture_hit.py --promote` before founder review.

## Canonical Lab Location
- Workspace: `./venture-lab/`
- SQLite Ledger & Compact CLI: `python3 lab_db.py next-brief` / `check-slug` / `record` / `stats`
- Pre-Flight Verifier (`$0` live demand, RDAP age, anti-doc-scrape): `python3 preflight_check.py`
- Constitution & Matrix: `program.md`, `PROVEN_MODELS.tsv`, `COUNTRY_MATRIX.tsv`
- Graveyard & Verified Survivors: `DEAD_ENDS.md`, `LIVE_HITS.md`
- Deterministic 6-Gate + 3-Seat Gatekeeper: `python3 verify_venture_hit.py candidates/<file>.json --promote`

## Mandatory Execution Protocol (v2)
1. **Load Compact State First:** Run `python3 lab_db.py next-brief` (`<2KB`) and `python3 lab_db.py check-slug <slug>` - NEVER dump 170KB+ raw markdown logs into context.
2. **Hunt High-Moat Aggregated Data (Tracks A & B):**
   - **Track A (`global_clone`):** Multi-source global clones & `$5K-$50K/yr` sales-call dinosaur undercuts (`HigherGov`, `ImportYeti`, `Shovels.ai`, `GridStatus`, `Pappers`, `Middesk`, `Trellis`).
   - **Track B (`lake_spinout`):** Standalone commercial vertical brands built on existing multi-source regional or global datasets (strictly firewalled from `internal.example.com`).
   - Require `>= 1` of the 4 moats: `many_to_one_fragmentation`, `multi_source_join`, `local_ai_pdf_extraction`, `pit_history_and_dinosaur_undercut`.
3. **Run Pre-Flight & Live Operational Probe FIRST:**
   - Verify live Google Autocomplete demand (`preflight_check.py demand --gl <cc> --hl <lang> ...`) and anchor domain ages (`preflight_check.py anchor-age ...`).
   - Write & execute `probes/probe_<slug>.py` returning `>= 10` real distinct operational records (NEVER doc/OpenAPI scraping; `>= 2` distinct live sources for fragmentation/cross-join moats).
4. **Incumbent Vulnerability + Mandatory Moat-Upgrade Pass:**
   - Do NOT auto-kill because a raw gov portal, dev Apify scraper, or `$5K-$50K/yr` quote-only dinosaur exists! Only kill if a modern SEO-dominant `<$300/mo` self-serve king already owns the unified workflow.
   - Before killing a high-demand niche, run a **Moat-Upgrade Pass** to see if joining 2-3 datasets, adding local-AI PDF extraction, or expanding multi-jurisdiction makes it unkillable.
5. **Stage Gates 1-5 (`--stage-only`):** Write `candidates/VL-NNN_<slug>.json` and pass `python3 verify_venture_hit.py candidates/VL-NNN_<slug>.json --stage-only` (exit `0`).
6. **Mandatory 3-Seat Independent Hostile Council (2-Stage Quota-Smart Gate):**
   - **Stage 6A - Fast Kill Gate (Parallel on `flash` / Gemini 4 Hydrogen):** Spawn Seats 2 & 3 in parallel FIRST:
     - **Seat 2:** `invoke_subagent(TypeName="mbb-auditor", Model="flash", ...)` (bottom-up TAM waterfall, anchor proof, SERP B2B intent, `$0`-CAC distribution, portfolio synergy)
     - **Seat 3:** `invoke_subagent(TypeName="trust-red-teamer", Model="flash", ...)` (legal/PII/copyright, real Paddle/Stripe rails, Chicago host RAM/disk fit, cynical buyer test)
   - If **EITHER** Stage 6A seat returns `KILLED` -> **STOP immediately** (do NOT spawn Seat 1), delete dead probe, record kill via `lab_db.py record`, and pivot cleanly.
   - **Stage 6B - Full-Strength Final Boss (Survivors Only, `Model="inherit"`):** ONLY if **BOTH** Stage 6A seats return `SURVIVED`, escalate to:
     - **Seat 1:** `invoke_subagent(TypeName="venture-killer", Model="inherit", ...)` (full-strength live probe re-run, competitor/ToS/data-depth kill pass)
   - If Seat 1 returns `KILLED` -> delete dead probe, record kill via `lab_db.py record`, and pivot cleanly.
   - Only if **ALL 3 SEATS** return `SURVIVED` -> populate `gate6_three_seat_council` (recording `"model_tier": "inherit"` for Seat 1 and `"flash"` for Seats 2 & 3), run `python3 verify_venture_hit.py candidates/VL-NNN_<slug>.json --promote` (exit `0`), record `SURVIVED` in `lab_db.py`, and present to the founder in **2-4 crisp plain-English sentences** + clickable Artifact!
