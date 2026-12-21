# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T10:23:00.345510+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50778983704
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b3f54eda49616bc12235445b3ab8fbd32d1269ed (atomic ledger/results publication)
**Ledger generation:** 4872 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUST/USD | 0.08605 | 90.143 | 67.353 | +7.68% | +1.56% | 4.13x | 24.4 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | STRONG 90/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 3.8771 | 62.682 | 48.107 | +2.90% | -0.09% | 4.51x | 11.3 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | DRIFT/USD | 0.006447 | 61.139 | 62.844 | +9.25% | +1.02% | 0.32x | 26.4 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 4 | PROS/USD | 0.6838 | 45.585 | 37.084 | +2.46% | +0.67% | 1.52x | 24.9 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04576 | 44.177 | 46.598 | +2.65% | -0.13% | 0.82x | 6.6 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | UNI/USD | 4.4245 | 36.623 | 39.913 | +0.38% | -0.35% | 0.85x | 6.1 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | WEAK 23/100 | HIGH 68/100 | Do nothing | WATCH |
| 7 | INJ/USD | 4.953 | 36.273 | 40.385 | +1.08% | +0.20% | 0.49x | 6.1 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | AUD/USD | 0.64858 | 31.175 | 38.910 | +0.34% | +0.09% | 0.18x | 1.1 | 2026-12-21T10:22:56.498828+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 67.353 | 0.08605 | +1.56% | 4.13x |
| 2 | DRIFT/USD | 62.844 | 0.006447 | +1.02% | 0.32x |
| 3 | PIEVERSE/USD | 48.107 | 3.8771 | -0.09% | 4.51x |
| 4 | SKY/USD | 46.598 | 0.04576 | -0.13% | 0.82x |
| 5 | INJ/USD | 40.385 | 4.953 | +0.20% | 0.49x |
| 6 | UNI/USD | 39.913 | 4.4245 | -0.35% | 0.85x |
| 7 | AUD/USD | 38.910 | 0.64858 | +0.09% | 0.18x |
| 8 | PROS/USD | 37.084 | 0.6838 | +0.67% | 1.52x |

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

- Persisted scans: 4872; predictions: 47746; observations: 2943808.
- Matured sampled outcomes across 1/6/24/48h: 140830; gap abstentions: 47184. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50778983704 · **Generation:** 4872 · **Legacy run:** 50778983704
**Main quote time:** 2026-12-21T10:23:00.345510+00:00 · **Legacy report time:** 2026-12-21T10:23:42.156707+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08605 | 90.14 | +1.56% | 4.13x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 2 | PIEVERSE/USD | 3.8771 | 62.68 | -0.09% | 4.51x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 3 | DRIFT/USD | 0.006447 | 61.14 | +1.02% | 0.32x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 4 | PROS/USD ⭐ | 0.6838 | 45.59 | +0.67% | 1.52x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 5 | SKY/USD | 0.04576 | 44.18 | -0.13% | 0.82x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | UNI/USD | 4.4245 | 36.62 | -0.35% | 0.85x | WEAK 23/100 | HIGH 68/100 | Do nothing |
| 7 | INJ/USD | 4.953 | 36.27 | +0.20% | 0.49x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 8 | AUD/USD | 0.64858 | 31.18 | +0.09% | 0.18x | WEAK 36/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRUST/USD ⭐ | 0.08618 | 85.41 | +1.56% | 4.13x | 3284 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.6862 | 61.26 | +0.67% | 1.52x | 5503 | STRONG 71/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** TRUST/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
