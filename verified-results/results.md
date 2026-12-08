# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-08T19:34:08.915909+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48142656350
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88c7b865e59c870a6296451a27b0d7b7edc41c0a (atomic ledger/results publication)
**Ledger generation:** 3444 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 591; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ANTS/USD | 0.3041 | 112.192 | 73.215 | +10.38% | +4.80% | 4.66x | 9.9 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | XMR/USD | 338.05 | 91.650 | 96.445 | +7.03% | -0.84% | 0.94x | 7.1 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 3 | AAVE/USD | 90.47 | 89.382 | 81.800 | +6.59% | -0.18% | 1.85x | 6.6 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.3388 | 72.077 | 67.620 | +7.44% | +0.16% | 1.37x | 24.6 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0487061 | 69.795 | 55.544 | +0.34% | -0.15% | 4.40x | 0.4 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 6 | ZEC/USD | 757.98 | 68.269 | 69.331 | +2.48% | +0.12% | 0.84x | 6.1 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 7 | XDC/USD | 0.02569 | 66.108 | 62.049 | +4.52% | -0.16% | 1.48x | 11.7 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | BILL/USD | 0.00413 | 64.750 | 70.782 | +9.46% | -0.89% | 0.84x | 12.1 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | PEPE/USD | 3.724e-06 | 63.046 | 71.784 | +3.73% | -0.24% | 0.25x | 2.7 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | HYPE/USD | 59.3 | 62.745 | 71.729 | +2.63% | -0.44% | 0.32x | 3.4 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XRP/USD | 0.7932 | 62.054 | 60.253 | +0.81% | -0.24% | 1.30x | 0.9 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 12 | AKT/USD | 0.4177 | 57.693 | 46.900 | +2.23% | -0.12% | 2.14x | 2.4 | 2026-12-08T19:34:02.824690+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 96.445 | 338.05 | -0.84% | 0.94x |
| 2 | AAVE/USD | 81.800 | 90.47 | -0.18% | 1.85x |
| 3 | ANTS/USD | 73.215 | 0.3041 | +4.80% | 4.66x |
| 4 | PEPE/USD | 71.784 | 3.724e-06 | -0.24% | 0.25x |
| 5 | HYPE/USD | 71.729 | 59.3 | -0.44% | 0.32x |
| 6 | BILL/USD | 70.782 | 0.00413 | -0.89% | 0.84x |
| 7 | ZEC/USD | 69.331 | 757.98 | +0.12% | 0.84x |
| 8 | PIEVERSE/USD | 67.620 | 4.3388 | +0.16% | 1.37x |
| 9 | XDC/USD | 62.049 | 0.02569 | -0.16% | 1.48x |
| 10 | XRP/USD | 60.253 | 0.7932 | -0.24% | 1.30x |
| 11 | XDG/USD | 55.544 | 0.0487061 | -0.15% | 4.40x |
| 12 | AKT/USD | 46.900 | 0.4177 | -0.12% | 2.14x |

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

- Persisted scans: 3444; predictions: 32248; observations: 2088455.
- Matured sampled outcomes across 1/6/24/48h: 91807; gap abstentions: 34770. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48142656350 · **Generation:** 3444 · **Legacy run:** 48142656350
**Main quote time:** 2026-12-08T19:34:08.915909+00:00 · **Legacy report time:** 2026-12-08T19:34:43.433942+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3041 | 112.19 | +4.80% | 4.66x | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | XMR/USD | 338.05 | 91.65 | -0.84% | 0.94x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 3 | AAVE/USD | 90.47 | 89.38 | -0.18% | 1.85x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 4.3388 | 72.08 | +0.16% | 1.37x | STRONG 71/100 | VERY_HIGH 72/100 | Watch |
| 5 | XDG/USD | 0.0487061 | 69.80 | -0.15% | 4.40x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 6 | ZEC/USD | 757.98 | 68.27 | +0.12% | 0.84x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 7 | XDC/USD | 0.02569 | 66.11 | -0.16% | 1.48x | MODERATE 48/100 | VERY_HIGH 72/100 | Watch |
| 8 | BILL/USD | 0.00413 | 64.75 | -0.89% | 0.84x | WEAK 32/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | PEPE/USD | 3.724e-06 | 63.05 | -0.24% | 0.25x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 10 | HYPE/USD | 59.3 | 62.74 | -0.44% | 0.32x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 11 | XRP/USD | 0.7932 | 62.05 | -0.24% | 1.30x | WEAK 41/100 | HIGH 61/100 | Watch |
| 12 | AKT/USD | 0.4177 | 57.69 | -0.12% | 2.14x | MODERATE 59/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ANTS/USD ⭐ | 0.3041 | 87.89 | +4.80% | 4.66x | 10651 | STRONG 99/100 | VERY_HIGH 82/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 4.3141 | 72.58 | +0.16% | 1.37x | 2363 | MODERATE 66/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** ANTS/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
