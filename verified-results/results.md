# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T05:21:30.882322+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48719176297
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6ad4cd3c429a1e43cc69f9fd54902c15e6a384f5 (atomic ledger/results publication)
**Ledger generation:** 3762 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XLM/USD | 0.12214 | 76.748 | 77.336 | +4.13% | +1.17% | 0.35x | 7.2 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.10026 | 69.461 | 74.826 | +3.83% | +0.20% | 0.36x | 14.0 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04161 | 62.363 | 54.117 | +0.92% | +0.36% | 1.64x | 2.4 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 4 | LTC/USD | 36.46 | 54.773 | 61.981 | +1.19% | +0.08% | 0.24x | 2.7 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XMR/USD | 347.25 | 49.880 | 52.572 | +1.10% | -1.24% | 1.35x | 13.5 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.1026 | 45.958 | 52.045 | +2.29% | -0.18% | 0.48x | 6.1 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SUI/USD | 0.5736 | 45.935 | 53.291 | +0.60% | -0.38% | 0.46x | 1.7 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | RIVER/USD | 0.6709 | 44.855 | 54.093 | +3.87% | -0.71% | 0.43x | 7.4 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 9 | DGAI/USD | 0.76679 | 43.387 | 44.693 | +1.22% | -0.32% | 1.03x | 16.3 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | XDG/USD | 0.0472394 | 39.812 | 46.606 | +0.73% | -0.19% | 0.42x | 1.1 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | ADA/USD | 0.125012 | 38.492 | 42.577 | +0.59% | -0.22% | 0.70x | 4.2 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | ATOM/USD | 0.9991 | 36.679 | 29.452 | +0.57% | -0.11% | 1.78x | 11.0 | 2026-12-11T05:21:22.597776+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XLM/USD | 77.336 | 0.12214 | +1.17% | 0.35x |
| 2 | ALGO/USD | 74.826 | 0.10026 | +0.20% | 0.36x |
| 3 | LTC/USD | 61.981 | 36.46 | +0.08% | 0.24x |
| 4 | NIGHT/USD | 54.117 | 0.04161 | +0.36% | 1.64x |
| 5 | RIVER/USD | 54.093 | 0.6709 | -0.71% | 0.43x |
| 6 | SUI/USD | 53.291 | 0.5736 | -0.38% | 0.46x |
| 7 | XMR/USD | 52.572 | 347.25 | -1.24% | 1.35x |
| 8 | CAP/USD | 52.045 | 0.1026 | -0.18% | 0.48x |
| 9 | XDG/USD | 46.606 | 0.0472394 | -0.19% | 0.42x |
| 10 | DGAI/USD | 44.693 | 0.76679 | -0.32% | 1.03x |
| 11 | ADA/USD | 42.577 | 0.125012 | -0.22% | 0.70x |
| 12 | ATOM/USD | 29.452 | 0.9991 | -0.11% | 1.78x |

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

- Persisted scans: 3762; predictions: 35398; observations: 2277491.
- Matured sampled outcomes across 1/6/24/48h: 100695; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 687 (sampled only; not a success-rate estimate).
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

**Writer:** 48719176297 · **Generation:** 3762 · **Legacy run:** 48719176297
**Main quote time:** 2026-12-11T05:21:30.882322+00:00 · **Legacy report time:** 2026-12-11T05:22:09.326378+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XLM/USD | 0.12214 | 76.75 | +1.17% | 0.35x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 2 | ALGO/USD | 0.10026 | 69.46 | +0.20% | 0.36x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.04161 | 62.36 | +0.36% | 1.64x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 4 | LTC/USD | 36.46 | 54.77 | +0.08% | 0.24x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 5 | XMR/USD | 347.25 | 49.88 | -1.24% | 1.35x | WEAK 40/100 | VERY_HIGH 71/100 | Do nothing |
| 6 | CAP/USD | 0.1026 | 45.96 | -0.18% | 0.48x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SUI/USD | 0.5736 | 45.94 | -0.38% | 0.46x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | RIVER/USD | 0.6709 | 44.86 | -0.71% | 0.43x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 9 | DGAI/USD | 0.76679 | 43.39 | -0.32% | 1.03x | WEAK 27/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | XDG/USD | 0.0472394 | 39.81 | -0.19% | 0.42x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | ADA/USD | 0.125012 | 38.49 | -0.22% | 0.70x | WEAK 24/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | ATOM/USD | 0.9991 | 36.68 | -0.11% | 1.78x | WEAK 33/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04157 | 57.05 | +0.36% | 1.64x | 28635 | STRONG 84/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
