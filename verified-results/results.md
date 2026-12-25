# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T22:45:51.065586+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51858772854
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 003121c30dbbfa2c4709012e28c4d6331d060f41 (atomic ledger/results publication)
**Ledger generation:** 5418 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XMR/USD | 414.35 | 94.013 | 95.649 | +7.86% | +0.39% | 0.64x | 8.7 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | CC/USD | 0.08788 | 89.500 | 82.820 | +6.52% | +1.26% | 1.04x | 2.3 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70712 | 74.331 | 75.841 | +7.43% | +0.09% | 0.81x | 24.9 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | CAP/USD | 0.106137 | 73.812 | 75.324 | +10.73% | -0.05% | 0.87x | 15.4 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5862 | 69.338 | 53.655 | +0.50% | +0.14% | 6.14x | 1.7 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03765 | 67.450 | 62.880 | +3.69% | -0.08% | 1.50x | 2.7 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 7 | USELESS/USD | 0.12886 | 64.833 | 68.803 | +8.67% | -1.06% | 1.13x | 23.3 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | WEAK 32/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.81633 | 63.843 | 59.414 | +0.73% | -0.04% | 1.46x | 1.3 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ETH/USD | 1586.53 | 63.459 | 65.489 | +1.67% | +0.12% | 0.73x | 2.5 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XBT/USD | 49798.9 | 57.175 | 63.756 | +1.25% | +0.13% | 0.28x | 0.0 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ZEC/USD | 814.83 | 52.559 | 57.822 | +0.82% | -0.12% | 0.53x | 5.9 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AAVE/USD | 95.25 | 50.758 | 42.340 | +0.98% | -0.01% | 1.85x | 5.3 | 2026-12-25T22:45:44.326439+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 95.649 | 414.35 | +0.39% | 0.64x |
| 2 | CC/USD | 82.820 | 0.08788 | +1.26% | 1.04x |
| 3 | DGAI/USD | 75.841 | 0.70712 | +0.09% | 0.81x |
| 4 | CAP/USD | 75.324 | 0.106137 | -0.05% | 0.87x |
| 5 | USELESS/USD | 68.803 | 0.12886 | -1.06% | 1.13x |
| 6 | ETH/USD | 65.489 | 1586.53 | +0.12% | 0.73x |
| 7 | XBT/USD | 63.756 | 49798.9 | +0.13% | 0.28x |
| 8 | NIGHT/USD | 62.880 | 0.03765 | -0.08% | 1.50x |
| 9 | XRP/USD | 59.414 | 0.81633 | -0.04% | 1.46x |
| 10 | ZEC/USD | 57.822 | 814.83 | -0.12% | 0.53x |
| 11 | SUI/USD | 53.655 | 0.5862 | +0.14% | 6.14x |
| 12 | AAVE/USD | 42.340 | 95.25 | -0.01% | 1.85x |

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

- Persisted scans: 5418; predictions: 52687; observations: 3271864.
- Matured sampled outcomes across 1/6/24/48h: 157336; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51858772854 · **Generation:** 5418 · **Legacy run:** 51858772854
**Main quote time:** 2026-12-25T22:45:51.065586+00:00 · **Legacy report time:** 2026-12-25T22:46:16.006789+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 414.35 | 94.01 | +0.39% | 0.64x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | CC/USD ⭐ | 0.08788 | 89.50 | +1.26% | 1.04x | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | DGAI/USD | 0.70712 | 74.33 | +0.09% | 0.81x | MODERATE 47/100 | VERY_HIGH 74/100 | Watch |
| 4 | CAP/USD | 0.106137 | 73.81 | -0.05% | 0.87x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 5 | SUI/USD | 0.5862 | 69.34 | +0.14% | 6.14x | STRONG 80/100 | HIGH 55/100 | Watch |
| 6 | NIGHT/USD | 0.03765 | 67.45 | -0.08% | 1.50x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 7 | USELESS/USD | 0.12886 | 64.83 | -1.06% | 1.13x | WEAK 32/100 | EXTREME 89/100 | Do nothing |
| 8 | XRP/USD | 0.81633 | 63.84 | -0.04% | 1.46x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | ETH/USD | 1586.53 | 63.46 | +0.12% | 0.73x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | XBT/USD | 49798.9 | 57.18 | +0.13% | 0.28x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 11 | ZEC/USD | 814.83 | 52.56 | -0.12% | 0.53x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AAVE/USD | 95.25 | 50.76 | -0.01% | 1.85x | MODERATE 45/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.08789 | 92.03 | +1.26% | 1.04x | 8649 | STRONG 91/100 | HIGH 62/100 | Watch |

**Same-run overlap:** CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
