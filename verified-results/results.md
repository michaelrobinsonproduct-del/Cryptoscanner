# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T21:05:36.117961+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48874522183
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 456f44c1a30a8fb10faf45caaac741122f0f4158 (atomic ledger/results publication)
**Ledger generation:** 3831 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 600; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 38.69 | 95.177 | 98.708 | +7.38% | +0.36% | 0.47x | 2.6 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XLM/USD | 0.122911 | 86.867 | 83.927 | +4.79% | +0.21% | 1.19x | 4.5 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | STRONG 78/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10062 | 74.939 | 80.454 | +4.20% | +0.69% | 0.10x | 8.0 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SENT/USD | 0.025707 | 73.512 | 74.730 | +10.76% | +0.58% | 0.59x | 2.7 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5494 | 73.247 | 72.203 | +5.69% | +0.34% | 0.93x | 6.5 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1168 | 68.592 | 71.795 | +10.61% | -0.26% | 0.81x | 8.6 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | GRASS/USD | 0.3237 | 64.086 | 77.937 | +6.52% | -0.86% | 0.04x | 12.3 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | BCH/USD | 189.15 | 58.605 | 63.340 | +4.08% | +0.38% | 0.34x | 4.8 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 443.37 | 56.614 | 40.891 | +0.69% | +0.14% | 3.28x | 1.1 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 10 | XAUT/USD | 3698.6 | 56.058 | 41.139 | +1.13% | -0.02% | 2.86x | 0.5 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5736 | 55.996 | 58.279 | +0.60% | -0.07% | 0.81x | 1.7 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | PAXG/USD | 3696.49 | 51.140 | 50.514 | +1.31% | -0.05% | 1.09x | 0.0 | 2026-12-11T21:05:27.366480+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 98.708 | 38.69 | +0.36% | 0.47x |
| 2 | XLM/USD | 83.927 | 0.122911 | +0.21% | 1.19x |
| 3 | ALGO/USD | 80.454 | 0.10062 | +0.69% | 0.10x |
| 4 | GRASS/USD | 77.937 | 0.3237 | -0.86% | 0.04x |
| 5 | SENT/USD | 74.730 | 0.025707 | +0.58% | 0.59x |
| 6 | PEARL/USD | 72.203 | 1.5494 | +0.34% | 0.93x |
| 7 | PONS/USD | 71.795 | 0.1168 | -0.26% | 0.81x |
| 8 | BCH/USD | 63.340 | 189.15 | +0.38% | 0.34x |
| 9 | SUI/USD | 58.279 | 0.5736 | -0.07% | 0.81x |
| 10 | PAXG/USD | 50.514 | 3696.49 | -0.05% | 1.09x |
| 11 | XAUT/USD | 41.139 | 3698.6 | -0.02% | 2.86x |
| 12 | BNB/USD | 40.891 | 443.37 | +0.14% | 3.28x |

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

- Persisted scans: 3831; predictions: 36223; observations: 2318726.
- Matured sampled outcomes across 1/6/24/48h: 104107; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 740 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48874522183 · **Generation:** 3831 · **Legacy run:** 48874522183
**Main quote time:** 2026-12-11T21:05:36.117961+00:00 · **Legacy report time:** 2026-12-11T21:06:19.967769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD | 38.69 | 95.18 | +0.36% | 0.47x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 2 | XLM/USD ⭐ | 0.122911 | 86.87 | +0.21% | 1.19x | STRONG 88/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.10062 | 74.94 | +0.69% | 0.10x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 4 | SENT/USD | 0.025707 | 73.51 | +0.58% | 0.59x | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 5 | PEARL/USD | 1.5494 | 73.25 | +0.34% | 0.93x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 6 | PONS/USD | 0.1168 | 68.59 | -0.26% | 0.81x | WEAK 39/100 | VERY_HIGH 80/100 | Watch |
| 7 | GRASS/USD | 0.3237 | 64.09 | -0.86% | 0.04x | WEAK 32/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | BCH/USD | 189.15 | 58.60 | +0.38% | 0.34x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 443.37 | 56.61 | +0.14% | 3.28x | STRONG 73/100 | HIGH 60/100 | Watch |
| 10 | XAUT/USD | 3698.6 | 56.06 | -0.02% | 2.86x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 11 | SUI/USD | 0.5736 | 56.00 | -0.07% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | PAXG/USD | 3696.49 | 51.14 | -0.05% | 1.09x | WEAK 36/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD ⭐ | 0.123194 | 86.73 | +0.21% | 1.19x | 10681 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XLM/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
