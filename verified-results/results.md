# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T18:35:50.242650+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51407160758
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cdde455edb25392112785b1c695672dcec30415a (atomic ledger/results publication)
**Ledger generation:** 5182 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1311 | 117.085 | 88.855 | +7.81% | +2.65% | 3.32x | 7.6 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | WLD/USD | 0.2634 | 85.486 | 73.180 | +5.74% | +0.69% | 1.89x | 7.6 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 30.535 | 80.204 | 71.493 | +3.29% | +0.01% | 1.87x | 7.5 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.1883 | 74.406 | 63.827 | +6.57% | -0.88% | 3.75x | 27.0 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 5 | HYPE/USD | 68.94 | 70.171 | 58.561 | +0.72% | +0.17% | 2.07x | 2.9 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 80/100 | HIGH 55/100 | Watch | WATCH |
| 6 | MON/USD | 0.00829 | 69.195 | 61.809 | +3.75% | +0.85% | 1.31x | 12.1 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 7 | PUMP/USD | 0.002658 | 67.712 | 44.121 | +1.18% | +1.72% | 2.81x | 7.5 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 8 | JTO/USD | 0.15836 | 63.371 | 68.694 | +7.48% | +0.81% | 0.06x | 17.1 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | ONDO/USD | 0.16082 | 62.554 | 54.979 | +2.55% | +0.92% | 1.30x | 10.0 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 42.71 | 53.287 | 57.288 | +0.49% | +0.45% | 0.38x | 2.3 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | LIGHTER/USD | 2.341 | 49.198 | 36.134 | +0.73% | +0.91% | 1.85x | 8.6 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | STRONG 70/100 | HIGH 60/100 | Watch | WATCH |
| 12 | KAS/USD | 0.02255 | 48.577 | 34.463 | +1.17% | -0.18% | 4.02x | 17.8 | 2026-12-23T18:35:41.992878+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ENA/USD | 88.855 | 0.1311 | +2.65% | 3.32x |
| 2 | WLD/USD | 73.180 | 0.2634 | +0.69% | 1.89x |
| 3 | VVV/USD | 71.493 | 30.535 | +0.01% | 1.87x |
| 4 | JTO/USD | 68.694 | 0.15836 | +0.81% | 0.06x |
| 5 | RIVER/USD | 63.827 | 1.1883 | -0.88% | 3.75x |
| 6 | MON/USD | 61.809 | 0.00829 | +0.85% | 1.31x |
| 7 | HYPE/USD | 58.561 | 68.94 | +0.17% | 2.07x |
| 8 | LTC/USD | 57.288 | 42.71 | +0.45% | 0.38x |
| 9 | ONDO/USD | 54.979 | 0.16082 | +0.92% | 1.30x |
| 10 | PUMP/USD | 44.121 | 0.002658 | +1.72% | 2.81x |
| 11 | LIGHTER/USD | 36.134 | 2.341 | +0.91% | 1.85x |
| 12 | KAS/USD | 34.463 | 0.02255 | -0.18% | 4.02x |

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

- Persisted scans: 5182; predictions: 50059; observations: 3129634.
- Matured sampled outcomes across 1/6/24/48h: 147603; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1067 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51407160758 · **Generation:** 5182 · **Legacy run:** 51407160758
**Main quote time:** 2026-12-23T18:35:50.242650+00:00 · **Legacy report time:** 2026-12-23T18:36:43.032770+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1311 | 117.08 | +2.65% | 3.32x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2634 | 85.49 | +0.69% | 1.89x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 30.535 | 80.20 | +0.01% | 1.87x | STRONG 75/100 | HIGH 55/100 | Watch |
| 4 | RIVER/USD | 1.1883 | 74.41 | -0.88% | 3.75x | MODERATE 57/100 | VERY_HIGH 78/100 | Watch |
| 5 | HYPE/USD ⭐ | 68.94 | 70.17 | +0.17% | 2.07x | STRONG 90/100 | HIGH 55/100 | Watch |
| 6 | MON/USD ⭐ | 0.00829 | 69.19 | +0.85% | 1.31x | STRONG 85/100 | HIGH 61/100 | Watch |
| 7 | PUMP/USD ⭐ | 0.002658 | 67.71 | +1.72% | 2.81x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 8 | JTO/USD | 0.15836 | 63.37 | +0.81% | 0.06x | MODERATE 57/100 | VERY_HIGH 81/100 | Watch |
| 9 | ONDO/USD ⭐ | 0.16082 | 62.55 | +0.92% | 1.30x | STRONG 76/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 42.71 | 53.29 | +0.45% | 0.38x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 11 | LIGHTER/USD | 2.341 | 49.20 | +0.91% | 1.85x | STRONG 70/100 | HIGH 60/100 | Watch |
| 12 | KAS/USD | 0.02255 | 48.58 | -0.18% | 4.02x | MODERATE 49/100 | VERY_HIGH 72/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.131 | 96.53 | +2.65% | 3.32x | 5796 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | WLD/USD ⭐ | 0.2629 | 79.68 | +0.69% | 1.89x | 5465 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00829 | 77.80 | +0.85% | 1.31x | 8051 | STRONG 89/100 | HIGH 61/100 | Watch |
| 4 | ONDO/USD ⭐ | 0.1608 | 63.64 | +0.92% | 1.30x | 10918 | STRONG 77/100 | HIGH 55/100 | Watch |
| 5 | HYPE/USD ⭐ | 68.9 | 58.90 | +0.17% | 2.07x | 18777 | STRONG 84/100 | HIGH 55/100 | Watch |
| 6 | PUMP/USD ⭐ | 0.002658 | 54.34 | +1.72% | 2.81x | 5095 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ENA/USD, WLD/USD, HYPE/USD, MON/USD, PUMP/USD, ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
