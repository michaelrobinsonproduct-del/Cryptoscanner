# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T09:49:09.171309+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52723890239
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0f5f9cb369bf97f52c46c9bc0155d9e49098257c (atomic ledger/results publication)
**Ledger generation:** 5925 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12019 | 103.024 | 89.518 | +5.76% | -0.30% | 6.24x | 11.7 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CC/USD | 0.09785 | 94.899 | 99.489 | +9.23% | -0.68% | 0.88x | 1.0 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04519 | 94.481 | 95.576 | +10.73% | -0.42% | 1.10x | 8.8 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ZEC/USD | 935.4 | 90.183 | 97.808 | +8.16% | -0.78% | 0.63x | 4.4 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.3748 | 86.299 | 82.368 | +4.18% | -0.93% | 1.86x | 3.8 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003635 | 86.042 | 93.082 | +10.92% | -0.55% | 0.57x | 8.3 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | STRK/USD | 0.06472 | 75.850 | 89.607 | +10.29% | -1.14% | 0.20x | 12.4 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | WEAK 38/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1245 | 75.365 | 78.507 | +6.59% | -0.16% | 0.77x | 8.0 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XRP/USD | 0.75449 | 74.064 | 59.150 | +0.65% | -0.02% | 10.02x | 0.8 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 10 | WLD/USD | 0.253 | 72.793 | 70.467 | +5.46% | +0.52% | 0.97x | 7.9 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 11 | DASH/USD | 31.997 | 72.034 | 85.215 | +9.57% | -1.57% | 0.47x | 8.8 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | ETH/USD | 1572.47 | 69.719 | 71.500 | +2.36% | +0.04% | 0.80x | 0.1 | 2026-12-30T09:49:01.651450+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.489 | 0.09785 | -0.68% | 0.88x |
| 2 | ZEC/USD | 97.808 | 935.4 | -0.78% | 0.63x |
| 3 | NIGHT/USD | 95.576 | 0.04519 | -0.42% | 1.10x |
| 4 | PENGU/USD | 93.082 | 0.003635 | -0.55% | 0.57x |
| 5 | STRK/USD | 89.607 | 0.06472 | -1.14% | 0.20x |
| 6 | ALGO/USD | 89.518 | 0.12019 | -0.30% | 6.24x |
| 7 | DASH/USD | 85.215 | 31.997 | -1.57% | 0.47x |
| 8 | NEAR/USD | 82.368 | 2.3748 | -0.93% | 1.86x |
| 9 | ENA/USD | 78.507 | 0.1245 | -0.16% | 0.77x |
| 10 | ETH/USD | 71.500 | 1572.47 | +0.04% | 0.80x |
| 11 | WLD/USD | 70.467 | 0.253 | +0.52% | 0.97x |
| 12 | XRP/USD | 59.150 | 0.75449 | -0.02% | 10.02x |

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

- Persisted scans: 5925; predictions: 57130; observations: 3578179.
- Matured sampled outcomes across 1/6/24/48h: 174121; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52723890239 · **Generation:** 5925 · **Legacy run:** 52723890239
**Main quote time:** 2026-12-30T09:49:09.171309+00:00 · **Legacy report time:** 2026-12-30T09:49:42.762225+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.12019 | 103.02 | -0.30% | 6.24x | STRONG 75/100 | HIGH 67/100 | Watch |
| 2 | CC/USD | 0.09785 | 94.90 | -0.68% | 0.88x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 3 | NIGHT/USD | 0.04519 | 94.48 | -0.42% | 1.10x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 4 | ZEC/USD | 935.4 | 90.18 | -0.78% | 0.63x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | NEAR/USD | 2.3748 | 86.30 | -0.93% | 1.86x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | PENGU/USD | 0.003635 | 86.04 | -0.55% | 0.57x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 7 | STRK/USD | 0.06472 | 75.85 | -1.14% | 0.20x | WEAK 38/100 | EXTREME 86/100 | Do nothing |
| 8 | ENA/USD | 0.1245 | 75.36 | -0.16% | 0.77x | WEAK 43/100 | HIGH 68/100 | Watch |
| 9 | XRP/USD | 0.75449 | 74.06 | -0.02% | 10.02x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 10 | WLD/USD | 0.253 | 72.79 | +0.52% | 0.97x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 11 | DASH/USD | 31.997 | 72.03 | -1.57% | 0.47x | WEAK 41/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | ETH/USD | 1572.47 | 69.72 | +0.04% | 0.80x | MODERATE 55/100 | HIGH 62/100 | Watch |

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
