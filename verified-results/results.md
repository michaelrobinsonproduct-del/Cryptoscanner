# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T06:08:08.605897+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49476166994
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3b6e305e2b02f6ae293e14185eb80068b9c8b1a8 (atomic ledger/results publication)
**Ledger generation:** 4214 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09365 | 75.425 | 58.590 | +2.91% | +0.53% | 2.42x | 10.7 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | MON/USD | 0.00766 | 72.497 | 72.692 | +5.36% | -0.13% | 1.05x | 13.0 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | SAPIEN/USD | 0.04032 | 68.247 | 60.654 | +4.95% | +1.32% | 1.10x | 12.3 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | INJ/USD | 4.779 | 59.238 | 60.338 | +3.37% | +0.04% | 0.87x | 8.4 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 5 | QNT/USD | 115.3 | 57.458 | 64.698 | +3.70% | +0.35% | 0.10x | 11.3 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | ENA/USD | 0.1002 | 55.332 | 38.340 | +0.70% | +0.40% | 3.99x | 20.0 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | STRONG 78/100 | HIGH 61/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5442 | 45.405 | 37.127 | +0.55% | +0.74% | 1.46x | 1.8 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TRUST/USD | 0.08402 | 44.901 | 43.314 | +3.32% | -0.79% | 1.56x | 25.0 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 9 | XAUT/USD | 3675 | 38.690 | 38.269 | +0.77% | +0.02% | 1.03x | 0.3 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 10 | MANTRA/USD | 0.001518 | 6.521 | 18.464 | +0.93% | -3.84% | 1.73x | 39.6 | 2026-12-15T06:08:04.378962+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 72.692 | 0.00766 | -0.13% | 1.05x |
| 2 | QNT/USD | 64.698 | 115.3 | +0.35% | 0.10x |
| 3 | SAPIEN/USD | 60.654 | 0.04032 | +1.32% | 1.10x |
| 4 | INJ/USD | 60.338 | 4.779 | +0.04% | 0.87x |
| 5 | ALGO/USD | 58.590 | 0.09365 | +0.53% | 2.42x |
| 6 | TRUST/USD | 43.314 | 0.08402 | -0.79% | 1.56x |
| 7 | ENA/USD | 38.340 | 0.1002 | +0.40% | 3.99x |
| 8 | XAUT/USD | 38.269 | 3675 | +0.02% | 1.03x |
| 9 | DOT/USD | 37.127 | 0.5442 | +0.74% | 1.46x |
| 10 | MANTRA/USD | 18.464 | 0.001518 | -3.84% | 1.73x |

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

- Persisted scans: 4214; predictions: 40501; observations: 2549174.
- Matured sampled outcomes across 1/6/24/48h: 120900; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 979 (sampled only; not a success-rate estimate).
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

**Writer:** 49476166994 · **Generation:** 4214 · **Legacy run:** 49476166994
**Main quote time:** 2026-12-15T06:08:08.605897+00:00 · **Legacy report time:** 2026-12-15T06:08:39.009284+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09365 | 75.43 | +0.53% | 2.42x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 2 | MON/USD | 0.00766 | 72.50 | -0.13% | 1.05x | WEAK 41/100 | VERY_HIGH 74/100 | Watch |
| 3 | SAPIEN/USD ⭐ | 0.04032 | 68.25 | +1.32% | 1.10x | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 4 | INJ/USD | 4.779 | 59.24 | +0.04% | 0.87x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 5 | QNT/USD | 115.3 | 57.46 | +0.35% | 0.10x | MODERATE 54/100 | VERY_HIGH 76/100 | Watch |
| 6 | ENA/USD ⭐ | 0.1002 | 55.33 | +0.40% | 3.99x | STRONG 88/100 | HIGH 61/100 | Consider small entry |
| 7 | DOT/USD ⭐ | 0.5442 | 45.40 | +0.74% | 1.46x | STRONG 78/100 | HIGH 60/100 | Watch |
| 8 | TRUST/USD | 0.08402 | 44.90 | -0.79% | 1.56x | WEAK 32/100 | VERY_HIGH 78/100 | Do nothing |
| 9 | XAUT/USD | 3675 | 38.69 | +0.02% | 1.03x | WEAK 44/100 | HIGH 67/100 | Watch |
| 10 | MANTRA/USD | 0.001518 | 6.52 | -3.84% | 1.73x | WEAK 8/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD ⭐ | 0.04032 | 75.69 | +1.32% | 1.10x | 6117 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.09359 | 71.56 | +0.53% | 2.42x | 6691 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ENA/USD ⭐ | 0.1002 | 47.68 | +0.40% | 3.99x | 3532 | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | DOT/USD ⭐ | 0.5432 | 36.97 | +0.74% | 1.46x | 10101 | STRONG 73/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ALGO/USD, SAPIEN/USD, ENA/USD, DOT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
