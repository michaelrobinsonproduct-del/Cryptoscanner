# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T00:32:31.117287+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51870468803
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d800a7115314b5b162b393117506d4e48d0d2e1d (atomic ledger/results publication)
**Ledger generation:** 5424 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.4 | 63.815 | 49.169 | +0.40% | -0.07% | 6.46x | 4.7 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03807 | 61.765 | 42.388 | +0.71% | +0.88% | 2.51x | 2.6 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ICP/USD | 1.48 | 47.853 | 32.853 | +0.41% | +0.00% | 4.24x | 6.8 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 4 | ONDO/USD | 0.15969 | 45.844 | 29.616 | +0.29% | +0.25% | 2.78x | 13.2 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | STRONG 73/100 | HIGH 66/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.932e-06 | 43.375 | 36.977 | +0.38% | +0.18% | 1.55x | 5.1 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |
| 6 | INJ/USD | 5.286 | 38.402 | 33.566 | +0.61% | +0.34% | 1.31x | 9.5 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | MODERATE 64/100 | HIGH 60/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1313 | 32.395 | 40.294 | +1.08% | +0.31% | 0.06x | 15.2 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | WLD/USD | 0.262 | 28.445 | 31.538 | +0.54% | +0.11% | 0.63x | 11.4 | 2026-12-26T00:32:23.396371+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 49.169 | 42.4 | -0.07% | 6.46x |
| 2 | NIGHT/USD | 42.388 | 0.03807 | +0.88% | 2.51x |
| 3 | ENA/USD | 40.294 | 0.1313 | +0.31% | 0.06x |
| 4 | PEPE/USD | 36.977 | 3.932e-06 | +0.18% | 1.55x |
| 5 | INJ/USD | 33.566 | 5.286 | +0.34% | 1.31x |
| 6 | ICP/USD | 32.853 | 1.48 | +0.00% | 4.24x |
| 7 | WLD/USD | 31.538 | 0.262 | +0.11% | 0.63x |
| 8 | ONDO/USD | 29.616 | 0.15969 | +0.25% | 2.78x |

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

- Persisted scans: 5424; predictions: 52746; observations: 3275482.
- Matured sampled outcomes across 1/6/24/48h: 157712; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51870468803 · **Generation:** 5424 · **Legacy run:** 51870468803
**Main quote time:** 2026-12-26T00:32:31.117287+00:00 · **Legacy report time:** 2026-12-26T00:32:58.555118+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 42.4 | 63.81 | -0.07% | 6.46x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.03807 | 61.77 | +0.88% | 2.51x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 3 | ICP/USD | 1.48 | 47.85 | +0.00% | 4.24x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 4 | ONDO/USD | 0.15969 | 45.84 | +0.25% | 2.78x | STRONG 73/100 | HIGH 66/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.932e-06 | 43.38 | +0.18% | 1.55x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 6 | INJ/USD ⭐ | 5.286 | 38.40 | +0.34% | 1.31x | STRONG 74/100 | HIGH 60/100 | Watch |
| 7 | ENA/USD | 0.1313 | 32.40 | +0.31% | 0.06x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 8 | WLD/USD | 0.262 | 28.45 | +0.11% | 0.63x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03807 | 54.19 | +0.88% | 2.51x | 16024 | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD | 812.12 | 46.14 | +0.29% | 1.75x | 31492 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 3 | CC/USD | 0.08883 | 42.80 | +0.12% | 1.06x | 9300 | MODERATE 46/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD ⭐ | 3.933e-06 | 38.58 | +0.18% | 1.55x | 2982 | MODERATE 64/100 | HIGH 55/100 | Watch |
| 5 | INJ/USD ⭐ | 5.299 | 35.32 | +0.34% | 1.31x | 2441 | STRONG 73/100 | HIGH 60/100 | Watch |

**Same-run overlap:** NIGHT/USD, PEPE/USD, INJ/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
