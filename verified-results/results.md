# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T18:37:48.486536+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49361844943
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7e4e74c033c1f9b100d077601c0a0bcc9577139b (atomic ledger/results publication)
**Ledger generation:** 4144 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.04172 | 92.776 | 79.654 | +8.62% | -0.38% | 10.37x | 12.0 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | STRONG 71/100 | HIGH 67/100 | Watch | WATCH |
| 2 | LTC/USD | 40.26 | 71.135 | 51.165 | +0.60% | +1.06% | 2.47x | 5.0 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00743 | 70.739 | 72.249 | +9.91% | +0.00% | 0.85x | 26.9 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | SAPIEN/USD | 0.03937 | 69.513 | 73.249 | +9.45% | +0.25% | 0.50x | 7.6 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 5 | HYPE/USD | 62.38 | 62.956 | 63.991 | +1.51% | +0.84% | 0.48x | 3.2 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TAO/USD | 149.7932 | 53.886 | 58.718 | +1.03% | +0.24% | 0.40x | 6.9 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRUMP/USD | 0.7671 | 53.446 | 57.928 | +4.70% | -0.07% | 0.58x | 17.0 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | ENA/USD | 0.1021 | 44.290 | 45.460 | +1.39% | +0.49% | 0.64x | 9.8 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | USELESS/USD | 0.07953 | 43.382 | 41.118 | +1.05% | +1.65% | 0.40x | 1.3 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 10 | ARB/USD | 0.1008 | 40.181 | 45.137 | +2.13% | +0.00% | 0.50x | 9.9 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | TRX/USD | 0.278112 | 39.167 | 41.904 | +0.69% | -0.04% | 0.75x | 0.9 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.9807 | 19.241 | 25.610 | +0.46% | +0.23% | 0.25x | 17.4 | 2026-12-14T18:37:40.361941+00:00 | Not calibrated | WEAK 35/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 79.654 | 0.04172 | -0.38% | 10.37x |
| 2 | SAPIEN/USD | 73.249 | 0.03937 | +0.25% | 0.50x |
| 3 | MON/USD | 72.249 | 0.00743 | +0.00% | 0.85x |
| 4 | HYPE/USD | 63.991 | 62.38 | +0.84% | 0.48x |
| 5 | TAO/USD | 58.718 | 149.7932 | +0.24% | 0.40x |
| 6 | TRUMP/USD | 57.928 | 0.7671 | -0.07% | 0.58x |
| 7 | LTC/USD | 51.165 | 40.26 | +1.06% | 2.47x |
| 8 | ENA/USD | 45.460 | 0.1021 | +0.49% | 0.64x |
| 9 | ARB/USD | 45.137 | 0.1008 | +0.00% | 0.50x |
| 10 | TRX/USD | 41.904 | 0.278112 | -0.04% | 0.75x |
| 11 | USELESS/USD | 41.118 | 0.07953 | +1.65% | 0.40x |
| 12 | ATOM/USD | 25.610 | 0.9807 | +0.23% | 0.25x |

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

- Persisted scans: 4144; predictions: 39896; observations: 2507042.
- Matured sampled outcomes across 1/6/24/48h: 118517; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49361844943 · **Generation:** 4144 · **Legacy run:** 49361844943
**Main quote time:** 2026-12-14T18:37:48.486536+00:00 · **Legacy report time:** 2026-12-14T18:38:10.150751+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD | 0.04172 | 92.78 | -0.38% | 10.37x | STRONG 71/100 | HIGH 67/100 | Watch |
| 2 | LTC/USD ⭐ | 40.26 | 71.13 | +1.06% | 2.47x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD | 0.00743 | 70.74 | +0.00% | 0.85x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 4 | SAPIEN/USD | 0.03937 | 69.51 | +0.25% | 0.50x | MODERATE 65/100 | VERY_HIGH 75/100 | Watch |
| 5 | HYPE/USD | 62.38 | 62.96 | +0.84% | 0.48x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 6 | TAO/USD | 149.7932 | 53.89 | +0.24% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRUMP/USD | 0.7671 | 53.45 | -0.07% | 0.58x | WEAK 27/100 | EXTREME 87/100 | Do nothing |
| 8 | ENA/USD | 0.1021 | 44.29 | +0.49% | 0.64x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | USELESS/USD | 0.07953 | 43.38 | +1.65% | 0.40x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 10 | ARB/USD | 0.1008 | 40.18 | +0.00% | 0.50x | WEAK 40/100 | VERY_HIGH 75/100 | Watch |
| 11 | TRX/USD | 0.278112 | 39.17 | -0.04% | 0.75x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ATOM/USD | 0.9807 | 19.24 | +0.23% | 0.25x | WEAK 35/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 40.26 | 54.97 | +1.06% | 2.47x | 13065 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** LTC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
