# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T20:44:20.621885+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48642480476
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6086be973e66d5ab807534f4e68c8037be1abe26 (atomic ledger/results publication)
**Ledger generation:** 3718 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | APE/USD | 0.05202 | 84.148 | 68.187 | +6.95% | +0.19% | 7.36x | 19.3 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | STRONG 82/100 | HIGH 66/100 | Watch | WATCH |
| 2 | GRASS/USD | 0.3022 | 76.972 | 73.920 | +6.71% | +0.87% | 0.87x | 13.2 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09784 | 69.049 | 76.613 | +4.01% | -0.55% | 0.52x | 5.1 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04362 | 59.272 | 44.272 | +1.25% | +0.00% | 2.75x | 13.7 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 5 | LTC/USD | 36.29 | 58.680 | 59.847 | +1.09% | +0.61% | 0.58x | 5.5 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | FET/USD | 0.0893 | 57.299 | 50.156 | +2.76% | +0.00% | 1.71x | 22.5 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4618 | 35.413 | 37.927 | +1.61% | -0.15% | 0.82x | 11.6 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 8 | MORPHO/USD | 1.29852 | 27.543 | 35.793 | +1.24% | -0.25% | 0.30x | 8.5 | 2026-12-10T20:44:14.471013+00:00 | Not calibrated | WEAK 19/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 76.613 | 0.09784 | -0.55% | 0.52x |
| 2 | GRASS/USD | 73.920 | 0.3022 | +0.87% | 0.87x |
| 3 | APE/USD | 68.187 | 0.05202 | +0.19% | 7.36x |
| 4 | LTC/USD | 59.847 | 36.29 | +0.61% | 0.58x |
| 5 | FET/USD | 50.156 | 0.0893 | +0.00% | 1.71x |
| 6 | STRK/USD | 44.272 | 0.04362 | +0.00% | 2.75x |
| 7 | PEARL/USD | 37.927 | 1.4618 | -0.15% | 0.82x |
| 8 | MORPHO/USD | 35.793 | 1.29852 | -0.25% | 0.30x |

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

- Persisted scans: 3718; predictions: 34978; observations: 2251325.
- Matured sampled outcomes across 1/6/24/48h: 98910; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48642480476 · **Generation:** 3718 · **Legacy run:** 48642480476
**Main quote time:** 2026-12-10T20:44:20.621885+00:00 · **Legacy report time:** 2026-12-10T20:44:54.716673+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05202 | 84.15 | +0.19% | 7.36x | STRONG 92/100 | HIGH 66/100 | Watch |
| 2 | GRASS/USD | 0.3022 | 76.97 | +0.87% | 0.87x | MODERATE 63/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.09784 | 69.05 | -0.55% | 0.52x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 4 | STRK/USD | 0.04362 | 59.27 | +0.00% | 2.75x | STRONG 70/100 | HIGH 61/100 | Watch |
| 5 | LTC/USD | 36.29 | 58.68 | +0.61% | 0.58x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 6 | FET/USD | 0.0893 | 57.30 | +0.00% | 1.71x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 7 | PEARL/USD | 1.4618 | 35.41 | -0.15% | 0.82x | WEAK 18/100 | VERY_HIGH 79/100 | Do nothing |
| 8 | MORPHO/USD | 1.29852 | 27.54 | -0.25% | 0.30x | WEAK 19/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.05198 | 80.29 | +0.19% | 7.36x | 7007 | STRONG 90/100 | HIGH 66/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
