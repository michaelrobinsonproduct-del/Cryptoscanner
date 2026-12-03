# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T19:24:51.473489+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47183734168
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 2b18502b8b762fb4c58387e280428ed33e9599c0 (atomic ledger/results publication)
**Ledger generation:** 2900 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3486 | 89.812 | 97.611 | +6.59% | -1.04% | 0.74x | 4.8 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.05037 | 88.249 | 91.551 | +5.64% | +0.12% | 0.61x | 2.0 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PAXG/USD | 3739.7 | 69.406 | 75.546 | +3.04% | -0.09% | 0.43x | 1.5 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | INJ/USD | 6.164 | 57.171 | 68.022 | +2.32% | -0.40% | 0.12x | 6.5 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | TRUMP/USD | 0.8078 | 57.125 | 66.086 | +4.15% | -1.80% | 1.01x | 7.4 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3738.8 | 56.935 | 64.640 | +2.94% | -0.07% | 0.26x | 0.3 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CT/USD | 0.1403 | 51.902 | 54.995 | +4.31% | +0.07% | 0.66x | 14.3 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | HYPE/USD | 64.51 | 48.924 | 56.939 | +0.50% | -0.77% | 0.58x | 3.1 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRIA/USD | 0.00257 | 43.494 | 56.390 | +6.82% | -0.78% | 0.10x | 38.9 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 12/100 | EXTREME 100/100 | Do nothing | WATCH |
| 10 | XPL/USD | 0.04607 | 26.725 | 38.884 | +1.36% | -0.63% | 0.10x | 8.7 | 2026-12-03T19:24:46.321994+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 97.611 | 3.3486 | -1.04% | 0.74x |
| 2 | NIGHT/USD | 91.551 | 0.05037 | +0.12% | 0.61x |
| 3 | PAXG/USD | 75.546 | 3739.7 | -0.09% | 0.43x |
| 4 | INJ/USD | 68.022 | 6.164 | -0.40% | 0.12x |
| 5 | TRUMP/USD | 66.086 | 0.8078 | -1.80% | 1.01x |
| 6 | XAUT/USD | 64.640 | 3738.8 | -0.07% | 0.26x |
| 7 | HYPE/USD | 56.939 | 64.51 | -0.77% | 0.58x |
| 8 | TRIA/USD | 56.390 | 0.00257 | -0.78% | 0.10x |
| 9 | CT/USD | 54.995 | 0.1403 | +0.07% | 0.66x |
| 10 | XPL/USD | 38.884 | 0.04607 | -0.63% | 0.10x |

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

- Persisted scans: 2900; predictions: 26496; observations: 1759061.
- Matured sampled outcomes across 1/6/24/48h: 73197; gap abstentions: 28119. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47183734168 · **Generation:** 2900 · **Legacy run:** 47183734168
**Main quote time:** 2026-12-03T19:24:51.473489+00:00 · **Legacy report time:** 2026-12-03T19:25:51.809317+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3486 | 89.81 | -1.04% | 0.74x | MODERATE 50/100 | VERY_HIGH 80/100 | Watch |
| 2 | NIGHT/USD | 0.05037 | 88.25 | +0.12% | 0.61x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 3 | PAXG/USD | 3739.7 | 69.41 | -0.09% | 0.43x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | INJ/USD | 6.164 | 57.17 | -0.40% | 0.12x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | TRUMP/USD | 0.8078 | 57.13 | -1.80% | 1.01x | WEAK 39/100 | VERY_HIGH 72/100 | Do nothing |
| 6 | XAUT/USD | 3738.8 | 56.94 | -0.07% | 0.26x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CT/USD | 0.1403 | 51.90 | +0.07% | 0.66x | WEAK 41/100 | VERY_HIGH 81/100 | Watch |
| 8 | HYPE/USD | 64.51 | 48.92 | -0.77% | 0.58x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRIA/USD | 0.00257 | 43.49 | -0.78% | 0.10x | WEAK 12/100 | EXTREME 100/100 | Do nothing |
| 10 | XPL/USD | 0.04607 | 26.73 | -0.63% | 0.10x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
