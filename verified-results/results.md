# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T18:29:28.809316+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47173448087
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** bad33a0b78e7887e1f37d529213666b19f0a209b (atomic ledger/results publication)
**Ledger generation:** 2894 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 3.3255 | 97.553 | 95.849 | +5.86% | -1.39% | 1.86x | 0.3 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | MODERATE 69/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | TRUMP/USD | 0.8191 | 80.512 | 73.995 | +5.61% | -1.70% | 2.94x | 12.2 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 3 | NIGHT/USD | 0.04941 | 73.860 | 77.679 | +3.63% | -0.94% | 1.09x | 2.0 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PAXG/USD | 3724.67 | 63.218 | 72.282 | +2.63% | -0.19% | 0.19x | 2.2 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | XAUT/USD | 3724.3 | 55.789 | 60.624 | +2.54% | -0.16% | 0.59x | 0.3 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | INJ/USD | 6.081 | 53.209 | 59.322 | +0.95% | -1.81% | 1.29x | 3.3 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 37/100 | HIGH 65/100 | Do nothing | WATCH |
| 7 | MORPHO/USD | 1.58481 | 51.321 | 46.473 | +2.65% | -1.19% | 2.08x | 16.2 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | SHX/USD | 0.003347 | 45.858 | 49.148 | +4.59% | -1.59% | 1.46x | 29.9 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 9 | XPL/USD | 0.04591 | 45.814 | 36.415 | +1.01% | -1.12% | 7.00x | 8.7 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | TRIA/USD | 0.00252 | 32.354 | 44.090 | +4.74% | -2.75% | 1.20x | 39.8 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 11/100 | EXTREME 96/100 | Do nothing | WATCH |
| 11 | BAT/USD | 0.07134 | 25.552 | 33.710 | +0.72% | -1.93% | 1.15x | 7.0 | 2026-12-03T18:29:24.167441+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 95.849 | 3.3255 | -1.39% | 1.86x |
| 2 | NIGHT/USD | 77.679 | 0.04941 | -0.94% | 1.09x |
| 3 | TRUMP/USD | 73.995 | 0.8191 | -1.70% | 2.94x |
| 4 | PAXG/USD | 72.282 | 3724.67 | -0.19% | 0.19x |
| 5 | XAUT/USD | 60.624 | 3724.3 | -0.16% | 0.59x |
| 6 | INJ/USD | 59.322 | 6.081 | -1.81% | 1.29x |
| 7 | SHX/USD | 49.148 | 0.003347 | -1.59% | 1.46x |
| 8 | MORPHO/USD | 46.473 | 1.58481 | -1.19% | 2.08x |
| 9 | TRIA/USD | 44.090 | 0.00252 | -2.75% | 1.20x |
| 10 | XPL/USD | 36.415 | 0.04591 | -1.12% | 7.00x |
| 11 | BAT/USD | 33.710 | 0.07134 | -1.93% | 1.15x |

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

- Persisted scans: 2894; predictions: 26427; observations: 1755407.
- Matured sampled outcomes across 1/6/24/48h: 73119; gap abstentions: 27987. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47173448087 · **Generation:** 2894 · **Legacy run:** 47173448087
**Main quote time:** 2026-12-03T18:29:28.809316+00:00 · **Legacy report time:** 2026-12-03T18:30:12.497349+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 3.3255 | 97.55 | -1.39% | 1.86x | MODERATE 69/100 | HIGH 65/100 | Do nothing |
| 2 | TRUMP/USD ⭐ | 0.8191 | 80.51 | -1.70% | 2.94x | STRONG 75/100 | VERY_HIGH 71/100 | Do nothing |
| 3 | NIGHT/USD | 0.04941 | 73.86 | -0.94% | 1.09x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 4 | PAXG/USD | 3724.67 | 63.22 | -0.19% | 0.19x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 5 | XAUT/USD | 3724.3 | 55.79 | -0.16% | 0.59x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | INJ/USD | 6.081 | 53.21 | -1.81% | 1.29x | WEAK 37/100 | HIGH 65/100 | Do nothing |
| 7 | MORPHO/USD | 1.58481 | 51.32 | -1.19% | 2.08x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 8 | SHX/USD | 0.003347 | 45.86 | -1.59% | 1.46x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 9 | XPL/USD | 0.04591 | 45.81 | -1.12% | 7.00x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 10 | TRIA/USD | 0.00252 | 32.35 | -2.75% | 1.20x | WEAK 11/100 | EXTREME 96/100 | Do nothing |
| 11 | BAT/USD | 0.07134 | 25.55 | -1.93% | 1.15x | WEAK 23/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 874.05 | 92.16 | +1.42% | 1.70x | 84560 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | TRUMP/USD ⭐ | 0.8208 | 83.47 | +0.63% | 2.27x | 7213 | STRONG 97/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** TRUMP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
