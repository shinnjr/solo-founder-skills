---
name: verify
description: >-
  Use before claiming ANY build, fix, migration, or deployment is complete ("/verify",
  "ready to ship", "done"). Enforces fresh command evidence, real lint/tests, live
  runtime/container/data truth, an independent cold critic checking gaps and outside-the-diff
  callers, and clean git/secret/binary hygiene.
---

# Evidence-First Verification & Cold Critic (`/verify`)

**Evidence Before Assertions:** Never write `"done"`, `"fixed"`, `"passing"`, or `"should work"` without fresh, direct output from the final state.

## 1. Static, Lint & Real Tests
- Run the repo's real linter, typecheck, build, and test suite (`make check`, `ruff`, `biome`, `pytest`, `node --test`). Confirm `0` errors, `0` failures, and `0` newly skipped tests.

## 2. Live Ground-Truth & Portability
- **Web / API / Containers:** Hit real HTTP endpoints on the built container/runtime (never dev-server assumptions). Verify env-driven `PUBLIC_ORIGIN`, `BRAND_NAME`, and `CONTACT_EMAIL` (zero hardcoded domains or Mac `localhost` leaks). For any UI change, prove rendered pixels and click paths via `ui-craft`.
- **Oracle Sync Persistence & Outbound Quad Check:** For any file served from Oracle `/data/serving/` or `/data/lake/`, confirm it ALSO exists in the Mac rsync source (`~/lakehouse/serving/` or `~/lakehouse/lake/`) so `oracle-lakehouse-sync.sh` (`rsync --delete` every 2h) never silently deletes it. For any outbound email or public offer, live-verify every link, downloadable sample (including Python `pandas`/`urllib` user-agents through Cloudflare), promo/discount checkout price, sandbox/MCP key, and billing term against live code before sending.
- **Data / Lakehouse / Alpha:** Reject unpaginated API-cap row counts (`100`, `250`, `500`, `1000`, `2500`), verify UTC `known_at_utc` point-in-time timestamps (zero lookahead/backfill bias), run `your parity verification script` for Parquet<->SQLite parity, and require signals to beat a naive baseline with measured false-positive rate.

## 3. Independent Cold Critic (Substantial Builds, Migrations, or Claims)
Invoke the permanent read-only **`cold-critic`** custom subagent (runs on Gemini 4 Hydrogen via `flash` tier in your IDE agent; sequential `delegate` in Goose) with **zero author rationale**:
- **Spec & Gaps/Deltas:** Line-by-line audit against every original requirement.
- **Outside-the-Diff Callers:** For every changed signature, schema, route, or return value, grep every caller across the repo to catch cross-file breakage.
- **Reward-Hacking Hunt:** Flag stubs, mocks in production paths, swallowed `except:`/`catch` fallbacks, hardcoded placeholder prices, weakened tests, or silent partial results.
- Auto-fix any P0/P1 finding and re-verify (bounded `<= 2` ratchet rounds). Log disproved research paths in `DEAD_ENDS` where applicable.

## 4. Repo & Git Hygiene
- Run `git status --short` and `git diff --stat`. Confirm zero stray files, zero leaked secrets, zero staged/tracked binaries `> 1 MB` (`.sqlite`/`.parquet`), and zero `STATUS.md`/`BACKLOG.md` graveyards. Report concise pass/fail proof.
