# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T08:18:05.911768+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46241660128
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** c7e4fe58878dea236caaefc96d3a333a769aedd2 (atomic ledger/results publication)
**Ledger generation:** 2275 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 19.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05731 | 107.418 | 99.128 | +8.83% | -1.34% | 3.59x | 1.7 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | SOL/USD | 70.74 | 54.899 | 56.875 | +0.37% | +0.14% | 0.73x | 1.4 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | SENT/USD | 0.025961 | 54.639 | 50.242 | +2.97% | +1.47% | 0.70x | 3.5 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | LINK/USD | 9.25239 | 50.546 | 56.992 | +2.35% | +0.14% | 0.29x | 6.1 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SYRUP/USD | 0.0667 | 32.689 | 35.520 | +1.94% | +0.00% | 0.72x | 18.0 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | WEAK 31/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TRX/USD | 0.300239 | 30.313 | 34.953 | +0.25% | +0.07% | 0.50x | 1.8 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | DRV/USD | 0.34771 | 22.383 | 32.560 | +0.53% | -0.53% | 0.25x | 8.1 | 2026-11-29T08:17:59.905899+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 99.128 | 0.05731 | -1.34% | 3.59x |
| 2 | LINK/USD | 56.992 | 9.25239 | +0.14% | 0.29x |
| 3 | SOL/USD | 56.875 | 70.74 | +0.14% | 0.73x |
| 4 | SENT/USD | 50.242 | 0.025961 | +1.47% | 0.70x |
| 5 | SYRUP/USD | 35.520 | 0.0667 | +0.00% | 0.72x |
| 6 | TRX/USD | 34.953 | 0.300239 | +0.07% | 0.50x |
| 7 | DRV/USD | 32.560 | 0.34771 | -0.53% | 0.25x |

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

- Persisted scans: 2275; predictions: 19942; observations: 1377889.
- Matured sampled outcomes across 1/6/24/48h: 49970; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46241660128 · **Generation:** 2275 · **Legacy run:** 46241660128
**Main quote time:** 2026-11-29T08:18:05.911768+00:00 · **Legacy report time:** 2026-11-29T08:18:45.955615+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05731 | 107.42 | -1.34% | 3.59x | STRONG 80/100 | HIGH 65/100 | Do nothing |
| 2 | SOL/USD | 70.74 | 54.90 | +0.14% | 0.73x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 3 | SENT/USD | 0.025961 | 54.64 | +1.47% | 0.70x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 4 | LINK/USD | 9.25239 | 50.55 | +0.14% | 0.29x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 5 | SYRUP/USD | 0.0667 | 32.69 | +0.00% | 0.72x | WEAK 31/100 | EXTREME 88/100 | Do nothing |
| 6 | TRX/USD | 0.300239 | 30.31 | +0.07% | 0.50x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 7 | DRV/USD | 0.34771 | 22.38 | -0.53% | 0.25x | WEAK 16/100 | VERY_HIGH 81/100 | Do nothing |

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
