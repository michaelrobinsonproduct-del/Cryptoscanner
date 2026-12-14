# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T11:12:32.046863+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49272484681
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8bda1e5f8da542f1bf6bbc3d952d0b6c75d28ab1 (atomic ledger/results publication)
**Ledger generation:** 4100 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00735 | 91.706 | 76.794 | +8.73% | +1.50% | 1.74x | 13.6 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | STRONG 86/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | HYPE/USD | 61.86 | 75.822 | 58.055 | +0.67% | +0.55% | 9.56x | 3.2 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MOG/USD | 6.003e-08 | 75.615 | 62.854 | +8.71% | -0.45% | 2.70x | 29.7 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | STRK/USD | 0.03997 | 62.871 | 54.735 | +4.06% | +0.40% | 1.61x | 22.6 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09511 | 56.277 | 54.678 | +2.32% | -0.43% | 1.37x | 4.2 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 48/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003224 | 50.106 | 32.303 | +0.28% | +0.56% | 15.68x | 3.1 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | STRONG 80/100 | HIGH 60/100 | Watch | WATCH |
| 7 | UNI/USD | 4.0125 | 47.007 | 46.062 | +1.43% | +0.28% | 0.95x | 5.5 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5593 | 46.586 | 35.380 | +0.54% | -0.36% | 2.30x | 1.8 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |
| 9 | TAO/USD | 150.6712 | 46.400 | 53.378 | +1.62% | +0.23% | 0.19x | 7.5 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | RENDER/USD | 1.063 | 37.775 | 31.058 | +0.47% | +0.09% | 1.62x | 9.4 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | MODERATE 54/100 | HIGH 60/100 | Watch | WATCH |
| 11 | TRX/USD | 0.277488 | 31.613 | 37.639 | +0.47% | +0.06% | 0.36x | 1.3 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | HBAR/USD | 0.0478 | 30.373 | 39.198 | +1.25% | -0.25% | 0.24x | 4.2 | 2026-12-14T11:12:25.680340+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.794 | 0.00735 | +1.50% | 1.74x |
| 2 | MOG/USD | 62.854 | 6.003e-08 | -0.45% | 2.70x |
| 3 | HYPE/USD | 58.055 | 61.86 | +0.55% | 9.56x |
| 4 | STRK/USD | 54.735 | 0.03997 | +0.40% | 1.61x |
| 5 | ALGO/USD | 54.678 | 0.09511 | -0.43% | 1.37x |
| 6 | TAO/USD | 53.378 | 150.6712 | +0.23% | 0.19x |
| 7 | UNI/USD | 46.062 | 4.0125 | +0.28% | 0.95x |
| 8 | HBAR/USD | 39.198 | 0.0478 | -0.25% | 0.24x |
| 9 | TRX/USD | 37.639 | 0.277488 | +0.06% | 0.36x |
| 10 | DOT/USD | 35.380 | 0.5593 | -0.36% | 2.30x |
| 11 | PENGU/USD | 32.303 | 0.003224 | +0.56% | 15.68x |
| 12 | RENDER/USD | 31.058 | 1.063 | +0.09% | 1.62x |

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

- Persisted scans: 4100; predictions: 39376; observations: 2480556.
- Matured sampled outcomes across 1/6/24/48h: 116839; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49272484681 · **Generation:** 4100 · **Legacy run:** 49272484681
**Main quote time:** 2026-12-14T11:12:32.046863+00:00 · **Legacy report time:** 2026-12-14T11:13:28.275543+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00735 | 91.71 | +1.50% | 1.74x | STRONG 96/100 | HIGH 61/100 | Consider small entry |
| 2 | HYPE/USD | 61.86 | 75.82 | +0.55% | 9.56x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 3 | MOG/USD | 6.003e-08 | 75.62 | -0.45% | 2.70x | MODERATE 58/100 | VERY_HIGH 78/100 | Watch |
| 4 | STRK/USD ⭐ | 0.03997 | 62.87 | +0.40% | 1.61x | STRONG 76/100 | HIGH 67/100 | Consider small entry |
| 5 | ALGO/USD | 0.09511 | 56.28 | -0.43% | 1.37x | MODERATE 48/100 | HIGH 61/100 | Watch |
| 6 | PENGU/USD | 0.003224 | 50.11 | +0.56% | 15.68x | STRONG 80/100 | HIGH 60/100 | Watch |
| 7 | UNI/USD | 4.0125 | 47.01 | +0.28% | 0.95x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | DOT/USD | 0.5593 | 46.59 | -0.36% | 2.30x | MODERATE 53/100 | HIGH 66/100 | Watch |
| 9 | TAO/USD | 150.6712 | 46.40 | +0.23% | 0.19x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | RENDER/USD | 1.063 | 37.77 | +0.09% | 1.62x | MODERATE 54/100 | HIGH 60/100 | Watch |
| 11 | TRX/USD | 0.277488 | 31.61 | +0.06% | 0.36x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |
| 12 | HBAR/USD | 0.0478 | 30.37 | -0.25% | 0.24x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00735 | 82.63 | +1.50% | 1.74x | 4916 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.03997 | 78.21 | +0.40% | 1.61x | 4139 | STRONG 89/100 | HIGH 61/100 | Consider small entry |
| 3 | CRO/USD | 0.0354 | 74.39 | +0.40% | 1.39x | 3327 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** MON/USD, STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
