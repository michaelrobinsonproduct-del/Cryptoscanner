# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T21:52:36.877407+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50684008303
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a928ce1df619521fb24a8fcc803038193ee26758 (atomic ledger/results publication)
**Ledger generation:** 4821 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10972 | 93.509 | 83.332 | +5.02% | -0.96% | 10.43x | 8.2 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.04096 | 90.453 | 76.549 | +5.00% | -0.22% | 3.06x | 2.4 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 3 | VVV/USD | 31.754 | 87.025 | 95.581 | +11.13% | -0.96% | 0.63x | 8.8 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6592 | 79.166 | 77.021 | +9.79% | +0.12% | 1.15x | 1.5 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | MODERATE 65/100 | HIGH 67/100 | Watch | WATCH |
| 5 | APR/USD | 0.02284 | 78.646 | 71.856 | +8.09% | +0.79% | 1.28x | 8.8 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 6 | GEN/USD | 0.02514 | 71.341 | 51.120 | +4.97% | +1.04% | 8.90x | 31.9 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | STRONG 81/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PIEVERSE/USD | 3.8757 | 70.681 | 74.222 | +7.79% | -0.09% | 0.69x | 9.8 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | HYPE/USD | 66.94 | 69.521 | 57.495 | +0.68% | -0.59% | 6.08x | 4.5 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 388.25 | 68.016 | 65.179 | +2.08% | -0.56% | 1.56x | 8.8 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PONS/USD | 0.1544 | 43.888 | 31.467 | +0.39% | -0.52% | 2.99x | 6.5 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | MODERATE 52/100 | HIGH 66/100 | Watch | WATCH |
| 11 | VET/USD | 0.004641 | 32.760 | 35.119 | +1.73% | -0.13% | 0.83x | 19.4 | 2026-12-20T21:52:32.091905+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.581 | 31.754 | -0.96% | 0.63x |
| 2 | ALGO/USD | 83.332 | 0.10972 | -0.96% | 10.43x |
| 3 | PROS/USD | 77.021 | 0.6592 | +0.12% | 1.15x |
| 4 | NIGHT/USD | 76.549 | 0.04096 | -0.22% | 3.06x |
| 5 | PIEVERSE/USD | 74.222 | 3.8757 | -0.09% | 0.69x |
| 6 | APR/USD | 71.856 | 0.02284 | +0.79% | 1.28x |
| 7 | XMR/USD | 65.179 | 388.25 | -0.56% | 1.56x |
| 8 | HYPE/USD | 57.495 | 66.94 | -0.59% | 6.08x |
| 9 | GEN/USD | 51.120 | 0.02514 | +1.04% | 8.90x |
| 10 | VET/USD | 35.119 | 0.004641 | -0.13% | 0.83x |
| 11 | PONS/USD | 31.467 | 0.1544 | -0.52% | 2.99x |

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

- Persisted scans: 4821; predictions: 47442; observations: 2913009.
- Matured sampled outcomes across 1/6/24/48h: 140148; gap abstentions: 46062. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50684008303 · **Generation:** 4821 · **Legacy run:** 50684008303
**Main quote time:** 2026-12-20T21:52:36.877407+00:00 · **Legacy report time:** 2026-12-20T21:53:16.139223+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10972 | 93.51 | -0.96% | 10.43x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | NIGHT/USD | 0.04096 | 90.45 | -0.22% | 3.06x | STRONG 75/100 | HIGH 61/100 | Watch |
| 3 | VVV/USD | 31.754 | 87.02 | -0.96% | 0.63x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 4 | PROS/USD ⭐ | 0.6592 | 79.17 | +0.12% | 1.15x | STRONG 75/100 | HIGH 67/100 | Watch |
| 5 | APR/USD ⭐ | 0.02284 | 78.65 | +0.79% | 1.28x | STRONG 84/100 | HIGH 67/100 | Watch |
| 6 | GEN/USD ⭐ | 0.02514 | 71.34 | +1.04% | 8.90x | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 7 | PIEVERSE/USD | 3.8757 | 70.68 | -0.09% | 0.69x | WEAK 40/100 | VERY_HIGH 81/100 | Watch |
| 8 | HYPE/USD | 66.94 | 69.52 | -0.59% | 6.08x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 388.25 | 68.02 | -0.56% | 1.56x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | PONS/USD | 0.1544 | 43.89 | -0.52% | 2.99x | MODERATE 52/100 | HIGH 66/100 | Watch |
| 11 | VET/USD | 0.004641 | 32.76 | -0.13% | 0.83x | WEAK 16/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD ⭐ | 0.02514 | 82.50 | +1.04% | 8.90x | 2915 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 2 | PROS/USD ⭐ | 0.6589 | 72.64 | +0.12% | 1.15x | 5941 | STRONG 71/100 | HIGH 67/100 | Watch |
| 3 | APR/USD ⭐ | 0.02279 | 60.02 | +0.79% | 1.28x | 933 | STRONG 75/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PROS/USD, APR/USD, GEN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
