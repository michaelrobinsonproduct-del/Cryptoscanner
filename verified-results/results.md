# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T07:20:33.234688+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49486210265
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f57b78120f5a1d43ad0ab5943954349d5d2ddb97 (atomic ledger/results publication)
**Ledger generation:** 4221 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 115.41 | 86.273 | 66.814 | +3.80% | +0.89% | 3.22x | 7.0 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00775 | 84.839 | 80.266 | +6.60% | -0.39% | 1.65x | 12.9 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04249 | 81.245 | 68.900 | +10.59% | +2.41% | 1.03x | 16.5 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04277 | 55.794 | 39.548 | +1.04% | +2.89% | 1.18x | 21.0 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | INJ/USD | 4.727 | 53.441 | 53.552 | +2.25% | +0.72% | 0.63x | 6.4 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09274 | 52.532 | 54.082 | +1.91% | -0.28% | 0.98x | 10.8 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 7 | DOT/USD | 0.5448 | 48.057 | 38.255 | +0.67% | +0.66% | 1.65x | 1.8 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 8 | FET/USD | 0.0828 | 44.647 | 30.250 | +1.10% | -0.12% | 6.14x | 24.2 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 9 | XAUT/USD | 3686.8 | 40.912 | 40.538 | +1.09% | +0.20% | 0.94x | 0.3 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.08179 | 39.966 | 29.869 | +0.58% | -0.98% | 2.93x | 13.4 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | ENA/USD | 0.1002 | 38.516 | 43.522 | +0.70% | +0.10% | 0.45x | 10.0 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | CC/USD | 0.07062 | 35.789 | 39.614 | +0.96% | +0.86% | 0.19x | 8.5 | 2026-12-15T07:20:27.057852+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 80.266 | 0.00775 | -0.39% | 1.65x |
| 2 | SAPIEN/USD | 68.900 | 0.04249 | +2.41% | 1.03x |
| 3 | QNT/USD | 66.814 | 115.41 | +0.89% | 3.22x |
| 4 | ALGO/USD | 54.082 | 0.09274 | -0.28% | 0.98x |
| 5 | INJ/USD | 53.552 | 4.727 | +0.72% | 0.63x |
| 6 | ENA/USD | 43.522 | 0.1002 | +0.10% | 0.45x |
| 7 | XAUT/USD | 40.538 | 3686.8 | +0.20% | 0.94x |
| 8 | CC/USD | 39.614 | 0.07062 | +0.86% | 0.19x |
| 9 | STRK/USD | 39.548 | 0.04277 | +2.89% | 1.18x |
| 10 | DOT/USD | 38.255 | 0.5448 | +0.66% | 1.65x |
| 11 | FET/USD | 30.250 | 0.0828 | -0.12% | 6.14x |
| 12 | TRUST/USD | 29.869 | 0.08179 | -0.98% | 2.93x |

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

- Persisted scans: 4221; predictions: 40570; observations: 2553388.
- Matured sampled outcomes across 1/6/24/48h: 121147; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49486210265 · **Generation:** 4221 · **Legacy run:** 49486210265
**Main quote time:** 2026-12-15T07:20:33.234688+00:00 · **Legacy report time:** 2026-12-15T07:20:57.121408+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 115.41 | 86.27 | +0.89% | 3.22x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | MON/USD | 0.00775 | 84.84 | -0.39% | 1.65x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 3 | SAPIEN/USD ⭐ | 0.04249 | 81.24 | +2.41% | 1.03x | STRONG 81/100 | VERY_HIGH 73/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04277 | 55.79 | +2.89% | 1.18x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 5 | INJ/USD | 4.727 | 53.44 | +0.72% | 0.63x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.09274 | 52.53 | -0.28% | 0.98x | WEAK 26/100 | VERY_HIGH 74/100 | Do nothing |
| 7 | DOT/USD | 0.5448 | 48.06 | +0.66% | 1.65x | MODERATE 69/100 | HIGH 60/100 | Watch |
| 8 | FET/USD | 0.0828 | 44.65 | -0.12% | 6.14x | WEAK 42/100 | VERY_HIGH 78/100 | Watch |
| 9 | XAUT/USD | 3686.8 | 40.91 | +0.20% | 0.94x | WEAK 40/100 | HIGH 67/100 | Watch |
| 10 | TRUST/USD | 0.08179 | 39.97 | -0.98% | 2.93x | MODERATE 45/100 | VERY_HIGH 72/100 | Watch |
| 11 | ENA/USD | 0.1002 | 38.52 | +0.10% | 0.45x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 12 | CC/USD | 0.07062 | 35.79 | +0.86% | 0.19x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD ⭐ | 115.41 | 86.45 | +0.89% | 3.22x | 6161 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SAPIEN/USD ⭐ | 0.04249 | 78.63 | +2.41% | 1.03x | 5772 | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04277 | 50.86 | +2.89% | 1.18x | 6785 | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** QNT/USD, SAPIEN/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
