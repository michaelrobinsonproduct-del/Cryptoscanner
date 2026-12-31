# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T07:56:04.071203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52926343144
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** aa9f8a57c3711bc1465c6c3f4dc87098cd4de4c7 (atomic ledger/results publication)
**Ledger generation:** 6030 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 1053.03 | 111.545 | 97.673 | +8.18% | +1.06% | 1.86x | 4.7 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | CC/USD | 0.10584 | 104.633 | 95.747 | +8.74% | +1.64% | 1.07x | 8.5 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.91 | 88.252 | 93.135 | +5.65% | -0.19% | 0.60x | 2.9 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | DASH/USD | 36.272 | 86.418 | 92.117 | +6.01% | +0.07% | 0.39x | 9.9 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | STRK/USD | 0.08136 | 85.801 | 91.992 | +10.56% | -0.88% | 0.82x | 16.0 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.6378 | 85.525 | 78.978 | +3.48% | -0.19% | 1.75x | 0.8 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ATOM/USD | 0.9911 | 75.861 | 73.013 | +8.22% | +0.97% | 0.80x | 7.1 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | ETH/USD | 1644.26 | 71.378 | 76.787 | +3.12% | -0.04% | 0.48x | 0.1 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | LTC/USD | 41.53 | 70.647 | 77.675 | +3.41% | -0.02% | 0.31x | 2.4 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | XDG/USD | 0.048173 | 67.425 | 70.710 | +2.43% | +0.13% | 0.61x | 0.0 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5705 | 67.298 | 73.155 | +2.72% | +0.12% | 0.35x | 1.8 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XBT/USD | 51197.7 | 66.852 | 72.511 | +2.50% | +0.01% | 0.43x | 0.0 | 2026-12-31T07:55:57.753190+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.673 | 1053.03 | +1.06% | 1.86x |
| 2 | CC/USD | 95.747 | 0.10584 | +1.64% | 1.07x |
| 3 | HYPE/USD | 93.135 | 69.91 | -0.19% | 0.60x |
| 4 | DASH/USD | 92.117 | 36.272 | +0.07% | 0.39x |
| 5 | STRK/USD | 91.992 | 0.08136 | -0.88% | 0.82x |
| 6 | NEAR/USD | 78.978 | 2.6378 | -0.19% | 1.75x |
| 7 | LTC/USD | 77.675 | 41.53 | -0.02% | 0.31x |
| 8 | ETH/USD | 76.787 | 1644.26 | -0.04% | 0.48x |
| 9 | SUI/USD | 73.155 | 0.5705 | +0.12% | 0.35x |
| 10 | ATOM/USD | 73.013 | 0.9911 | +0.97% | 0.80x |
| 11 | XBT/USD | 72.511 | 51197.7 | +0.01% | 0.43x |
| 12 | XDG/USD | 70.710 | 0.048173 | +0.13% | 0.61x |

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

- Persisted scans: 6030; predictions: 58380; observations: 3641694.
- Matured sampled outcomes across 1/6/24/48h: 179193; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1219 (sampled only; not a success-rate estimate).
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

**Writer:** 52926343144 · **Generation:** 6030 · **Legacy run:** 52926343144
**Main quote time:** 2026-12-31T07:56:04.071203+00:00 · **Legacy report time:** 2026-12-31T07:56:53.778230+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1053.03 | 111.54 | +1.06% | 1.86x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10584 | 104.63 | +1.64% | 1.07x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 69.91 | 88.25 | -0.19% | 0.60x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | DASH/USD | 36.272 | 86.42 | +0.07% | 0.39x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | STRK/USD | 0.08136 | 85.80 | -0.88% | 0.82x | WEAK 43/100 | VERY_HIGH 74/100 | Watch |
| 6 | NEAR/USD | 2.6378 | 85.53 | -0.19% | 1.75x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 7 | ATOM/USD | 0.9911 | 75.86 | +0.97% | 0.80x | MODERATE 68/100 | VERY_HIGH 74/100 | Watch |
| 8 | ETH/USD | 1644.26 | 71.38 | -0.04% | 0.48x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 9 | LTC/USD | 41.53 | 70.65 | -0.02% | 0.31x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | XDG/USD | 0.048173 | 67.43 | +0.13% | 0.61x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5705 | 67.30 | +0.12% | 0.35x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 12 | XBT/USD | 51197.7 | 66.85 | +0.01% | 0.43x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 1051.18 | 95.01 | +1.06% | 1.86x | 49550 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | CC/USD ⭐ | 0.10589 | 93.84 | +1.64% | 1.07x | 16815 | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | PENGU/USD | 0.003673 | 82.76 | +0.25% | 9.57x | 6843 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
