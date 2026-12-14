# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T10:06:35.949298+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49261002841
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 60002697a54ae79425dcc27c8a182ed05f6709fa (atomic ledger/results publication)
**Ledger generation:** 4096 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09606 | 76.233 | 58.719 | +3.35% | +0.50% | 3.10x | 10.4 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TIA/USD | 0.2425 | 67.491 | 51.667 | +3.06% | +0.16% | 2.84x | 4.1 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | STRONG 79/100 | HIGH 60/100 | Watch | WATCH |
| 3 | STRK/USD | 0.03973 | 65.164 | 55.153 | +3.44% | -1.00% | 2.63x | 12.6 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 4 | MON/USD | 0.00743 | 57.466 | 70.061 | +9.91% | -1.46% | 0.47x | 27.0 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | WEAK 24/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | PEPE/USD | 3.655e-06 | 53.895 | 38.621 | +0.99% | +0.05% | 3.42x | 8.2 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.5258 | 50.513 | 57.135 | +0.79% | +0.10% | 0.29x | 6.7 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.124152 | 43.306 | 39.930 | +0.37% | +0.10% | 1.29x | 5.2 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | MODERATE 47/100 | HIGH 55/100 | Watch | WATCH |
| 8 | UNI/USD | 4.0278 | 42.454 | 49.532 | +1.82% | -0.16% | 0.37x | 3.2 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.277419 | 38.833 | 36.276 | +0.44% | +0.03% | 1.24x | 3.2 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DOT/USD | 0.562 | 34.631 | 38.773 | +1.02% | +0.05% | 0.56x | 1.8 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02647 | 26.612 | 33.965 | +0.68% | +0.27% | 0.13x | 7.6 | 2026-12-14T10:06:27.546782+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 70.061 | 0.00743 | -1.46% | 0.47x |
| 2 | ALGO/USD | 58.719 | 0.09606 | +0.50% | 3.10x |
| 3 | NEAR/USD | 57.135 | 2.5258 | +0.10% | 0.29x |
| 4 | STRK/USD | 55.153 | 0.03973 | -1.00% | 2.63x |
| 5 | TIA/USD | 51.667 | 0.2425 | +0.16% | 2.84x |
| 6 | UNI/USD | 49.532 | 4.0278 | -0.16% | 0.37x |
| 7 | ADA/USD | 39.930 | 0.124152 | +0.10% | 1.29x |
| 8 | DOT/USD | 38.773 | 0.562 | +0.05% | 0.56x |
| 9 | PEPE/USD | 38.621 | 3.655e-06 | +0.05% | 3.42x |
| 10 | TRX/USD | 36.276 | 0.277419 | +0.03% | 1.24x |
| 11 | XPL/USD | 33.965 | 0.02647 | +0.27% | 0.13x |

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

- Persisted scans: 4096; predictions: 39332; observations: 2478148.
- Matured sampled outcomes across 1/6/24/48h: 116623; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49261002841 · **Generation:** 4096 · **Legacy run:** 49261002841
**Main quote time:** 2026-12-14T10:06:35.949298+00:00 · **Legacy report time:** 2026-12-14T10:07:14.829670+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09606 | 76.23 | +0.50% | 3.10x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | TIA/USD ⭐ | 0.2425 | 67.49 | +0.16% | 2.84x | STRONG 89/100 | HIGH 60/100 | Watch |
| 3 | STRK/USD | 0.03973 | 65.16 | -1.00% | 2.63x | MODERATE 58/100 | HIGH 67/100 | Watch |
| 4 | MON/USD | 0.00743 | 57.47 | -1.46% | 0.47x | WEAK 24/100 | EXTREME 92/100 | Do nothing |
| 5 | PEPE/USD | 3.655e-06 | 53.89 | +0.05% | 3.42x | STRONG 72/100 | HIGH 60/100 | Watch |
| 6 | NEAR/USD | 2.5258 | 50.51 | +0.10% | 0.29x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.124152 | 43.31 | +0.10% | 1.29x | MODERATE 47/100 | HIGH 55/100 | Watch |
| 8 | UNI/USD | 4.0278 | 42.45 | -0.16% | 0.37x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.277419 | 38.83 | +0.03% | 1.24x | WEAK 44/100 | HIGH 67/100 | Watch |
| 10 | DOT/USD | 0.562 | 34.63 | +0.05% | 0.56x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |
| 11 | XPL/USD | 0.02647 | 26.61 | +0.27% | 0.13x | WEAK 43/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09606 | 77.97 | +0.50% | 3.10x | 4641 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8168 | 76.55 | +1.17% | 5.69x | 1905 | STRONG 83/100 | VERY_HIGH 72/100 | Watch |
| 3 | TIA/USD ⭐ | 0.2423 | 67.86 | +0.16% | 2.84x | 1941 | STRONG 89/100 | HIGH 60/100 | Watch |
| 4 | BAT/USD | 0.05912 | 60.96 | +0.08% | 1.04x | 1415 | MODERATE 45/100 | EXTREME 86/100 | Do nothing |

**Same-run overlap:** ALGO/USD, TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
