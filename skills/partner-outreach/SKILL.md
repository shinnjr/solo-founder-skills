---
name: partner-outreach
description: >-
  Permanent playbook for creator, newsletter, YouTube, podcast, and quant-community
  partnerships for data products (and other public products). Use whenever researching,
  structuring, wiring up, or drafting outreach/replies to creators, affiliates, or sponsors.
  Enforces single-brand positioning, pricing optics (generous free samples + credible 25%
  reader discount, never 99%-off fire sales), short spoken vanity URLs (/creator), live
  billing truth, blader/humanizer voice, and a mandatory pre-send 6-point live quad check.
---

# Creator & Partner Outreach Playbook (`/partner-outreach`)

Turn cold or warm creator conversations into repeatable, self-serve, high-trust partner distribution without devaluing the product or promising unbuilt plumbing.

## 1. Research Before Pitching (Zero Generic Blasts)
1. **Inspect their live site & `/partners/` page first:** Map every existing partner, discount code, course price, and audience ICP.
2. **Never pitch overlapping data:** If they already partner with Financial Modeling Prep for fundamentals, drop fundamentals immediately and lead with our uncovered wedge (e.g., point-in-time event data with second-level `known_at_utc` timestamps, zero look-ahead bias, Form 4/13D/FDA/federal contracts, or hosted MCP for AI agents).
3. **Solve their weekly bottleneck:** Creators don't promote for an extra $50 commission. They feature a tool when it genuinely helps the audience they care about, makes their next episode or newsletter effortless to build, and makes them look sharp.

## 2. Pricing Optics & Canonical Live Terms (NEVER Improvise)
Always split **free reach** (maximum zero-friction eyeballs) from **price integrity** (institutional-grade paid value):
- **Never offer 99% off or desperate 100%-rev-share splits:** In quant/B2B data, cheap looks broken and desperation lowers creator trust.
- **Generous 100% free sample forever:** Host a real, clean 5-year downloadable Parquet sample at `https://data.example.com/samples/<slug>.parquet` (15k+ real rows, exact `known_at_utc`, zero login, Range + CORS enabled so `pd.read_parquet(url)` and DuckDB work in 1 line). Always save the file in **both** `~/lakehouse/serving/data-mall/samples/` (Mac rsync source of truth) **and** `oracle:/data/serving/data-mall/samples/`.
- **Exact live billing truth (`~/dev/data-mall/deploy/billing.mjs`, verify before quoting):**
  - **Commission:** **30% recurring** on Niche Store / Department plans (scales to 35% at $5k MRR, 40% at $15k MRR) and **25% recurring** on Whole Mall / All-Access, calculated net of Stripe fees.
  - **Window:** **24 months** per referred subscriber (`month_index <= 24`). Never claim "lifetime" unless `billing.mjs` changes.
  - **Tracking & Hold:** **60-day `adf_ref` cookie** (`Max-Age=5184000`) + spoken sandbox code attribution; **45-day refund/chargeback hold**; paid monthly with a statement once balance reaches **$50**.
- **Credible VIP reader perk:** Automatic **25% off** at Stripe Checkout via `partner_storefronts.mjs` (`resolvePartnerReaderDiscount`) + **50 free API/MCP queries** with spoken code `<CREATOR>50` (zero credit card).
- **Veteran creator sweetener:** Offer a **free full account** for the creator themselves (or free sandbox access for their paid course students) if they decide to build a tutorial ($0 cost, zero public price dilution).

## 3. Single-Brand Front Door & Spoken Vanity URL
- **One brand only per outreach:** Never mix `lake.example.com` and `data.example.com` in the same partner email.
- **Short spoken vanity URL (`data.example.com/<creator>`):** Never send a 55-character path like `/partner/pyquant-news/activist-insiders`. Add `"vanity_slug": "<creator>"` in `datasets/partners.json` so `https://data.example.com/<creator>` sets the 60-day `adf_ref` cookie and 302-redirects cleanly to `/partner/<slug>/<store>` with copy-paste Python & MCP quickstart snippets right below the hero.

