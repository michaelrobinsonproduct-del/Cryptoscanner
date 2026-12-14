# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:03:09.306625+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49281105052
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b4a2ec9be7f1caddb1faba856ae05f05843b05e0 (atomic ledger/results publication)
**Ledger generation:** 4105 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00716 | 71.441 | 66.208 | +5.92% | -0.97% | 2.01x | 27.9 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.818 | 69.980 | 66.134 | +11.64% | -0.24% | 1.51x | 23.2 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 3 | WLFI/USD | 0.00682 | 53.758 | 61.526 | +7.23% | -0.15% | 0.30x | 29.3 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 22/100 | EXTREME 100/100 | Do nothing | WATCH |
| 4 | TAO/USD | 150.925 | 53.447 | 55.505 | +1.79% | +0.11% | 0.74x | 8.8 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.91 | 53.080 | 58.624 | +0.75% | +0.23% | 0.33x | 3.2 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ALGO/USD | 0.09452 | 52.857 | 48.932 | +1.69% | +0.00% | 1.39x | 7.4 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MOG/USD | 6.009e-08 | 49.638 | 61.824 | +8.82% | -1.81% | 0.69x | 31.6 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 20/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | TIA/USD | 0.2419 | 44.916 | 47.855 | +2.80% | -0.12% | 0.77x | 8.3 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | UNI/USD | 3.9962 | 40.239 | 44.242 | +1.02% | +0.13% | 0.54x | 3.5 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | CC/USD | 0.07185 | 39.127 | 46.127 | +2.45% | +0.20% | 0.20x | 8.4 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | TRX/USD | 0.278135 | 34.340 | 40.045 | +0.70% | +0.00% | 0.43x | 0.0 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.04736 | 30.247 | 31.564 | +0.32% | -0.21% | 0.97x | 6.3 | 2026-12-14T12:03:00.809125+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 66.208 | 0.00716 | -0.97% | 2.01x |
| 2 | TRUMP/USD | 66.134 | 0.818 | -0.24% | 1.51x |
| 3 | MOG/USD | 61.824 | 6.009e-08 | -1.81% | 0.69x |
| 4 | WLFI/USD | 61.526 | 0.00682 | -0.15% | 0.30x |
| 5 | HYPE/USD | 58.624 | 61.91 | +0.23% | 0.33x |
| 6 | TAO/USD | 55.505 | 150.925 | +0.11% | 0.74x |
| 7 | ALGO/USD | 48.932 | 0.09452 | +0.00% | 1.39x |
| 8 | TIA/USD | 47.855 | 0.2419 | -0.12% | 0.77x |
| 9 | CC/USD | 46.127 | 0.07185 | +0.20% | 0.20x |
| 10 | UNI/USD | 44.242 | 3.9962 | +0.13% | 0.54x |
| 11 | TRX/USD | 40.045 | 0.278135 | +0.00% | 0.43x |
| 12 | HBAR/USD | 31.564 | 0.04736 | -0.21% | 0.97x |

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

- Persisted scans: 4105; predictions: 39433; observations: 2483566.
- Matured sampled outcomes across 1/6/24/48h: 117013; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49281105052 · **Generation:** 4105 · **Legacy run:** 49281105052
**Main quote time:** 2026-12-14T12:03:09.306625+00:00 · **Legacy report time:** 2026-12-14T12:03:51.105953+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00716 | 71.44 | -0.97% | 2.01x | MODERATE 56/100 | VERY_HIGH 73/100 | Watch |
| 2 | TRUMP/USD | 0.818 | 69.98 | -0.24% | 1.51x | MODERATE 45/100 | VERY_HIGH 78/100 | Watch |
| 3 | WLFI/USD | 0.00682 | 53.76 | -0.15% | 0.30x | WEAK 22/100 | EXTREME 100/100 | Do nothing |
| 4 | TAO/USD | 150.925 | 53.45 | +0.11% | 0.74x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | HYPE/USD | 61.91 | 53.08 | +0.23% | 0.33x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | ALGO/USD | 0.09452 | 52.86 | +0.00% | 1.39x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 7 | MOG/USD | 6.009e-08 | 49.64 | -1.81% | 0.69x | WEAK 20/100 | EXTREME 97/100 | Do nothing |
| 8 | TIA/USD | 0.2419 | 44.92 | -0.12% | 0.77x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | UNI/USD | 3.9962 | 40.24 | +0.13% | 0.54x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | CC/USD | 0.07185 | 39.13 | +0.20% | 0.20x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |
| 11 | TRX/USD | 0.278135 | 34.34 | +0.00% | 0.43x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.04736 | 30.25 | -0.21% | 0.97x | WEAK 20/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD | 0.08143 | 66.34 | +1.04% | 3.44x | 1425 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
