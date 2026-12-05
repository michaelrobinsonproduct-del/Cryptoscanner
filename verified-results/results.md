# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T01:55:56.418162+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47463801322
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 5e48ca0460496728734f8888cc783d0b14935b9b (atomic ledger/results publication)
**Ledger generation:** 3068 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 605; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.03387 | 72.093 | 80.659 | +5.55% | -1.31% | 0.80x | 26.3 | 2026-12-05T01:55:53.304727+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 2 | EUL/USD | 0.731 | 49.050 | 55.181 | +9.78% | +0.14% | 0.32x | 44.2 | 2026-12-05T01:55:53.304727+00:00 | Not calibrated | WEAK 30/100 | EXTREME 97/100 | Do nothing | WATCH |
| 3 | DGAI/USD | 0.81434 | 37.444 | 34.530 | +1.35% | +0.23% | 1.18x | 37.6 | 2026-12-05T01:55:53.304727+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ASTER/USD | 0.34534 | 33.790 | 39.285 | +1.44% | -0.44% | 0.67x | 17.1 | 2026-12-05T01:55:53.304727+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | CT/USD | 0.1249 | 18.816 | 23.773 | +0.64% | +0.81% | 0.10x | 24.1 | 2026-12-05T01:55:53.304727+00:00 | Not calibrated | WEAK 29/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 80.659 | 0.03387 | -1.31% | 0.80x |
| 2 | EUL/USD | 55.181 | 0.731 | +0.14% | 0.32x |
| 3 | ASTER/USD | 39.285 | 0.34534 | -0.44% | 0.67x |
| 4 | DGAI/USD | 34.530 | 0.81434 | +0.23% | 1.18x |
| 5 | CT/USD | 23.773 | 0.1249 | +0.81% | 0.10x |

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

- Persisted scans: 3068; predictions: 27838; observations: 1860676.
- Matured sampled outcomes across 1/6/24/48h: 77060; gap abstentions: 30761. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 408 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47463801322 · **Generation:** 3068 · **Legacy run:** 47463801322
**Main quote time:** 2026-12-05T01:55:56.418162+00:00 · **Legacy report time:** 2026-12-05T01:56:29.076176+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.03387 | 72.09 | -1.31% | 0.80x | WEAK 31/100 | VERY_HIGH 84/100 | Do nothing |
| 2 | EUL/USD | 0.731 | 49.05 | +0.14% | 0.32x | WEAK 30/100 | EXTREME 97/100 | Do nothing |
| 3 | DGAI/USD ⭐ | 0.81434 | 37.44 | +0.23% | 1.18x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 4 | ASTER/USD | 0.34534 | 33.79 | -0.44% | 0.67x | WEAK 17/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | CT/USD | 0.1249 | 18.82 | +0.81% | 0.10x | WEAK 29/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.81417 | 47.70 | +0.23% | 1.18x | 42023 | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
