# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T14:21:34.251142+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50636022355
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f792f4b6f74fee45838ec7912f4079874a383a34 (atomic ledger/results publication)
**Ledger generation:** 4789 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.974 | 113.562 | 94.209 | +11.89% | +2.67% | 1.60x | 11.6 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.04174 | 93.175 | 80.585 | +7.00% | +1.19% | 1.66x | 9.6 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PONS/USD | 0.1672 | 88.856 | 73.369 | +8.71% | +0.73% | 2.19x | 6.0 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 99/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | ALGO/USD | 0.10786 | 77.365 | 60.782 | +3.24% | +0.32% | 6.72x | 10.2 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 89/100 | HIGH 61/100 | Consider small entry | WATCH |
| 5 | ARB/USD | 0.115 | 75.887 | 58.704 | +4.26% | +0.44% | 3.72x | 17.4 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 6 | PIEVERSE/USD | 3.8562 | 71.572 | 62.812 | +7.25% | +0.88% | 1.44x | 32.1 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | ZEC/USD | 687.41 | 59.769 | 59.218 | +1.02% | -0.36% | 1.24x | 5.8 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | BLESS/USD | 0.009669 | 57.690 | 45.913 | +3.24% | +0.84% | 1.76x | 15.6 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 9 | LINK/USD | 7.93653 | 56.490 | 47.708 | +0.44% | +0.10% | 1.83x | 4.3 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 10 | BCH/USD | 185.79 | 54.540 | 39.890 | +1.14% | -0.07% | 103.16x | 4.3 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | MODERATE 57/100 | HIGH 66/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.4796 | 44.333 | 38.877 | +1.17% | -0.56% | 1.83x | 10.9 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 12 | EIGEN/USD | 0.0864 | 39.388 | 37.367 | +2.25% | -2.60% | 2.93x | 23.2 | 2026-12-20T14:21:27.633150+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.209 | 31.974 | +2.67% | 1.60x |
| 2 | NIGHT/USD | 80.585 | 0.04174 | +1.19% | 1.66x |
| 3 | PONS/USD | 73.369 | 0.1672 | +0.73% | 2.19x |
| 4 | PIEVERSE/USD | 62.812 | 3.8562 | +0.88% | 1.44x |
| 5 | ALGO/USD | 60.782 | 0.10786 | +0.32% | 6.72x |
| 6 | ZEC/USD | 59.218 | 687.41 | -0.36% | 1.24x |
| 7 | ARB/USD | 58.704 | 0.115 | +0.44% | 3.72x |
| 8 | LINK/USD | 47.708 | 7.93653 | +0.10% | 1.83x |
| 9 | BLESS/USD | 45.913 | 0.009669 | +0.84% | 1.76x |
| 10 | BCH/USD | 39.890 | 185.79 | -0.07% | 103.16x |
| 11 | PEARL/USD | 38.877 | 1.4796 | -0.56% | 1.83x |
| 12 | EIGEN/USD | 37.367 | 0.0864 | -2.60% | 2.93x |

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

- Persisted scans: 4789; predictions: 47109; observations: 2893713.
- Matured sampled outcomes across 1/6/24/48h: 139087; gap abstentions: 45777. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50636022355 · **Generation:** 4789 · **Legacy run:** 50636022355
**Main quote time:** 2026-12-20T14:21:34.251142+00:00 · **Legacy report time:** 2026-12-20T14:22:03.340399+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.974 | 113.56 | +2.67% | 1.60x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.04174 | 93.18 | +1.19% | 1.66x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD ⭐ | 0.1672 | 88.86 | +0.73% | 2.19x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 4 | ALGO/USD ⭐ | 0.10786 | 77.36 | +0.32% | 6.72x | STRONG 99/100 | HIGH 61/100 | Consider small entry |
| 5 | ARB/USD ⭐ | 0.115 | 75.89 | +0.44% | 3.72x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 6 | PIEVERSE/USD ⭐ | 3.8562 | 71.57 | +0.88% | 1.44x | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 7 | ZEC/USD | 687.41 | 59.77 | -0.36% | 1.24x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | BLESS/USD ⭐ | 0.009669 | 57.69 | +0.84% | 1.76x | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 9 | LINK/USD ⭐ | 7.93653 | 56.49 | +0.10% | 1.83x | STRONG 73/100 | HIGH 55/100 | Watch |
| 10 | BCH/USD | 185.79 | 54.54 | -0.07% | 103.16x | MODERATE 57/100 | HIGH 66/100 | Watch |
| 11 | PEARL/USD | 1.4796 | 44.33 | -0.56% | 1.83x | WEAK 37/100 | VERY_HIGH 72/100 | Watch |
| 12 | EIGEN/USD | 0.0864 | 39.39 | -2.60% | 2.93x | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 31.977 | 95.40 | +2.67% | 1.60x | 10190 | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | ARB/USD ⭐ | 0.115 | 83.82 | +0.44% | 3.72x | 2636 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | NIGHT/USD ⭐ | 0.04169 | 82.45 | +1.19% | 1.66x | 14794 | STRONG 91/100 | HIGH 61/100 | Consider small entry |
| 4 | PONS/USD ⭐ | 0.1672 | 80.73 | +0.73% | 2.19x | 4158 | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 5 | PIEVERSE/USD ⭐ | 3.8562 | 76.71 | +0.88% | 1.44x | 3414 | STRONG 88/100 | HIGH 66/100 | Watch |
| 6 | ALGO/USD ⭐ | 0.10769 | 75.89 | +0.32% | 6.72x | 7412 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | BLESS/USD ⭐ | 0.009669 | 53.76 | +0.84% | 1.76x | 1050 | STRONG 77/100 | VERY_HIGH 73/100 | Watch |
| 8 | SOL/USD | 60.44 | 53.08 | +0.10% | 1.13x | 28475 | MODERATE 52/100 | HIGH 62/100 | Watch |
| 9 | LINK/USD ⭐ | 7.93653 | 47.11 | +0.10% | 1.83x | 5221 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, NIGHT/USD, PONS/USD, ALGO/USD, ARB/USD, PIEVERSE/USD, BLESS/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
