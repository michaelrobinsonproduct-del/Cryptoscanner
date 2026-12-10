# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T14:10:18.005723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48563458299
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 05b13a02acbb5127ca6f5bedac282f8ac02bd4b7 (atomic ledger/results publication)
**Ledger generation:** 3686 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.373 | 90.291 | 93.010 | +6.11% | +0.63% | 0.42x | 9.5 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | APE/USD | 0.05169 | 84.839 | 68.753 | +6.27% | +2.32% | 1.45x | 13.6 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | SYN/USD | 0.0706 | 83.523 | 61.937 | +8.78% | +3.82% | 1.25x | 28.2 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 67/100 | EXTREME 96/100 | Do nothing | WATCH |
| 4 | FET/USD | 0.0915 | 68.656 | 70.091 | +5.29% | -0.44% | 1.07x | 21.9 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | CAP/USD | 0.100134 | 66.945 | 71.207 | +7.51% | -1.53% | 1.34x | 37.0 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 6 | SUSHI/USD | 0.1316 | 65.736 | 57.852 | +4.78% | -1.42% | 2.78x | 15.2 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | BLESS/USD | 0.017249 | 61.454 | 57.072 | +5.00% | +0.39% | 1.24x | 39.4 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 8 | AAVE/USD | 94.48 | 59.494 | 62.762 | +1.96% | +0.31% | 0.52x | 3.2 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4597 | 47.838 | 41.124 | +1.47% | -1.66% | 3.53x | 3.4 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.5424 | 46.731 | 49.323 | +0.72% | +0.04% | 0.72x | 1.8 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.31191 | 46.367 | 44.678 | +2.28% | +0.43% | 0.96x | 6.6 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 12 | ENA/USD | 0.1009 | 45.436 | 52.637 | +0.70% | -0.30% | 0.43x | 9.9 | 2026-12-10T14:10:11.532379+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.010 | 26.373 | +0.63% | 0.42x |
| 2 | CAP/USD | 71.207 | 0.100134 | -1.53% | 1.34x |
| 3 | FET/USD | 70.091 | 0.0915 | -0.44% | 1.07x |
| 4 | APE/USD | 68.753 | 0.05169 | +2.32% | 1.45x |
| 5 | AAVE/USD | 62.762 | 94.48 | +0.31% | 0.52x |
| 6 | SYN/USD | 61.937 | 0.0706 | +3.82% | 1.25x |
| 7 | SUSHI/USD | 57.852 | 0.1316 | -1.42% | 2.78x |
| 8 | BLESS/USD | 57.072 | 0.017249 | +0.39% | 1.24x |
| 9 | ENA/USD | 52.637 | 0.1009 | -0.30% | 0.43x |
| 10 | DOT/USD | 49.323 | 0.5424 | +0.04% | 0.72x |
| 11 | MORPHO/USD | 44.678 | 1.31191 | +0.43% | 0.96x |
| 12 | PEARL/USD | 41.124 | 1.4597 | -1.66% | 3.53x |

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

- Persisted scans: 3686; predictions: 34618; observations: 2232480.
- Matured sampled outcomes across 1/6/24/48h: 97625; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48563458299 · **Generation:** 3686 · **Legacy run:** 48563458299
**Main quote time:** 2026-12-10T14:10:18.005723+00:00 · **Legacy report time:** 2026-12-10T14:11:04.846763+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 26.373 | 90.29 | +0.63% | 0.42x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 2 | APE/USD ⭐ | 0.05169 | 84.84 | +2.32% | 1.45x | STRONG 92/100 | VERY_HIGH 73/100 | Watch |
| 3 | SYN/USD ⭐ | 0.0706 | 83.52 | +3.82% | 1.25x | STRONG 77/100 | EXTREME 96/100 | Do nothing |
| 4 | FET/USD | 0.0915 | 68.66 | -0.44% | 1.07x | WEAK 34/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | CAP/USD | 0.100134 | 66.95 | -1.53% | 1.34x | WEAK 38/100 | VERY_HIGH 77/100 | Do nothing |
| 6 | SUSHI/USD | 0.1316 | 65.74 | -1.42% | 2.78x | MODERATE 58/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | BLESS/USD ⭐ | 0.017249 | 61.45 | +0.39% | 1.24x | MODERATE 61/100 | VERY_HIGH 74/100 | Watch |
| 8 | AAVE/USD | 94.48 | 59.49 | +0.31% | 0.52x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | PEARL/USD | 1.4597 | 47.84 | -1.66% | 3.53x | MODERATE 54/100 | VERY_HIGH 70/100 | Do nothing |
| 10 | DOT/USD | 0.5424 | 46.73 | +0.04% | 0.72x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | MORPHO/USD | 1.31191 | 46.37 | +0.43% | 0.96x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 12 | ENA/USD | 0.1009 | 45.44 | -0.30% | 0.43x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05162 | 79.73 | +2.32% | 1.45x | 5370 | STRONG 85/100 | VERY_HIGH 79/100 | Watch |
| 2 | BLESS/USD ⭐ | 0.017249 | 79.22 | +0.39% | 1.24x | 7054 | STRONG 75/100 | VERY_HIGH 74/100 | Watch |
| 3 | SYN/USD ⭐ | 0.0728 | 65.42 | +3.82% | 1.25x | 935 | MODERATE 63/100 | EXTREME 100/100 | Do nothing |

**Same-run overlap:** APE/USD, SYN/USD, BLESS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
