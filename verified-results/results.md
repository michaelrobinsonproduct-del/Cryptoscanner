# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T09:29:39.003720+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52720695216
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b075f7c5d0f82e4ac8a16fbf36415dc643a39dda (atomic ledger/results publication)
**Ledger generation:** 5923 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 10s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.12052 | 111.370 | 92.398 | +6.05% | +0.79% | 6.39x | 10.0 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PENGU/USD | 0.00363 | 96.588 | 92.897 | +10.77% | +0.81% | 0.97x | 8.3 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | CC/USD | 0.0982 | 93.654 | 95.926 | +9.62% | +0.18% | 0.68x | 8.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.3987 | 92.637 | 89.312 | +5.23% | +0.29% | 1.19x | 4.6 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 81/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1244 | 90.667 | 74.459 | +6.51% | +0.24% | 2.53x | 16.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 95/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | NIGHT/USD | 0.04515 | 90.009 | 94.324 | +10.63% | -0.20% | 0.67x | 11.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | ZEC/USD | 944 | 89.554 | 97.723 | +9.15% | -0.78% | 0.57x | 4.6 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | STRK/USD | 0.06561 | 87.908 | 93.135 | +11.81% | +0.29% | 0.33x | 6.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ETH/USD | 1572.92 | 85.470 | 71.705 | +2.39% | -0.25% | 4.80x | 0.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 10 | XBT/USD | 48668.2 | 77.883 | 64.394 | +1.34% | -0.30% | 2.86x | 0.0 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5389 | 75.733 | 61.659 | +3.97% | -0.19% | 6.62x | 1.9 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 68/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XRP/USD | 0.75553 | 74.032 | 60.453 | +0.79% | -0.28% | 6.52x | 0.1 | 2026-12-30T09:29:29.447518+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.723 | 944 | -0.78% | 0.57x |
| 2 | CC/USD | 95.926 | 0.0982 | +0.18% | 0.68x |
| 3 | NIGHT/USD | 94.324 | 0.04515 | -0.20% | 0.67x |
| 4 | STRK/USD | 93.135 | 0.06561 | +0.29% | 0.33x |
| 5 | PENGU/USD | 92.897 | 0.00363 | +0.81% | 0.97x |
| 6 | ALGO/USD | 92.398 | 0.12052 | +0.79% | 6.39x |
| 7 | NEAR/USD | 89.312 | 2.3987 | +0.29% | 1.19x |
| 8 | ENA/USD | 74.459 | 0.1244 | +0.24% | 2.53x |
| 9 | ETH/USD | 71.705 | 1572.92 | -0.25% | 4.80x |
| 10 | XBT/USD | 64.394 | 48668.2 | -0.30% | 2.86x |
| 11 | DOT/USD | 61.659 | 0.5389 | -0.19% | 6.62x |
| 12 | XRP/USD | 60.453 | 0.75553 | -0.28% | 6.52x |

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

- Persisted scans: 5923; predictions: 57106; observations: 3576971.
- Matured sampled outcomes across 1/6/24/48h: 174059; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1170 (sampled only; not a success-rate estimate).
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

**Writer:** 52720695216 · **Generation:** 5923 · **Legacy run:** 52720695216
**Main quote time:** 2026-12-30T09:29:39.003720+00:00 · **Legacy report time:** 2026-12-30T09:30:18.848021+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.12052 | 111.37 | +0.79% | 6.39x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PENGU/USD ⭐ | 0.00363 | 96.59 | +0.81% | 0.97x | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | CC/USD | 0.0982 | 93.65 | +0.18% | 0.68x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.3987 | 92.64 | +0.29% | 1.19x | STRONG 91/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1244 | 90.67 | +0.24% | 2.53x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 6 | NIGHT/USD | 0.04515 | 90.01 | -0.20% | 0.67x | MODERATE 45/100 | VERY_HIGH 82/100 | Watch |
| 7 | ZEC/USD | 944 | 89.55 | -0.78% | 0.57x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 8 | STRK/USD | 0.06561 | 87.91 | +0.29% | 0.33x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 9 | ETH/USD ⭐ | 1572.92 | 85.47 | -0.25% | 4.80x | STRONG 83/100 | HIGH 61/100 | Watch |
| 10 | XBT/USD | 48668.2 | 77.88 | -0.30% | 2.86x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 11 | DOT/USD | 0.5389 | 75.73 | -0.19% | 6.62x | MODERATE 68/100 | HIGH 66/100 | Watch |
| 12 | XRP/USD | 0.75553 | 74.03 | -0.28% | 6.52x | MODERATE 67/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.397 | 96.21 | +0.32% | 1.90x | 19078 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.12045 | 93.70 | +0.23% | 6.42x | 13012 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1573.6 | 89.57 | +0.16% | 7.34x | 38716 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | PENGU/USD ⭐ | 0.00363 | 87.52 | +0.86% | 1.43x | 12323 | STRONG 99/100 | HIGH 55/100 | Watch |
| 5 | TIA/USD | 0.248 | 85.48 | +0.16% | 2.85x | 2690 | STRONG 88/100 | HIGH 67/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1244 | 77.80 | +0.32% | 1.58x | 3549 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 7 | WLD/USD | 0.2515 | 75.90 | +0.44% | 1.23x | 3088 | MODERATE 68/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD, PENGU/USD, NEAR/USD, ENA/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
