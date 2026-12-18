# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T15:47:23.457349+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50328950113
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 29e223df382abf06fe343c2243af0cac5e529fb7 (atomic ledger/results publication)
**Ledger generation:** 4598 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.1041 | 78.187 | 61.769 | +7.39% | +0.28% | 2.69x | 31.0 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | STRONG 84/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | HYPE/USD | 64.36 | 74.203 | 74.163 | +2.96% | -0.14% | 1.07x | 3.1 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 3 | VVV/USD | 27.482 | 73.940 | 82.602 | +5.35% | -0.23% | 0.25x | 11.7 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ETH/USD | 1478.07 | 71.152 | 75.760 | +2.97% | -0.07% | 0.57x | 0.1 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | LINK/USD | 7.72481 | 69.788 | 74.385 | +3.70% | +0.02% | 0.53x | 7.8 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | MON/USD | 0.00833 | 66.343 | 72.369 | +4.52% | -0.59% | 0.69x | 24.0 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 28/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | NEAR/USD | 2.2878 | 65.159 | 71.679 | +2.60% | +0.16% | 0.27x | 3.1 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5713 | 63.067 | 70.810 | +2.38% | -0.05% | 0.25x | 1.7 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | VELO/USD | 0.001526 | 60.320 | 65.599 | +9.63% | +0.46% | 0.24x | 26.2 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | CC/USD | 0.07489 | 59.893 | 53.947 | +2.32% | +0.08% | 1.55x | 4.0 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | MODERATE 65/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0464032 | 54.678 | 61.226 | +1.71% | -0.31% | 0.50x | 4.7 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | XBT/USD | 44992.5 | 52.610 | 58.395 | +0.49% | -0.42% | 0.63x | 0.0 | 2026-12-18T15:47:14.732412+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 82.602 | 27.482 | -0.23% | 0.25x |
| 2 | ETH/USD | 75.760 | 1478.07 | -0.07% | 0.57x |
| 3 | LINK/USD | 74.385 | 7.72481 | +0.02% | 0.53x |
| 4 | HYPE/USD | 74.163 | 64.36 | -0.14% | 1.07x |
| 5 | MON/USD | 72.369 | 0.00833 | -0.59% | 0.69x |
| 6 | NEAR/USD | 71.679 | 2.2878 | +0.16% | 0.27x |
| 7 | SUI/USD | 70.810 | 0.5713 | -0.05% | 0.25x |
| 8 | VELO/USD | 65.599 | 0.001526 | +0.46% | 0.24x |
| 9 | RIVER/USD | 61.769 | 1.1041 | +0.28% | 2.69x |
| 10 | XDG/USD | 61.226 | 0.0464032 | -0.31% | 0.50x |
| 11 | XBT/USD | 58.395 | 44992.5 | -0.42% | 0.63x |
| 12 | CC/USD | 53.947 | 0.07489 | +0.08% | 1.55x |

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

- Persisted scans: 4598; predictions: 45040; observations: 2778736.
- Matured sampled outcomes across 1/6/24/48h: 134582; gap abstentions: 41626. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50328950113 · **Generation:** 4598 · **Legacy run:** 50328950113
**Main quote time:** 2026-12-18T15:47:23.457349+00:00 · **Legacy report time:** 2026-12-18T15:48:00.345429+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.1041 | 78.19 | +0.28% | 2.69x | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 2 | HYPE/USD | 64.36 | 74.20 | -0.14% | 1.07x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 3 | VVV/USD | 27.482 | 73.94 | -0.23% | 0.25x | WEAK 37/100 | VERY_HIGH 82/100 | Watch |
| 4 | ETH/USD | 1478.07 | 71.15 | -0.07% | 0.57x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | LINK/USD | 7.72481 | 69.79 | +0.02% | 0.53x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 6 | MON/USD | 0.00833 | 66.34 | -0.59% | 0.69x | WEAK 28/100 | EXTREME 88/100 | Do nothing |
| 7 | NEAR/USD | 2.2878 | 65.16 | +0.16% | 0.27x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD | 0.5713 | 63.07 | -0.05% | 0.25x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 9 | VELO/USD | 0.001526 | 60.32 | +0.46% | 0.24x | MODERATE 50/100 | EXTREME 87/100 | Do nothing |
| 10 | CC/USD ⭐ | 0.07489 | 59.89 | +0.08% | 1.55x | STRONG 75/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD | 0.0464032 | 54.68 | -0.31% | 0.50x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | XBT/USD | 44992.5 | 52.61 | -0.42% | 0.63x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.1041 | 78.97 | +0.28% | 2.69x | 3331 | STRONG 94/100 | VERY_HIGH 72/100 | Watch |
| 2 | CC/USD ⭐ | 0.07487 | 70.14 | +0.08% | 1.55x | 7490 | STRONG 80/100 | HIGH 55/100 | Watch |

**Same-run overlap:** RIVER/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
