# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T07:35:27.995360+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50596218389
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d23fe08cf17b2ca66e4661f9858092aeacda2e78 (atomic ledger/results publication)
**Ledger generation:** 4761 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 1.2789 | 86.255 | 67.196 | +6.79% | +0.81% | 3.06x | 21.1 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | STRONG 88/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04965 | 75.999 | 71.532 | +11.62% | +2.46% | 0.22x | 30.3 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.11667 | 61.660 | 43.815 | +2.92% | +0.57% | 3.98x | 23.2 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.10622 | 60.251 | 46.404 | +1.67% | +0.62% | 2.08x | 10.3 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 5 | EIGEN/USD | 0.0876 | 58.575 | 46.413 | +3.67% | -0.57% | 4.82x | 22.8 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 6 | VVV/USD | 29.4 | 57.815 | 63.879 | +2.89% | -0.27% | 0.53x | 8.2 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | PROS/USD | 0.6082 | 47.199 | 29.310 | +1.30% | +0.58% | 3.87x | 23.1 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1585 | 46.908 | 46.419 | +3.06% | -0.56% | 1.33x | 12.6 | 2026-12-20T07:35:21.595367+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 79/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRK/USD | 71.532 | 0.04965 | +2.46% | 0.22x |
| 2 | RIVER/USD | 67.196 | 1.2789 | +0.81% | 3.06x |
| 3 | VVV/USD | 63.879 | 29.4 | -0.27% | 0.53x |
| 4 | PONS/USD | 46.419 | 0.1585 | -0.56% | 1.33x |
| 5 | EIGEN/USD | 46.413 | 0.0876 | -0.57% | 4.82x |
| 6 | ALGO/USD | 46.404 | 0.10622 | +0.62% | 2.08x |
| 7 | USELESS/USD | 43.815 | 0.11667 | +0.57% | 3.98x |
| 8 | PROS/USD | 29.310 | 0.6082 | +0.58% | 3.87x |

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

- Persisted scans: 4761; predictions: 46815; observations: 2876832.
- Matured sampled outcomes across 1/6/24/48h: 138312; gap abstentions: 45467. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50596218389 · **Generation:** 4761 · **Legacy run:** 50596218389
**Main quote time:** 2026-12-20T07:35:27.995360+00:00 · **Legacy report time:** 2026-12-20T07:36:00.167760+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2789 | 86.26 | +0.81% | 3.06x | STRONG 98/100 | VERY_HIGH 72/100 | Watch |
| 2 | STRK/USD | 0.04965 | 76.00 | +2.46% | 0.22x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 3 | USELESS/USD ⭐ | 0.11667 | 61.66 | +0.57% | 3.98x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 4 | ALGO/USD ⭐ | 0.10622 | 60.25 | +0.62% | 2.08x | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 5 | EIGEN/USD | 0.0876 | 58.58 | -0.57% | 4.82x | MODERATE 49/100 | VERY_HIGH 78/100 | Watch |
| 6 | VVV/USD | 29.4 | 57.81 | -0.27% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | PROS/USD ⭐ | 0.6082 | 47.20 | +0.58% | 3.87x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 8 | PONS/USD | 0.1585 | 46.91 | -0.56% | 1.33x | WEAK 38/100 | VERY_HIGH 79/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD ⭐ | 1.2812 | 82.10 | +0.81% | 3.06x | 3081 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 2 | USELESS/USD ⭐ | 0.11667 | 69.75 | +0.57% | 3.98x | 4260 | STRONG 90/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10622 | 55.92 | +0.62% | 2.08x | 5592 | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 4 | PROS/USD ⭐ | 0.6082 | 48.37 | +0.58% | 3.87x | 4039 | STRONG 84/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** RIVER/USD, USELESS/USD, ALGO/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
