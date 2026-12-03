# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T09:29:09.383256+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47075723923
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** acb2bad2759c63e751a69e6376ff26d15acb59d7 (atomic ledger/results publication)
**Ledger generation:** 2841 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 7.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PAXG/USD | 3646.26 | 52.801 | 42.699 | +0.47% | +0.17% | 1.92x | 1.4 | 2026-12-03T09:29:07.031687+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 2 | XAUT/USD | 3647.6 | 51.067 | 35.339 | +0.43% | +0.15% | 3.38x | 0.3 | 2026-12-03T09:29:07.031687+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.09831 | 25.219 | 32.434 | +1.49% | -0.58% | 0.57x | 33.7 | 2026-12-03T09:29:07.031687+00:00 | Not calibrated | WEAK 8/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | SPACE/USD | 0.006707 | 25.206 | 30.919 | +0.51% | +0.57% | 0.14x | 9.0 | 2026-12-03T09:29:07.031687+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PAXG/USD | 42.699 | 3646.26 | +0.17% | 1.92x |
| 2 | XAUT/USD | 35.339 | 3647.6 | +0.15% | 3.38x |
| 3 | USELESS/USD | 32.434 | 0.09831 | -0.58% | 0.57x |
| 4 | SPACE/USD | 30.919 | 0.006707 | +0.57% | 0.14x |

The baseline ordering is over this same confirmed WATCH pool, not an independent full-market baseline scan.
The separate legacy-inspired scanner publishes its own WATCH signals in a later, read-only GitHub artifact linked by this paper run ID.

**30%+ in 48h probability:** NOT CALIBRATED. The separate signal-confidence index (0–100) expresses current setup strength, NOT odds of a gain. Risk varies by spread, momentum and volume; every candidate remains speculative. The action is a research consideration, not an executed or authorized trade. A more substantial entry requires independently qualified held-out calibration.

## Learning and coverage

| Forward horizon | Evidence status | Verified matured / hits |
|---|---|---|
| 1h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 6h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 24h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |
| 48h | PER HORIZON NOT INDEPENDENTLY VERIFIED | NOT VERIFIED |

- Persisted scans: 2841; predictions: 25996; observations: 1723099.
- Matured sampled outcomes across 1/6/24/48h: 72652; gap abstentions: 26564. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 390 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47075723923 · **Generation:** 2841 · **Legacy run:** 47075723923
**Main quote time:** 2026-12-03T09:29:09.383256+00:00 · **Legacy report time:** 2026-12-03T09:29:49.152159+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3646.26 | 52.80 | +0.17% | 1.92x | STRONG 71/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD ⭐ | 3647.6 | 51.07 | +0.15% | 3.38x | STRONG 81/100 | HIGH 60/100 | Watch |
| 3 | USELESS/USD | 0.09831 | 25.22 | -0.58% | 0.57x | WEAK 8/100 | EXTREME 88/100 | Do nothing |
| 4 | SPACE/USD | 0.006707 | 25.21 | +0.57% | 0.14x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3648.22 | 50.03 | +0.17% | 1.92x | 2785 | STRONG 70/100 | HIGH 55/100 | Watch |
| 2 | XAUT/USD ⭐ | 3648.3 | 41.12 | +0.15% | 3.38x | 1563 | STRONG 76/100 | HIGH 60/100 | Watch |

**Same-run overlap:** PAXG/USD, XAUT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
