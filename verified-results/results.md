# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T04:01:04.329754+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48708665008
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d98d299816168aab3c4b27090d7bd56dbd54da89 (atomic ledger/results publication)
**Ledger generation:** 3755 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09853 | 74.862 | 68.773 | +2.04% | +1.11% | 1.05x | 1.0 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 2 | XLM/USD | 0.119123 | 70.839 | 56.425 | +1.56% | +0.75% | 2.06x | 7.9 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | LTC/USD | 36.43 | 68.541 | 60.026 | +1.11% | -0.19% | 1.95x | 5.5 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 4 | STRK/USD | 0.04324 | 57.806 | 54.523 | +2.61% | +0.09% | 1.28x | 11.6 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 5 | FET/USD | 0.0889 | 55.334 | 50.710 | +3.01% | +0.68% | 1.12x | 22.5 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 6 | SENT/USD | 0.023374 | 47.648 | 31.985 | +0.71% | +0.13% | 3.07x | 7.7 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 7 | SUI/USD | 0.574 | 47.494 | 52.331 | +0.67% | +0.30% | 0.37x | 1.7 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XMR/USD | 347.14 | 46.431 | 52.188 | +1.07% | -0.62% | 0.73x | 12.7 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XDG/USD | 0.0472028 | 44.306 | 47.122 | +0.66% | +0.32% | 0.56x | 0.7 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | PEPE/USD | 3.676e-06 | 33.989 | 39.452 | +0.44% | +0.38% | 0.26x | 5.4 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5348 | 33.475 | 36.150 | +0.32% | +0.38% | 0.54x | 5.6 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | DGAI/USD | 0.76155 | 33.312 | 35.289 | +0.53% | +0.01% | 0.80x | 25.1 | 2026-12-11T04:00:57.260194+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 68.773 | 0.09853 | +1.11% | 1.05x |
| 2 | LTC/USD | 60.026 | 36.43 | -0.19% | 1.95x |
| 3 | XLM/USD | 56.425 | 0.119123 | +0.75% | 2.06x |
| 4 | STRK/USD | 54.523 | 0.04324 | +0.09% | 1.28x |
| 5 | SUI/USD | 52.331 | 0.574 | +0.30% | 0.37x |
| 6 | XMR/USD | 52.188 | 347.14 | -0.62% | 0.73x |
| 7 | FET/USD | 50.710 | 0.0889 | +0.68% | 1.12x |
| 8 | XDG/USD | 47.122 | 0.0472028 | +0.32% | 0.56x |
| 9 | PEPE/USD | 39.452 | 3.676e-06 | +0.38% | 0.26x |
| 10 | DOT/USD | 36.150 | 0.5348 | +0.38% | 0.54x |
| 11 | DGAI/USD | 35.289 | 0.76155 | +0.01% | 0.80x |
| 12 | SENT/USD | 31.985 | 0.023374 | +0.13% | 3.07x |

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

- Persisted scans: 3755; predictions: 35314; observations: 2273333.
- Matured sampled outcomes across 1/6/24/48h: 100428; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 672 (sampled only; not a success-rate estimate).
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

**Writer:** 48708665008 · **Generation:** 3755 · **Legacy run:** 48708665008
**Main quote time:** 2026-12-11T04:01:04.329754+00:00 · **Legacy report time:** 2026-12-11T04:01:53.876539+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09853 | 74.86 | +1.11% | 1.05x | STRONG 82/100 | HIGH 62/100 | Watch |
| 2 | XLM/USD ⭐ | 0.119123 | 70.84 | +0.75% | 2.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | LTC/USD | 36.43 | 68.54 | -0.19% | 1.95x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04324 | 57.81 | +0.09% | 1.28x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 5 | FET/USD ⭐ | 0.0889 | 55.33 | +0.68% | 1.12x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |
| 6 | SENT/USD | 0.023374 | 47.65 | +0.13% | 3.07x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 7 | SUI/USD | 0.574 | 47.49 | +0.30% | 0.37x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | XMR/USD | 347.14 | 46.43 | -0.62% | 0.73x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XDG/USD | 0.0472028 | 44.31 | +0.32% | 0.56x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 10 | PEPE/USD | 3.676e-06 | 33.99 | +0.38% | 0.26x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | DOT/USD | 0.5348 | 33.47 | +0.38% | 0.54x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 12 | DGAI/USD | 0.76155 | 33.31 | +0.01% | 0.80x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD ⭐ | 0.0889 | 67.22 | +0.68% | 1.12x | 5753 | STRONG 74/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09848 | 64.41 | +1.11% | 1.05x | 14371 | STRONG 72/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD ⭐ | 0.04325 | 62.24 | +0.09% | 1.28x | 7618 | MODERATE 61/100 | HIGH 61/100 | Watch |
| 4 | XLM/USD ⭐ | 0.11897 | 61.30 | +0.75% | 2.06x | 7904 | STRONG 96/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, XLM/USD, STRK/USD, FET/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
