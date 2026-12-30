# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T17:55:37.598083+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52806339650
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b009e264d4a27e721b447c38253eb0c82b569006 (atomic ledger/results publication)
**Ledger generation:** 5968 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09565 | 95.312 | 98.430 | +6.78% | +0.28% | 0.55x | 3.1 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003486 | 94.821 | 89.625 | +6.38% | +0.11% | 1.46x | 2.9 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.4296 | 94.293 | 97.325 | +6.58% | -0.39% | 0.89x | 5.4 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04229 | 94.086 | 79.204 | +3.63% | -0.02% | 10.33x | 2.4 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 945.11 | 92.218 | 96.983 | +9.28% | -0.34% | 0.69x | 6.0 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | UNI/USD | 4.7107 | 88.084 | 84.162 | +4.38% | -0.64% | 1.71x | 3.0 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11967 | 87.332 | 88.380 | +5.31% | -0.59% | 1.19x | 7.5 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 54/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ETH/USD | 1558.61 | 77.981 | 65.184 | +1.46% | -0.44% | 2.97x | 0.1 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XBT/USD | 48407.9 | 63.175 | 60.600 | +0.80% | -0.33% | 1.42x | 0.0 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1232 | 60.418 | 69.400 | +5.48% | -0.24% | 0.22x | 16.3 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | HYPE/USD | 64.98 | 59.039 | 56.392 | +0.31% | -0.41% | 1.47x | 1.5 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 12 | RENDER/USD | 0.983 | 42.535 | 28.549 | +0.31% | -0.20% | 4.06x | 10.2 | 2026-12-30T17:55:30.337084+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.430 | 0.09565 | +0.28% | 0.55x |
| 2 | NEAR/USD | 97.325 | 2.4296 | -0.39% | 0.89x |
| 3 | ZEC/USD | 96.983 | 945.11 | -0.34% | 0.69x |
| 4 | PENGU/USD | 89.625 | 0.003486 | +0.11% | 1.46x |
| 5 | ALGO/USD | 88.380 | 0.11967 | -0.59% | 1.19x |
| 6 | UNI/USD | 84.162 | 4.7107 | -0.64% | 1.71x |
| 7 | NIGHT/USD | 79.204 | 0.04229 | -0.02% | 10.33x |
| 8 | ENA/USD | 69.400 | 0.1232 | -0.24% | 0.22x |
| 9 | ETH/USD | 65.184 | 1558.61 | -0.44% | 2.97x |
| 10 | XBT/USD | 60.600 | 48407.9 | -0.33% | 1.42x |
| 11 | HYPE/USD | 56.392 | 64.98 | -0.41% | 1.47x |
| 12 | RENDER/USD | 28.549 | 0.983 | -0.20% | 4.06x |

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

- Persisted scans: 5968; predictions: 57646; observations: 3604165.
- Matured sampled outcomes across 1/6/24/48h: 175985; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1172 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52806339650 · **Generation:** 5968 · **Legacy run:** 52806339650
**Main quote time:** 2026-12-30T17:55:37.598083+00:00 · **Legacy report time:** 2026-12-30T17:56:23.322572+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09565 | 95.31 | +0.28% | 0.55x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003486 | 94.82 | +0.11% | 1.46x | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | NEAR/USD | 2.4296 | 94.29 | -0.39% | 0.89x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | NIGHT/USD | 0.04229 | 94.09 | -0.02% | 10.33x | STRONG 77/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 945.11 | 92.22 | -0.34% | 0.69x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 6 | UNI/USD | 4.7107 | 88.08 | -0.64% | 1.71x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 7 | ALGO/USD | 0.11967 | 87.33 | -0.59% | 1.19x | MODERATE 54/100 | HIGH 68/100 | Watch |
| 8 | ETH/USD | 1558.61 | 77.98 | -0.44% | 2.97x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 9 | XBT/USD | 48407.9 | 63.17 | -0.33% | 1.42x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 10 | ENA/USD | 0.1232 | 60.42 | -0.24% | 0.22x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | HYPE/USD | 64.98 | 59.04 | -0.41% | 1.47x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 12 | RENDER/USD | 0.983 | 42.54 | -0.20% | 4.06x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003483 | 82.03 | +0.11% | 1.46x | 9489 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
