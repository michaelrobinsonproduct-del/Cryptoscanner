# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T04:02:56.661614+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50967955488
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6c97081066750a7d42fe9da614d16652e14a5164 (atomic ledger/results publication)
**Ledger generation:** 4967 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BCH/USD | 184.2 | 80.210 | 64.311 | +4.39% | +0.18% | 5.47x | 8.2 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 619.48 | 69.416 | 66.039 | +1.68% | +0.18% | 1.25x | 1.5 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 3 | XLM/USD | 0.112059 | 66.648 | 51.728 | +0.60% | -0.02% | 3.34x | 1.8 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XBT/USD | 45746.7 | 64.318 | 66.639 | +1.66% | +0.29% | 0.63x | 0.0 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 29.922 | 62.133 | 69.727 | +2.80% | -0.36% | 0.42x | 9.7 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ETH/USD | 1504.81 | 59.040 | 63.937 | +1.28% | +0.11% | 0.46x | 0.1 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ONDO/USD | 0.15103 | 53.801 | 66.572 | +2.27% | -1.40% | 0.42x | 8.6 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | CC/USD | 0.0828 | 52.310 | 55.268 | +3.16% | +0.58% | 0.41x | 4.8 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | LTC/USD | 41.86 | 52.192 | 54.830 | +0.48% | -0.02% | 0.75x | 2.4 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.75634 | 52.000 | 57.120 | +0.36% | +0.03% | 0.47x | 0.8 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5621 | 51.853 | 57.740 | +0.52% | +0.11% | 0.36x | 1.8 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | INJ/USD | 5.08 | 51.369 | 56.502 | +3.57% | +0.22% | 0.38x | 7.9 | 2026-12-22T04:02:48.138277+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 69.727 | 29.922 | -0.36% | 0.42x |
| 2 | XBT/USD | 66.639 | 45746.7 | +0.29% | 0.63x |
| 3 | ONDO/USD | 66.572 | 0.15103 | -1.40% | 0.42x |
| 4 | ZEC/USD | 66.039 | 619.48 | +0.18% | 1.25x |
| 5 | BCH/USD | 64.311 | 184.2 | +0.18% | 5.47x |
| 6 | ETH/USD | 63.937 | 1504.81 | +0.11% | 0.46x |
| 7 | SUI/USD | 57.740 | 0.5621 | +0.11% | 0.36x |
| 8 | XRP/USD | 57.120 | 0.75634 | +0.03% | 0.47x |
| 9 | INJ/USD | 56.502 | 5.08 | +0.22% | 0.38x |
| 10 | CC/USD | 55.268 | 0.0828 | +0.58% | 0.41x |
| 11 | LTC/USD | 54.830 | 41.86 | -0.02% | 0.75x |
| 12 | XLM/USD | 51.728 | 0.112059 | -0.02% | 3.34x |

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

- Persisted scans: 4967; predictions: 48319; observations: 3001184.
- Matured sampled outcomes across 1/6/24/48h: 141905; gap abstentions: 48599. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 995 (sampled only; not a success-rate estimate).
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

**Writer:** 50967955488 · **Generation:** 4967 · **Legacy run:** 50967955488
**Main quote time:** 2026-12-22T04:02:56.661614+00:00 · **Legacy report time:** 2026-12-22T04:03:45.925201+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 184.2 | 80.21 | +0.18% | 5.47x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD ⭐ | 619.48 | 69.42 | +0.18% | 1.25x | STRONG 70/100 | HIGH 62/100 | Watch |
| 3 | XLM/USD | 0.112059 | 66.65 | -0.02% | 3.34x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | XBT/USD | 45746.7 | 64.32 | +0.29% | 0.63x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 29.922 | 62.13 | -0.36% | 0.42x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 6 | ETH/USD | 1504.81 | 59.04 | +0.11% | 0.46x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 7 | ONDO/USD | 0.15103 | 53.80 | -1.40% | 0.42x | WEAK 32/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | CC/USD | 0.0828 | 52.31 | +0.58% | 0.41x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |
| 9 | LTC/USD | 41.86 | 52.19 | -0.02% | 0.75x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | XRP/USD | 0.75634 | 52.00 | +0.03% | 0.47x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | SUI/USD | 0.5621 | 51.85 | +0.11% | 0.36x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | INJ/USD | 5.08 | 51.37 | +0.22% | 0.38x | MODERATE 56/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BCH/USD ⭐ | 183.82 | 85.05 | +0.18% | 5.47x | 2667 | STRONG 98/100 | HIGH 55/100 | Watch |
| 2 | FET/USD | 0.082 | 75.85 | +0.49% | 1.93x | 4272 | STRONG 73/100 | VERY_HIGH 72/100 | Watch |
| 3 | ZEC/USD ⭐ | 619.48 | 72.08 | +0.18% | 1.25x | 23210 | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | DGAI/USD | 0.72488 | 67.47 | +0.71% | 1.14x | 41689 | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** BCH/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
