# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:32:45.644626+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52780211715
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4eb383bdff3d25212d7616c9da3540cbc76f57db (atomic ledger/results publication)
**Ledger generation:** 5957 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4403 | 107.616 | 96.517 | +7.05% | -0.27% | 2.24x | 7.0 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04272 | 98.104 | 86.591 | +4.68% | +0.14% | 2.08x | 2.3 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ZEC/USD | 958.07 | 95.591 | 97.285 | +10.78% | -0.22% | 0.94x | 5.4 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 4 | UNI/USD | 4.7792 | 90.967 | 90.265 | +5.90% | +0.46% | 0.84x | 7.7 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 5 | CC/USD | 0.09565 | 90.843 | 87.811 | +6.78% | +0.46% | 1.07x | 23.0 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.00352 | 88.025 | 89.365 | +7.42% | +0.37% | 0.68x | 8.5 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ALGO/USD | 0.11834 | 78.576 | 78.459 | +4.14% | -0.45% | 1.23x | 11.0 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ETH/USD | 1581.92 | 76.617 | 74.921 | +2.98% | -0.01% | 1.17x | 1.8 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1251 | 73.287 | 75.829 | +7.11% | +0.00% | 0.75x | 16.0 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LIGHTER/USD | 2.31 | 71.560 | 75.920 | +5.05% | +0.70% | 0.22x | 8.7 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XPL/USD | 0.0256 | 69.777 | 74.482 | +8.20% | +0.08% | 0.49x | 3.9 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 12 | OP/USD | 0.06533 | 67.174 | 74.508 | +6.82% | -0.81% | 0.67x | 6.1 | 2026-12-30T15:32:36.653888+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.285 | 958.07 | -0.22% | 0.94x |
| 2 | NEAR/USD | 96.517 | 2.4403 | -0.27% | 2.24x |
| 3 | UNI/USD | 90.265 | 4.7792 | +0.46% | 0.84x |
| 4 | PENGU/USD | 89.365 | 0.00352 | +0.37% | 0.68x |
| 5 | CC/USD | 87.811 | 0.09565 | +0.46% | 1.07x |
| 6 | NIGHT/USD | 86.591 | 0.04272 | +0.14% | 2.08x |
| 7 | ALGO/USD | 78.459 | 0.11834 | -0.45% | 1.23x |
| 8 | LIGHTER/USD | 75.920 | 2.31 | +0.70% | 0.22x |
| 9 | ENA/USD | 75.829 | 0.1251 | +0.00% | 0.75x |
| 10 | ETH/USD | 74.921 | 1581.92 | -0.01% | 1.17x |
| 11 | OP/USD | 74.508 | 0.06533 | -0.81% | 0.67x |
| 12 | XPL/USD | 74.482 | 0.0256 | +0.08% | 0.49x |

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

- Persisted scans: 5957; predictions: 57514; observations: 3597517.
- Matured sampled outcomes across 1/6/24/48h: 175395; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 1; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52780211715 · **Generation:** 5957 · **Legacy run:** 52780211715
**Main quote time:** 2026-12-30T15:32:45.644626+00:00 · **Legacy report time:** 2026-12-30T15:33:21.857275+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.4403 | 107.62 | -0.27% | 2.24x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD ⭐ | 0.04272 | 98.10 | +0.14% | 2.08x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | ZEC/USD | 958.07 | 95.59 | -0.22% | 0.94x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 4 | UNI/USD | 4.7792 | 90.97 | +0.46% | 0.84x | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | CC/USD ⭐ | 0.09565 | 90.84 | +0.46% | 1.07x | STRONG 80/100 | VERY_HIGH 74/100 | Watch |
| 6 | PENGU/USD | 0.00352 | 88.03 | +0.37% | 0.68x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 7 | ALGO/USD | 0.11834 | 78.58 | -0.45% | 1.23x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 8 | ETH/USD | 1581.92 | 76.62 | -0.01% | 1.17x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 9 | ENA/USD | 0.1251 | 73.29 | +0.00% | 0.75x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 10 | LIGHTER/USD | 2.31 | 71.56 | +0.70% | 0.22x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 11 | XPL/USD | 0.0256 | 69.78 | +0.08% | 0.49x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 12 | OP/USD | 0.06533 | 67.17 | -0.81% | 0.67x | WEAK 39/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04274 | 100.00 | +0.14% | 2.08x | 33760 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.0954 | 88.66 | +0.46% | 1.07x | 17687 | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | MON/USD | 0.00951 | 81.58 | +0.95% | 2.19x | 4181 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** NIGHT/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
