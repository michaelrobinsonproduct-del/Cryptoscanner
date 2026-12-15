# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T14:48:48.095974+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49566680957
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c9fd3ce612cb134bf1a9b1afa007d3d7fc997cf2 (atomic ledger/results publication)
**Ledger generation:** 4257 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CAP/USD | 0.141653 | 98.112 | 68.459 | +10.29% | +2.93% | 2.60x | 34.2 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ALGO/USD | 0.09829 | 93.931 | 94.916 | +8.01% | +0.63% | 0.59x | 10.2 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | CC/USD | 0.07452 | 81.369 | 79.394 | +6.53% | +0.77% | 0.81x | 8.0 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 4 | TAO/USD | 147.0504 | 77.647 | 64.350 | +1.88% | -0.34% | 2.97x | 7.6 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5342 | 64.176 | 71.600 | +5.49% | -1.12% | 0.82x | 5.9 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.03528 | 63.527 | 64.298 | +2.53% | -0.84% | 1.34x | 5.7 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 7 | QNT/USD | 115.7 | 62.953 | 71.360 | +4.06% | -0.63% | 0.47x | 8.6 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | INJ/USD | 4.794 | 62.422 | 65.117 | +3.70% | -0.04% | 0.75x | 6.3 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 9 | MON/USD | 0.00759 | 59.315 | 65.005 | +4.40% | -0.53% | 0.69x | 13.2 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | PONS/USD | 0.1419 | 58.175 | 64.732 | +5.82% | -0.83% | 0.76x | 14.1 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 29/100 | EXTREME 86/100 | Do nothing | WATCH |
| 11 | XRP/USD | 0.749 | 57.654 | 57.932 | +0.49% | -0.13% | 1.04x | 0.9 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 12 | HYPE/USD | 61.47 | 56.368 | 59.692 | +0.90% | -0.07% | 0.70x | 3.3 | 2026-12-15T14:48:37.138844+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.916 | 0.09829 | +0.63% | 0.59x |
| 2 | CC/USD | 79.394 | 0.07452 | +0.77% | 0.81x |
| 3 | PEARL/USD | 71.600 | 1.5342 | -1.12% | 0.82x |
| 4 | QNT/USD | 71.360 | 115.7 | -0.63% | 0.47x |
| 5 | CAP/USD | 68.459 | 0.141653 | +2.93% | 2.60x |
| 6 | INJ/USD | 65.117 | 4.794 | -0.04% | 0.75x |
| 7 | MON/USD | 65.005 | 0.00759 | -0.53% | 0.69x |
| 8 | PONS/USD | 64.732 | 0.1419 | -0.83% | 0.76x |
| 9 | TAO/USD | 64.350 | 147.0504 | -0.34% | 2.97x |
| 10 | NIGHT/USD | 64.298 | 0.03528 | -0.84% | 1.34x |
| 11 | HYPE/USD | 59.692 | 61.47 | -0.07% | 0.70x |
| 12 | XRP/USD | 57.932 | 0.749 | -0.13% | 1.04x |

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

- Persisted scans: 4257; predictions: 40996; observations: 2574683.
- Matured sampled outcomes across 1/6/24/48h: 121769; gap abstentions: 37636. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49566680957 · **Generation:** 4257 · **Legacy run:** 49566680957
**Main quote time:** 2026-12-15T14:48:48.095974+00:00 · **Legacy report time:** 2026-12-15T14:49:17.147620+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.141653 | 98.11 | +2.93% | 2.60x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ALGO/USD | 0.09829 | 93.93 | +0.63% | 0.59x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 3 | CC/USD | 0.07452 | 81.37 | +0.77% | 0.81x | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | TAO/USD | 147.0504 | 77.65 | -0.34% | 2.97x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | PEARL/USD | 1.5342 | 64.18 | -1.12% | 0.82x | WEAK 37/100 | VERY_HIGH 77/100 | Watch |
| 6 | NIGHT/USD | 0.03528 | 63.53 | -0.84% | 1.34x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 7 | QNT/USD | 115.7 | 62.95 | -0.63% | 0.47x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 8 | INJ/USD | 4.794 | 62.42 | -0.04% | 0.75x | WEAK 36/100 | HIGH 68/100 | Watch |
| 9 | MON/USD | 0.00759 | 59.31 | -0.53% | 0.69x | WEAK 30/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | PONS/USD | 0.1419 | 58.17 | -0.83% | 0.76x | WEAK 29/100 | EXTREME 86/100 | Do nothing |
| 11 | XRP/USD | 0.749 | 57.65 | -0.13% | 1.04x | WEAK 39/100 | HIGH 68/100 | Watch |
| 12 | HYPE/USD | 61.47 | 56.37 | -0.07% | 0.70x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.141529 | 90.74 | +2.93% | 2.60x | 10854 | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 2 | FUN/USD | 0.00933 | 68.01 | +0.32% | 2.35x | 2557 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
