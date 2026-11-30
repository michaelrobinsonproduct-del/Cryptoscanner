# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T19:41:04.955579+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46497638040
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 1c024ff57d35de25407a7fdd0ed2b0da17e9dd72 (atomic ledger/results publication)
**Ledger generation:** 2485 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RE/USD | 0.22076 | 74.912 | 75.406 | +11.24% | -0.43% | 1.17x | 7.7 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | XDG/USD | 0.0576359 | 69.122 | 55.464 | +0.35% | -0.27% | 2.73x | 0.2 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ZEC/USD | 759.9 | 59.509 | 61.211 | +1.26% | -1.04% | 1.35x | 5.3 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | MODERATE 50/100 | HIGH 65/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.739 | 58.569 | 62.087 | +4.23% | -0.27% | 0.78x | 6.8 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | 2Z/USD | 0.01683 | 56.129 | 61.803 | +7.33% | -0.88% | 0.87x | 29.7 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 23/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | SENT/USD | 0.024775 | 55.941 | 55.289 | +3.85% | +0.75% | 0.69x | 4.8 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | BASED/USD | 0.0428 | 54.873 | 67.642 | +8.66% | -1.77% | 0.61x | 16.4 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 27/100 | EXTREME 98/100 | Do nothing | WATCH |
| 8 | SHIB/USD | 3.616e-06 | 47.498 | 33.465 | +0.75% | -0.19% | 3.40x | 8.3 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 9 | AAVE/USD | 92.55 | 39.220 | 41.161 | +1.03% | +0.03% | 0.79x | 3.2 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 40/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DOT/USD | 0.6367 | 28.567 | 37.309 | +0.95% | -0.17% | 0.21x | 4.7 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 2.876 | 13.797 | 21.028 | +0.52% | +0.21% | 0.17x | 31.4 | 2026-11-30T19:40:57.846813+00:00 | Not calibrated | WEAK 27/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | RE/USD | 75.406 | 0.22076 | -0.43% | 1.17x |
| 2 | BASED/USD | 67.642 | 0.0428 | -1.77% | 0.61x |
| 3 | TRUMP/USD | 62.087 | 0.739 | -0.27% | 0.78x |
| 4 | 2Z/USD | 61.803 | 0.01683 | -0.88% | 0.87x |
| 5 | ZEC/USD | 61.211 | 759.9 | -1.04% | 1.35x |
| 6 | XDG/USD | 55.464 | 0.0576359 | -0.27% | 2.73x |
| 7 | SENT/USD | 55.289 | 0.024775 | +0.75% | 0.69x |
| 8 | AAVE/USD | 41.161 | 92.55 | +0.03% | 0.79x |
| 9 | DOT/USD | 37.309 | 0.6367 | -0.17% | 0.21x |
| 10 | SHIB/USD | 33.465 | 3.616e-06 | -0.19% | 3.40x |
| 11 | LIGHTER/USD | 21.028 | 2.876 | +0.21% | 0.17x |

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

- Persisted scans: 2485; predictions: 22157; observations: 1505798.
- Matured sampled outcomes across 1/6/24/48h: 57621; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46497638040 · **Generation:** 2485 · **Legacy run:** 46497638040
**Main quote time:** 2026-11-30T19:41:04.955579+00:00 · **Legacy report time:** 2026-11-30T19:41:59.273138+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RE/USD | 0.22076 | 74.91 | -0.43% | 1.17x | MODERATE 47/100 | VERY_HIGH 73/100 | Watch |
| 2 | XDG/USD | 0.0576359 | 69.12 | -0.27% | 2.73x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | ZEC/USD | 759.9 | 59.51 | -1.04% | 1.35x | MODERATE 50/100 | HIGH 65/100 | Watch |
| 4 | TRUMP/USD | 0.739 | 58.57 | -0.27% | 0.78x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |
| 5 | 2Z/USD | 0.01683 | 56.13 | -0.88% | 0.87x | WEAK 23/100 | EXTREME 85/100 | Do nothing |
| 6 | SENT/USD | 0.024775 | 55.94 | +0.75% | 0.69x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 7 | BASED/USD | 0.0428 | 54.87 | -1.77% | 0.61x | WEAK 27/100 | EXTREME 98/100 | Do nothing |
| 8 | SHIB/USD | 3.616e-06 | 47.50 | -0.19% | 3.40x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 9 | AAVE/USD | 92.55 | 39.22 | +0.03% | 0.79x | WEAK 40/100 | HIGH 67/100 | Watch |
| 10 | DOT/USD | 0.6367 | 28.57 | -0.17% | 0.21x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | LIGHTER/USD | 2.876 | 13.80 | +0.21% | 0.17x | WEAK 27/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
