# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T08:47:46.956759+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50762871629
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ff56e807ed1bd9eb4c770457389a2c1f3a1eb91c (atomic ledger/results publication)
**Ledger generation:** 4864 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.02727 | 59.881 | 65.378 | +7.28% | -0.44% | 0.67x | 25.7 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | WEAK 25/100 | EXTREME 93/100 | Do nothing | WATCH |
| 2 | FIGHT/USD | 0.03714 | 58.219 | 41.348 | +2.60% | +0.90% | 2.24x | 18.9 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | STRONG 79/100 | HIGH 66/100 | Watch | WATCH |
| 3 | INJ/USD | 5.059 | 55.005 | 54.873 | +3.24% | -0.16% | 1.09x | 7.9 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | AKE/USD | 0.00040236 | 47.512 | 28.849 | +1.61% | +1.44% | 2.14x | 29.1 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 5 | UNI/USD | 4.4375 | 34.326 | 40.624 | +0.67% | +0.09% | 0.33x | 7.4 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DCR/USD | 7.468 | 26.558 | 29.858 | +0.34% | -0.51% | 0.92x | 8.0 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 7 | PIEVERSE/USD | 3.8142 | 25.227 | 27.604 | +1.23% | +0.15% | 0.69x | 29.0 | 2026-12-21T08:47:42.427578+00:00 | Not calibrated | WEAK 23/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GEN/USD | 65.378 | 0.02727 | -0.44% | 0.67x |
| 2 | INJ/USD | 54.873 | 5.059 | -0.16% | 1.09x |
| 3 | FIGHT/USD | 41.348 | 0.03714 | +0.90% | 2.24x |
| 4 | UNI/USD | 40.624 | 4.4375 | +0.09% | 0.33x |
| 5 | DCR/USD | 29.858 | 7.468 | -0.51% | 0.92x |
| 6 | AKE/USD | 28.849 | 0.00040236 | +1.44% | 2.14x |
| 7 | PIEVERSE/USD | 27.604 | 3.8142 | +0.15% | 0.69x |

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

- Persisted scans: 4864; predictions: 47692; observations: 2938977.
- Matured sampled outcomes across 1/6/24/48h: 140749; gap abstentions: 47038. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50762871629 · **Generation:** 4864 · **Legacy run:** 50762871629
**Main quote time:** 2026-12-21T08:47:46.956759+00:00 · **Legacy report time:** 2026-12-21T08:48:31.392162+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02727 | 59.88 | -0.44% | 0.67x | WEAK 25/100 | EXTREME 93/100 | Do nothing |
| 2 | FIGHT/USD ⭐ | 0.03714 | 58.22 | +0.90% | 2.24x | STRONG 89/100 | HIGH 66/100 | Consider small entry |
| 3 | INJ/USD | 5.059 | 55.00 | -0.16% | 1.09x | WEAK 38/100 | VERY_HIGH 73/100 | Watch |
| 4 | AKE/USD ⭐ | 0.00040236 | 47.51 | +1.44% | 2.14x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 5 | UNI/USD | 4.4375 | 34.33 | +0.09% | 0.33x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 6 | DCR/USD | 7.468 | 26.56 | -0.51% | 0.92x | WEAK 18/100 | VERY_HIGH 80/100 | Do nothing |
| 7 | PIEVERSE/USD | 3.8142 | 25.23 | +0.15% | 0.69x | WEAK 23/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD ⭐ | 0.03714 | 54.47 | +0.90% | 2.24x | 1690 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 2 | AKE/USD ⭐ | 0.00040236 | 51.50 | +1.44% | 2.14x | 6010 | STRONG 81/100 | VERY_HIGH 72/100 | Watch |
| 3 | TAO/USD | 169.5384 | 47.36 | +0.38% | 6.45x | 7756 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** FIGHT/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
