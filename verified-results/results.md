# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T04:08:24.284899+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46223172304
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 417bdeeaf49a9648fa1bceba30f0e3537456ea6b (atomic ledger/results publication)
**Ledger generation:** 2249 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.0562 | 88.314 | 95.548 | +6.72% | +0.05% | 0.25x | 8.9 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 721.28 | 69.302 | 56.441 | +0.28% | -0.43% | 2.92x | 1.1 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.759 | 52.532 | 38.191 | +0.53% | -0.13% | 4.81x | 13.2 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | MODERATE 51/100 | HIGH 67/100 | Watch | WATCH |
| 4 | WIF/USD | 0.136 | 44.180 | 31.606 | +0.52% | +0.22% | 2.15x | 7.3 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 5 | LINK/USD | 9.1334 | 40.607 | 47.488 | +1.03% | +0.10% | 0.26x | 3.1 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | TIA/USD | 0.3343 | 40.291 | 48.009 | +2.58% | +0.09% | 0.18x | 3.0 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | FUN/USD | 0.01042 | 35.579 | 47.785 | +3.07% | -0.86% | 0.21x | 9.6 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 23/100 | EXTREME 88/100 | Do nothing | WATCH |
| 8 | TEL/USD | 0.002325 | 35.032 | 26.183 | +1.13% | -0.56% | 2.16x | 25.9 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 38/100 | EXTREME 85/100 | Do nothing | WATCH |
| 9 | PUMP/USD | 0.002553 | 29.897 | 29.929 | +0.55% | -0.47% | 1.23x | 11.8 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 10 | GALA/USD | 0.001373 | 21.820 | 21.797 | +0.29% | -0.44% | 1.22x | 22.0 | 2026-11-29T04:08:19.392233+00:00 | Not calibrated | WEAK 11/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 95.548 | 0.0562 | +0.05% | 0.25x |
| 2 | ZEC/USD | 56.441 | 721.28 | -0.43% | 2.92x |
| 3 | TIA/USD | 48.009 | 0.3343 | +0.09% | 0.18x |
| 4 | FUN/USD | 47.785 | 0.01042 | -0.86% | 0.21x |
| 5 | LINK/USD | 47.488 | 9.1334 | +0.10% | 0.26x |
| 6 | TRUMP/USD | 38.191 | 0.759 | -0.13% | 4.81x |
| 7 | WIF/USD | 31.606 | 0.136 | +0.22% | 2.15x |
| 8 | PUMP/USD | 29.929 | 0.002553 | -0.47% | 1.23x |
| 9 | TEL/USD | 26.183 | 0.002325 | -0.56% | 2.16x |
| 10 | GALA/USD | 21.797 | 0.001373 | -0.44% | 1.22x |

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

- Persisted scans: 2249; predictions: 19772; observations: 1362060.
- Matured sampled outcomes across 1/6/24/48h: 49153; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46223172304 · **Generation:** 2249 · **Legacy run:** 46223172304
**Main quote time:** 2026-11-29T04:08:24.284899+00:00 · **Legacy report time:** 2026-11-29T04:09:24.508937+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.0562 | 88.31 | +0.05% | 0.25x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 721.28 | 69.30 | -0.43% | 2.92x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | TRUMP/USD | 0.759 | 52.53 | -0.13% | 4.81x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 4 | WIF/USD ⭐ | 0.136 | 44.18 | +0.22% | 2.15x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 5 | LINK/USD | 9.1334 | 40.61 | +0.10% | 0.26x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 6 | TIA/USD | 0.3343 | 40.29 | +0.09% | 0.18x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 7 | FUN/USD | 0.01042 | 35.58 | -0.86% | 0.21x | WEAK 23/100 | EXTREME 88/100 | Do nothing |
| 8 | TEL/USD | 0.002325 | 35.03 | -0.56% | 2.16x | WEAK 38/100 | EXTREME 85/100 | Do nothing |
| 9 | PUMP/USD | 0.002553 | 29.90 | -0.47% | 1.23x | WEAK 20/100 | VERY_HIGH 79/100 | Do nothing |
| 10 | GALA/USD | 0.001373 | 21.82 | -0.44% | 1.22x | WEAK 11/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WIF/USD ⭐ | 0.136 | 26.87 | +0.22% | 2.15x | 1730 | STRONG 73/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
