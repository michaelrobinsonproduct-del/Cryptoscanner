# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-28T19:32:57.376881+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52368956297
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a5f2e459d496a894aacbada52cee467c8d731f6c (atomic ledger/results publication)
**Ledger generation:** 5702 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.3838 | 70.327 | 57.049 | +3.97% | -0.26% | 2.46x | 6.5 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | MODERATE 65/100 | HIGH 66/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.365 | 68.834 | 45.574 | +1.55% | +1.65% | 3.56x | 2.2 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | STRONG 89/100 | HIGH 60/100 | Watch | WATCH |
| 3 | MON/USD | 0.0091 | 54.363 | 57.357 | +3.64% | -1.20% | 1.30x | 11.0 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 4 | ALGO/USD | 0.10411 | 46.885 | 49.119 | +1.86% | +0.15% | 0.70x | 12.5 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | DGAI/USD | 0.71774 | 42.878 | 41.980 | +0.68% | -0.08% | 1.13x | 12.3 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 6 | JTO/USD | 0.16337 | 35.124 | 33.846 | +1.00% | -0.50% | 1.38x | 7.9 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | FIGHT/USD | 0.02006 | 34.359 | 44.737 | +3.99% | -0.64% | 0.28x | 29.9 | 2026-12-28T19:32:51.899939+00:00 | Not calibrated | WEAK 12/100 | EXTREME 93/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 57.357 | 0.0091 | -1.20% | 1.30x |
| 2 | RIVER/USD | 57.049 | 1.3838 | -0.26% | 2.46x |
| 3 | ALGO/USD | 49.119 | 0.10411 | +0.15% | 0.70x |
| 4 | PEARL/USD | 45.574 | 1.365 | +1.65% | 3.56x |
| 5 | FIGHT/USD | 44.737 | 0.02006 | -0.64% | 0.28x |
| 6 | DGAI/USD | 41.980 | 0.71774 | -0.08% | 1.13x |
| 7 | JTO/USD | 33.846 | 0.16337 | -0.50% | 1.38x |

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

- Persisted scans: 5702; predictions: 54659; observations: 3443339.
- Matured sampled outcomes across 1/6/24/48h: 166910; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1135 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52368956297 · **Generation:** 5702 · **Legacy run:** 52368956297
**Main quote time:** 2026-12-28T19:32:57.376881+00:00 · **Legacy report time:** 2026-12-28T19:33:25.066781+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.3838 | 70.33 | -0.26% | 2.46x | MODERATE 65/100 | HIGH 66/100 | Watch |
| 2 | PEARL/USD | 1.365 | 68.83 | +1.65% | 3.56x | STRONG 89/100 | HIGH 60/100 | Watch |
| 3 | MON/USD | 0.0091 | 54.36 | -1.20% | 1.30x | WEAK 32/100 | VERY_HIGH 71/100 | Do nothing |
| 4 | ALGO/USD | 0.10411 | 46.88 | +0.15% | 0.70x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | DGAI/USD | 0.71774 | 42.88 | -0.08% | 1.13x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 6 | JTO/USD | 0.16337 | 35.12 | -0.50% | 1.38x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 7 | FIGHT/USD | 0.02006 | 34.36 | -0.64% | 0.28x | WEAK 12/100 | EXTREME 93/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 36.285 | 92.53 | +1.75% | 1.57x | 9908 | STRONG 86/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
