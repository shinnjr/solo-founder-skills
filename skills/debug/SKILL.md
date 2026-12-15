---
name: debug
description: >-
  Use strictly when diagnosing bugs, failing tests, runtime crashes, container errors,
  or unexpected regressions ("/debug", "why is this broken", "fix this error").
  Enforces root-cause proof before any code edit and stops runaway patch loops.
  Do not use for greenfield feature builds.
---

# Systematic Root-Cause Debugging (`/debug`)

**Iron Law:** Zero code edits until you have reproduced the failure and proven the root cause with direct evidence. Symptom patches are failure.

## 4-Step Protocol
1. **Read & Reproduce:** Read the full error message, stack trace, exit code, and logs (never skim). Trigger the failure reliably on demand before touching code.
2. **Check Recent Drift:** Inspect `git diff`, `git log -5`, environment variables, and container/runtime versions to see what changed.
3. **Trace Component Boundaries:** Log or inspect exact inputs/outputs at each boundary (HTTP -> handler -> DB/Parquet -> UI) until you isolate the first point where reality diverges from expectation. Grep *every* caller of the broken function so you fix the shared root cause once, not one symptom site.
4. **Prove the Fix:** Add the smallest failing regression test (when testable), apply the minimal clean fix, and confirm the test + original repro now pass fresh via `verify`.

## 2-Strike Architecture Stop
If **2 targeted fixes fail** to eliminate the bug, **stop patching**. Re-read the surrounding module cleanly, question the underlying assumption or design, and propose a clean rewrite or root architectural fix instead of piling patch on patch.
