# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T19:45:57.214016+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51997876438
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 982c72fad5d7e1470de3e78775da3217262a37dd (atomic ledger/results publication)
**Ledger generation:** 5504 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 187.2923 | 108.418 | 94.433 | +7.81% | -0.20% | 2.83x | 11.1 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | ANTS/USD | 0.5408 | 65.997 | 76.268 | +8.90% | -0.31% | 0.13x | 1.8 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 3 | FUN/USD | 0.00899 | 51.105 | 57.335 | +4.53% | -0.11% | 0.43x | 11.1 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | WEAK 26/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | CC/USD | 0.08978 | 39.978 | 44.764 | +1.21% | +0.02% | 0.51x | 1.1 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03799 | 37.870 | 37.541 | +0.50% | +0.16% | 0.95x | 2.6 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | WEAK 39/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TON/USD | 0.74 | 26.031 | 23.368 | +0.82% | -0.14% | 1.33x | 27.1 | 2026-12-26T19:45:50.208109+00:00 | Not calibrated | WEAK 23/100 | EXTREME 85/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 94.433 | 187.2923 | -0.20% | 2.83x |
| 2 | ANTS/USD | 76.268 | 0.5408 | -0.31% | 0.13x |
| 3 | FUN/USD | 57.335 | 0.00899 | -0.11% | 0.43x |
| 4 | CC/USD | 44.764 | 0.08978 | +0.02% | 0.51x |
| 5 | NIGHT/USD | 37.541 | 0.03799 | +0.16% | 0.95x |
| 6 | TON/USD | 23.368 | 0.74 | -0.14% | 1.33x |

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

- Persisted scans: 5504; predictions: 53246; observations: 3323720.
- Matured sampled outcomes across 1/6/24/48h: 160714; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51997876438 · **Generation:** 5504 · **Legacy run:** 51997876438
**Main quote time:** 2026-12-26T19:45:57.214016+00:00 · **Legacy report time:** 2026-12-26T19:46:21.526416+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 187.2923 | 108.42 | -0.20% | 2.83x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | ANTS/USD | 0.5408 | 66.00 | -0.31% | 0.13x | WEAK 38/100 | VERY_HIGH 81/100 | Watch |
| 3 | FUN/USD | 0.00899 | 51.11 | -0.11% | 0.43x | WEAK 26/100 | EXTREME 94/100 | Do nothing |
| 4 | CC/USD | 0.08978 | 39.98 | +0.02% | 0.51x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.03799 | 37.87 | +0.16% | 0.95x | WEAK 39/100 | HIGH 67/100 | Watch |
| 6 | TON/USD | 0.74 | 26.03 | -0.14% | 1.33x | WEAK 23/100 | EXTREME 85/100 | Do nothing |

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
