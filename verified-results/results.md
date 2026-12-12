# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T20:55:13.670215+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49024571232
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 30bee6fe914601d53a82969711cfebed79fde682 (atomic ledger/results publication)
**Ledger generation:** 3937 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 125.13 | 82.702 | 75.216 | +9.89% | +2.77% | 0.36x | 23.2 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.82493 | 75.547 | 80.410 | +7.41% | -0.21% | 0.62x | 17.7 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | ZEC/USD | 724.39 | 75.466 | 60.618 | +1.04% | -0.03% | 3.58x | 3.3 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 4 | MON/USD | 0.00722 | 73.656 | 70.096 | +11.08% | +0.42% | 1.15x | 27.8 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | LTC/USD | 39.65 | 67.960 | 71.664 | +2.56% | +0.15% | 0.55x | 2.5 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | JUP/USD | 0.2055 | 67.817 | 62.904 | +5.22% | +0.81% | 1.09x | 13.6 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XBT/USD | 47799.2 | 65.913 | 67.913 | +1.85% | +0.08% | 0.76x | 0.0 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 8 | ETH/USD | 1463.03 | 59.944 | 61.841 | +0.98% | +0.03% | 0.80x | 0.1 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 9 | SOL/USD | 57.51 | 59.477 | 56.819 | +0.38% | -0.02% | 1.27x | 1.7 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.739 | 57.058 | 45.342 | +1.04% | -0.03% | 2.19x | 3.5 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7813 | 55.242 | 61.456 | +0.93% | -0.00% | 0.38x | 0.1 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | BNB/USD | 450.41 | 47.686 | 41.670 | +1.10% | +0.06% | 1.57x | 1.8 | 2026-12-12T20:55:05.633895+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 80.410 | 0.82493 | -0.21% | 0.62x |
| 2 | QNT/USD | 75.216 | 125.13 | +2.77% | 0.36x |
| 3 | LTC/USD | 71.664 | 39.65 | +0.15% | 0.55x |
| 4 | MON/USD | 70.096 | 0.00722 | +0.42% | 1.15x |
| 5 | XBT/USD | 67.913 | 47799.2 | +0.08% | 0.76x |
| 6 | JUP/USD | 62.904 | 0.2055 | +0.81% | 1.09x |
| 7 | ETH/USD | 61.841 | 1463.03 | +0.03% | 0.80x |
| 8 | XRP/USD | 61.456 | 0.7813 | -0.00% | 0.38x |
| 9 | ZEC/USD | 60.618 | 724.39 | -0.03% | 3.58x |
| 10 | SOL/USD | 56.819 | 57.51 | -0.02% | 1.27x |
| 11 | AVAX/USD | 45.342 | 5.739 | -0.03% | 2.19x |
| 12 | BNB/USD | 41.670 | 450.41 | +0.06% | 1.57x |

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

- Persisted scans: 3937; predictions: 37481; observations: 2382430.
- Matured sampled outcomes across 1/6/24/48h: 109053; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 868 (sampled only; not a success-rate estimate).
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

**Writer:** 49024571232 · **Generation:** 3937 · **Legacy run:** 49024571232
**Main quote time:** 2026-12-12T20:55:13.670215+00:00 · **Legacy report time:** 2026-12-12T20:55:50.411158+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 125.13 | 82.70 | +2.77% | 0.36x | MODERATE 61/100 | VERY_HIGH 82/100 | Watch |
| 2 | DGAI/USD | 0.82493 | 75.55 | -0.21% | 0.62x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 3 | ZEC/USD | 724.39 | 75.47 | -0.03% | 3.58x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 4 | MON/USD ⭐ | 0.00722 | 73.66 | +0.42% | 1.15x | STRONG 72/100 | VERY_HIGH 74/100 | Watch |
| 5 | LTC/USD | 39.65 | 67.96 | +0.15% | 0.55x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 6 | JUP/USD ⭐ | 0.2055 | 67.82 | +0.81% | 1.09x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 7 | XBT/USD | 47799.2 | 65.91 | +0.08% | 0.76x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 8 | ETH/USD | 1463.03 | 59.94 | +0.03% | 0.80x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 9 | SOL/USD | 57.51 | 59.48 | -0.02% | 1.27x | WEAK 40/100 | HIGH 61/100 | Watch |
| 10 | AVAX/USD | 5.739 | 57.06 | -0.03% | 2.19x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 11 | XRP/USD | 0.7813 | 55.24 | -0.00% | 0.38x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | BNB/USD | 450.41 | 47.69 | +0.06% | 1.57x | MODERATE 59/100 | HIGH 60/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00721 | 77.23 | +0.42% | 1.15x | 4870 | STRONG 74/100 | VERY_HIGH 74/100 | Watch |
| 2 | JUP/USD ⭐ | 0.2055 | 67.38 | +0.81% | 1.09x | 1763 | STRONG 79/100 | HIGH 67/100 | Watch |

**Same-run overlap:** MON/USD, JUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
