# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T17:51:09.945623+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48839620526
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e49a224dba6d8a3446a2823ed5a1f549968542a0 (atomic ledger/results publication)
**Ledger generation:** 3817 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 39.93 | 107.505 | 97.494 | +10.82% | +2.20% | 0.90x | 5.0 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XLM/USD | 0.123781 | 98.221 | 83.678 | +5.53% | +1.11% | 1.90x | 8.7 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ALGO/USD | 0.1031 | 88.482 | 93.692 | +6.77% | +0.78% | 0.09x | 12.6 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | GRASS/USD | 0.323 | 86.438 | 77.887 | +6.29% | +1.16% | 1.28x | 12.4 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PIEVERSE/USD | 4.6144 | 79.816 | 64.002 | +5.31% | +0.16% | 5.19x | 13.0 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 80/100 | HIGH 66/100 | Watch | WATCH |
| 6 | TAO/USD | 147.1754 | 70.959 | 61.954 | +1.74% | +0.41% | 1.70x | 4.9 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | SUI/USD | 0.5811 | 68.126 | 66.658 | +1.91% | +0.66% | 0.82x | 3.4 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1159 | 63.926 | 67.538 | +9.75% | -1.02% | 1.15x | 17.2 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | WEAK 37/100 | EXTREME 90/100 | Do nothing | WATCH |
| 9 | BCH/USD | 190.32 | 63.884 | 66.320 | +4.73% | +0.93% | 0.29x | 6.3 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | TRUMP/USD | 0.7574 | 57.732 | 45.975 | +2.10% | +0.13% | 2.11x | 1.3 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 11 | BNB/USD | 445.53 | 52.415 | 41.862 | +1.18% | +0.41% | 1.85x | 3.8 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 12 | LINK/USD | 7.2019 | 48.204 | 54.109 | +0.40% | +0.66% | 0.08x | 7.4 | 2026-12-11T17:51:01.577559+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 97.494 | 39.93 | +2.20% | 0.90x |
| 2 | ALGO/USD | 93.692 | 0.1031 | +0.78% | 0.09x |
| 3 | XLM/USD | 83.678 | 0.123781 | +1.11% | 1.90x |
| 4 | GRASS/USD | 77.887 | 0.323 | +1.16% | 1.28x |
| 5 | PONS/USD | 67.538 | 0.1159 | -1.02% | 1.15x |
| 6 | SUI/USD | 66.658 | 0.5811 | +0.66% | 0.82x |
| 7 | BCH/USD | 66.320 | 190.32 | +0.93% | 0.29x |
| 8 | PIEVERSE/USD | 64.002 | 4.6144 | +0.16% | 5.19x |
| 9 | TAO/USD | 61.954 | 147.1754 | +0.41% | 1.70x |
| 10 | LINK/USD | 54.109 | 7.2019 | +0.66% | 0.08x |
| 11 | TRUMP/USD | 45.975 | 0.7574 | +0.13% | 2.11x |
| 12 | BNB/USD | 41.862 | 445.53 | +0.41% | 1.85x |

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

- Persisted scans: 3817; predictions: 36055; observations: 2310334.
- Matured sampled outcomes across 1/6/24/48h: 103362; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 711 (sampled only; not a success-rate estimate).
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

**Writer:** 48839620526 · **Generation:** 3817 · **Legacy run:** 48839620526
**Main quote time:** 2026-12-11T17:51:09.945623+00:00 · **Legacy report time:** 2026-12-11T17:52:00.157226+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 39.93 | 107.50 | +2.20% | 0.90x | STRONG 80/100 | HIGH 62/100 | Watch |
| 2 | XLM/USD ⭐ | 0.123781 | 98.22 | +1.11% | 1.90x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ALGO/USD | 0.1031 | 88.48 | +0.78% | 0.09x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 4 | GRASS/USD ⭐ | 0.323 | 86.44 | +1.16% | 1.28x | STRONG 83/100 | HIGH 61/100 | Watch |
| 5 | PIEVERSE/USD | 4.6144 | 79.82 | +0.16% | 5.19x | STRONG 80/100 | HIGH 66/100 | Watch |
| 6 | TAO/USD | 147.1754 | 70.96 | +0.41% | 1.70x | STRONG 80/100 | HIGH 55/100 | Consider small entry |
| 7 | SUI/USD | 0.5811 | 68.13 | +0.66% | 0.82x | MODERATE 64/100 | HIGH 62/100 | Watch |
| 8 | PONS/USD | 0.1159 | 63.93 | -1.02% | 1.15x | WEAK 37/100 | EXTREME 90/100 | Do nothing |
| 9 | BCH/USD | 190.32 | 63.88 | +0.93% | 0.29x | MODERATE 62/100 | VERY_HIGH 75/100 | Watch |
| 10 | TRUMP/USD | 0.7574 | 57.73 | +0.13% | 2.11x | STRONG 74/100 | HIGH 60/100 | Watch |
| 11 | BNB/USD | 445.53 | 52.41 | +0.41% | 1.85x | STRONG 71/100 | HIGH 60/100 | Watch |
| 12 | LINK/USD | 7.2019 | 48.20 | +0.66% | 0.08x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.12348 | 88.46 | +1.11% | 1.90x | 9472 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 2 | GRASS/USD ⭐ | 0.3237 | 80.67 | +1.16% | 1.28x | 3243 | STRONG 80/100 | HIGH 61/100 | Watch |
| 3 | TON/USD | 0.779 | 74.80 | +0.64% | 10.53x | 1869 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 4 | ENA/USD | 0.096 | 72.93 | +0.73% | 1.62x | 2641 | STRONG 71/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XLM/USD, GRASS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