## 4. Human-Writing Gate (`humanizer`)
Run every draft through `your humanizer style guide` (`blader/humanizer` v4.0 + the founder's Personal Voice):
- Keep replies under ~170 words, plain everyday sentences, natural contractions, warm and low-pressure.
- Zero em-dashes, zero colon-label lists (`Attached:`, `Reader sample:`), zero stuffed parentheticals, zero clipped sales closers (`Zero pressure.`).
- Answer every explicit question directly + anticipate the top 2 unspoken ones (monthly payout statement, copy-paste code already on the partner page) without data-dumping.

## 5. Mandatory 6-Point Live Quad Check (BEFORE Asking the founder to Send)
Never draft or send a partner email until every single check below passes live:
1. **Local & Mac Sync Source Parquet:** Verify row count, unique entities, date range, and `0` null `known_at_utc` in both attachment and `~/lakehouse/serving/data-mall/samples/<file>.parquet`.
2. **Live Remote Python/DuckDB Read:** Run real `pandas.read_parquet("https://data.example.com/samples/<file>.parquet")` and DuckDB `httpfs` read over HTTPS (confirms Cloudflare `browser_check` isn't blocking Python and Range `206` works).
3. **Live Vanity URL & Cookie:** Confirm `https://data.example.com/<vanity>` returns `302` -> `/partner/<slug>/<store>` with `Set-Cookie: adf_ref=<ref>; ... Max-Age=5184000`, and final `200` page contains `read_parquet`, `<CODE>50`, and `25%`.
4. **Live 50-Credit Sandbox & MCP Auth:** Call `POST /api/v1/sandbox-key` with `{"sandbox_code":"<CODE>50"}` -> `201` (`credits_total: 50`, `affiliate_ref` set), then call `tools/list` on `/mcp` using that minted key -> `200`.
5. **Live Stripe Checkout Discount:** Call `POST /api/billing/checkout` with `affiliate_ref` -> verify `partner_discount_pct: 25`, discounted `amount_usd` (`$74.25`), and real `https://checkout.stripe.com/...` URL.
6. **Exact Draft + Attachment Check:** Read back the saved Gmail draft via `gmail readonly` and confirm exact wording + exact attachment filename & byte size. Pause for owner `"send it"` approval (True Hard Red Line #2).

## 8. Repeatable Deep-Research Outreach Factory v2 (Zero Templates, Zero Presumption)

**ABSOLUTE RULES FOR COLD OUTREACH:**

1. **NEVER Pre-Publish a Co-Branded Partner Page Before They Say Yes:** Putting a stranger's podcast or newsletter name on a live public page with an "FTC Paid Partner Disclosure" before they have even replied is presumptuous and sloppy. Only provision `data.example.com/<creator>` via `activate-partner` **AFTER** they reply and agree to partner!
2. **Deep Founder & Business Dossier Stays Behind the Scenes:** Research the real person, their business model, audience ICP, tool stack (`Excel/CSV` vs `Python/Parquet`), recent work, and existing sponsors, and **NEVER awkwardly name-drop their sponsors** in a cold email ("Since DAT already covers rates..."). Use sponsor research privately so you pick a clean, non-overlapping angle without sounding like an AI flexing its web scrape.
3. **Cold Email #1 Constitution (75 to 100 Words, Zero Links, Zero Shorthand, 2-3 Word Subject):**
   - **Subject:** 2 to 3 words max (2 is ideal), sounds like an ongoing conversation (`reefer vetting`, `VA IT bids`).
   - **Opener:** Direct `Name, ...` (no `Hi`/`Hey`). Brief episode/article hook without bloated details.
   - **Body (75 to 100 words, ~450 to 580 chars, ZERO em-dashes, ZERO telegram shorthand, ZERO parenthetical noun-dumps):** Care genuinely about helping their audience. Explain the real daily pain their audience hits because ChatGPT wasn't trained on this live data, name concrete verified feeds the store holds for their field so their listeners' AI agents get real answers, make clear we put their name on the store with zero work on their end and only take it live on their go-ahead, and they keep 30% of subscriber money if useful. **ZERO links in email #1** (reply for a preview so we stay out of spam).
   - **Email #2 (After They Reply Yes):** Activate their live short vanity URL (`data.example.com/<creator>`) via `activate-partner`, send their custom white-label store link + custom CSV/Parquet sample + `<CODE>50` 50-credit API/MCP sandbox code + 25% automatic reader discount.
4. **Enforce the Mechanical Cold-Outreach Gate via `partner_outreach_factory.py`:**
   - Stage bespoke cold notes (checks complete dossier, **45 to 105 words / <= 620 chars**, **<= 3-word subject**, **ZERO URLs in body**, **<= 18% pairwise 4-gram overlap**, zero em-dashes, zero telegram shorthand, zero parenthetical noun-dumps, no Hi/Hey, and verifies our prepared custom sample file is live & ready for email #2): `python3 your outreach CLI stage-bespoke <batch.json> --stage-gmail --replace-drafts`
   - Provision live white-label vanity page **ONLY after they reply yes**: `python3 your outreach CLI activate-partner <email>`
   - Send ONLY after the founder explicitly approves: `python3 your outreach CLI send-approved --batch-id <batch_id> --confirm-james-approved`
