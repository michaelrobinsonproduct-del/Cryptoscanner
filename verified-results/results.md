# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T21:05:10.386916+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48646221553
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a48683a7d13e6c745a0002abf8069b2361c18ccc (atomic ledger/results publication)
**Ledger generation:** 3720 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GRASS/USD | 0.3025 | 90.251 | 72.425 | +6.82% | +0.57% | 3.96x | 16.6 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | STRONG 95/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | CAP/USD | 0.100733 | 87.167 | 84.190 | +8.16% | +0.52% | 1.04x | 3.1 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09966 | 87.049 | 88.236 | +5.94% | +1.23% | 0.27x | 8.0 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | APE/USD | 0.05202 | 84.768 | 70.152 | +6.95% | -0.08% | 3.43x | 15.4 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | LTC/USD | 36.07 | 70.126 | 55.541 | +0.47% | -0.08% | 2.82x | 5.5 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | FET/USD | 0.089 | 54.191 | 47.574 | +2.42% | -0.11% | 1.72x | 22.5 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | STRK/USD | 0.04376 | 40.498 | 44.306 | +1.58% | -0.07% | 0.65x | 18.3 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | JTO/USD | 0.15676 | 40.139 | 38.342 | +2.06% | -0.78% | 1.57x | 14.1 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4619 | 33.725 | 37.639 | +1.62% | +0.01% | 0.60x | 12.3 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.28661 | 24.258 | 22.290 | +0.31% | -1.15% | 1.77x | 22.5 | 2026-12-10T21:05:04.648700+00:00 | Not calibrated | WEAK 22/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.236 | 0.09966 | +1.23% | 0.27x |
| 2 | CAP/USD | 84.190 | 0.100733 | +0.52% | 1.04x |
| 3 | GRASS/USD | 72.425 | 0.3025 | +0.57% | 3.96x |
| 4 | APE/USD | 70.152 | 0.05202 | -0.08% | 3.43x |
| 5 | LTC/USD | 55.541 | 36.07 | -0.08% | 2.82x |
| 6 | FET/USD | 47.574 | 0.089 | -0.11% | 1.72x |
| 7 | STRK/USD | 44.306 | 0.04376 | -0.07% | 0.65x |
| 8 | JTO/USD | 38.342 | 0.15676 | -0.78% | 1.57x |
| 9 | PEARL/USD | 37.639 | 1.4619 | +0.01% | 0.60x |
| 10 | MORPHO/USD | 22.290 | 1.28661 | -1.15% | 1.77x |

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

- Persisted scans: 3720; predictions: 34998; observations: 2252513.
- Matured sampled outcomes across 1/6/24/48h: 99016; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 652 (sampled only; not a success-rate estimate).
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

**Writer:** 48646221553 · **Generation:** 3720 · **Legacy run:** 48646221553
**Main quote time:** 2026-12-10T21:05:10.386916+00:00 · **Legacy report time:** 2026-12-10T21:06:00.883856+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GRASS/USD ⭐ | 0.3025 | 90.25 | +0.57% | 3.96x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | CAP/USD ⭐ | 0.100733 | 87.17 | +0.52% | 1.04x | STRONG 89/100 | HIGH 62/100 | Watch |
| 3 | ALGO/USD | 0.09966 | 87.05 | +1.23% | 0.27x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 4 | APE/USD | 0.05202 | 84.77 | -0.08% | 3.43x | MODERATE 67/100 | VERY_HIGH 72/100 | Watch |
| 5 | LTC/USD | 36.07 | 70.13 | -0.08% | 2.82x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | FET/USD | 0.089 | 54.19 | -0.11% | 1.72x | WEAK 37/100 | VERY_HIGH 73/100 | Watch |
| 7 | STRK/USD | 0.04376 | 40.50 | -0.07% | 0.65x | WEAK 20/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | JTO/USD | 0.15676 | 40.14 | -0.78% | 1.57x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 9 | PEARL/USD | 1.4619 | 33.72 | +0.01% | 0.60x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | MORPHO/USD | 1.28661 | 24.26 | -1.15% | 1.77x | WEAK 22/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.100641 | 86.97 | +0.52% | 1.04x | 11703 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | GRASS/USD ⭐ | 0.3016 | 77.85 | +0.57% | 3.96x | 2007 | STRONG 99/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** GRASS/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
