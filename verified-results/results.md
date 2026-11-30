# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T23:51:46.693359+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46540004641
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 76309a325a4e690dd358d532edf3133c89a71970 (atomic ledger/results publication)
**Ledger generation:** 2510 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.1231 | 91.125 | 92.644 | +5.72% | +1.02% | 0.34x | 4.8 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.002815 | 90.750 | 83.685 | +5.75% | +1.37% | 1.02x | 3.6 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XDG/USD | 0.059347 | 80.921 | 77.760 | +3.32% | +0.31% | 1.16x | 1.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 4 | XLM/USD | 0.12453 | 79.764 | 66.463 | +2.06% | +0.25% | 2.21x | 1.5 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | LINK/USD | 9.24085 | 77.010 | 60.683 | +1.03% | +0.27% | 2.65x | 3.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | HYPE/USD | 67.8 | 75.415 | 73.925 | +2.91% | +0.12% | 1.09x | 3.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ETH/USD | 1664.49 | 74.754 | 59.180 | +0.60% | +0.11% | 8.18x | 0.1 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 8 | TRUMP/USD | 0.7492 | 72.769 | 71.000 | +5.67% | -0.41% | 1.38x | 8.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | MODERATE 56/100 | HIGH 66/100 | Watch | WATCH |
| 9 | SKY/USD | 0.0499 | 69.097 | 76.488 | +6.51% | +0.30% | 0.11x | 10.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6707 | 68.125 | 69.631 | +2.30% | +0.46% | 0.62x | 3.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DRV/USD | 0.41049 | 67.416 | 74.694 | +10.61% | +0.04% | 0.25x | 13.4 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 12 | SPACE/USD | 0.005998 | 64.728 | 71.954 | +10.83% | -0.05% | 0.30x | 10.0 | 2026-11-30T23:51:38.655443+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 92.644 | 3.1231 | +1.02% | 0.34x |
| 2 | PUMP/USD | 83.685 | 0.002815 | +1.37% | 1.02x |
| 3 | XDG/USD | 77.760 | 0.059347 | +0.31% | 1.16x |
| 4 | SKY/USD | 76.488 | 0.0499 | +0.30% | 0.11x |
| 5 | DRV/USD | 74.694 | 0.41049 | +0.04% | 0.25x |
| 6 | HYPE/USD | 73.925 | 67.8 | +0.12% | 1.09x |
| 7 | SPACE/USD | 71.954 | 0.005998 | -0.05% | 0.30x |
| 8 | TRUMP/USD | 71.000 | 0.7492 | -0.41% | 1.38x |
| 9 | SUI/USD | 69.631 | 0.6707 | +0.46% | 0.62x |
| 10 | XLM/USD | 66.463 | 0.12453 | +0.25% | 2.21x |
| 11 | LINK/USD | 60.683 | 9.24085 | +0.27% | 2.65x |
| 12 | ETH/USD | 59.180 | 1664.49 | +0.11% | 8.18x |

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

- Persisted scans: 2510; predictions: 22416; observations: 1521048.
- Matured sampled outcomes across 1/6/24/48h: 58621; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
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

**Writer:** 46540004641 · **Generation:** 2510 · **Legacy run:** 46540004641
**Main quote time:** 2026-11-30T23:51:46.693359+00:00 · **Legacy report time:** 2026-11-30T23:52:53.163381+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.1231 | 91.13 | +1.02% | 0.34x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | PUMP/USD ⭐ | 0.002815 | 90.75 | +1.37% | 1.02x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | XDG/USD ⭐ | 0.059347 | 80.92 | +0.31% | 1.16x | STRONG 85/100 | HIGH 62/100 | Watch |
| 4 | XLM/USD | 0.12453 | 79.76 | +0.25% | 2.21x | STRONG 95/100 | HIGH 55/100 | Consider small entry |
| 5 | LINK/USD | 9.24085 | 77.01 | +0.27% | 2.65x | STRONG 94/100 | HIGH 55/100 | Consider small entry |
| 6 | HYPE/USD ⭐ | 67.8 | 75.42 | +0.12% | 1.09x | STRONG 73/100 | HIGH 62/100 | Watch |
| 7 | ETH/USD | 1664.49 | 74.75 | +0.11% | 8.18x | STRONG 82/100 | HIGH 55/100 | Watch |
| 8 | TRUMP/USD | 0.7492 | 72.77 | -0.41% | 1.38x | MODERATE 56/100 | HIGH 66/100 | Watch |
| 9 | SKY/USD | 0.0499 | 69.10 | +0.30% | 0.11x | MODERATE 60/100 | VERY_HIGH 81/100 | Watch |
| 10 | SUI/USD | 0.6707 | 68.13 | +0.46% | 0.62x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 11 | DRV/USD | 0.41049 | 67.42 | +0.04% | 0.25x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 12 | SPACE/USD | 0.005998 | 64.73 | -0.05% | 0.30x | WEAK 32/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD | 0.6603 | 92.31 | +0.30% | 2.76x | 9148 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | XDG/USD ⭐ | 0.0592641 | 91.61 | +0.31% | 1.16x | 7642 | STRONG 91/100 | HIGH 62/100 | Watch |
| 3 | QNT/USD | 139.96 | 85.65 | +0.39% | 2.98x | 5893 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 4 | PUMP/USD ⭐ | 0.002808 | 83.31 | +1.37% | 1.02x | 4653 | STRONG 82/100 | HIGH 68/100 | Watch |
| 5 | HYPE/USD ⭐ | 67.69 | 82.73 | +0.12% | 1.09x | 21386 | STRONG 76/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PUMP/USD, XDG/USD, HYPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
