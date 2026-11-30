# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T16:02:05.691650+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46455709181
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 79a138e014058a0b5c2e81dd7282f6a902bfec80 (atomic ledger/results publication)
**Ledger generation:** 2464 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | USELESS/USD | 0.07826 | 84.216 | 68.961 | +8.30% | +0.05% | 2.56x | 23.0 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 2 | SPACE/USD | 0.005716 | 78.506 | 67.712 | +5.62% | -0.84% | 2.56x | 7.0 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 69/100 | HIGH 66/100 | Watch | WATCH |
| 3 | 2Z/USD | 0.01718 | 74.241 | 73.378 | +9.57% | +1.53% | 0.32x | 5.8 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | ZEC/USD | 765.27 | 69.904 | 63.954 | +1.98% | -0.16% | 1.67x | 9.8 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 55/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XNY/USD | 0.004888 | 60.947 | 53.336 | +9.23% | +1.94% | 0.79x | 45.0 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 45/100 | EXTREME 96/100 | Do nothing | WATCH |
| 6 | SKY/USD | 0.04921 | 59.996 | 65.389 | +5.04% | -0.24% | 0.58x | 12.2 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | WEAK 30/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | SYRUP/USD | 0.07183 | 52.756 | 42.974 | +4.54% | +0.13% | 1.92x | 40.3 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 89/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.6366 | 45.384 | 38.241 | +0.94% | +0.08% | 1.68x | 1.6 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 58/100 | HIGH 60/100 | Watch | WATCH |
| 9 | CAP/USD | 0.091618 | 39.761 | 31.444 | +0.39% | +1.67% | 1.00x | 6.1 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 10 | DRV/USD | 0.37322 | 39.662 | 33.009 | +0.57% | +0.19% | 1.57x | 12.3 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | MODERATE 50/100 | HIGH 66/100 | Watch | WATCH |
| 11 | XTZ/USD | 0.22464 | 36.482 | 36.314 | +1.47% | +0.18% | 0.93x | 10.3 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 12 | FUN/USD | 0.01147 | 34.551 | 35.067 | +1.59% | -0.52% | 1.21x | 17.4 | 2026-11-30T16:01:56.778324+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | 2Z/USD | 73.378 | 0.01718 | +1.53% | 0.32x |
| 2 | USELESS/USD | 68.961 | 0.07826 | +0.05% | 2.56x |
| 3 | SPACE/USD | 67.712 | 0.005716 | -0.84% | 2.56x |
| 4 | SKY/USD | 65.389 | 0.04921 | -0.24% | 0.58x |
| 5 | ZEC/USD | 63.954 | 765.27 | -0.16% | 1.67x |
| 6 | XNY/USD | 53.336 | 0.004888 | +1.94% | 0.79x |
| 7 | SYRUP/USD | 42.974 | 0.07183 | +0.13% | 1.92x |
| 8 | DOT/USD | 38.241 | 0.6366 | +0.08% | 1.68x |
| 9 | XTZ/USD | 36.314 | 0.22464 | +0.18% | 0.93x |
| 10 | FUN/USD | 35.067 | 0.01147 | -0.52% | 1.21x |
| 11 | DRV/USD | 33.009 | 0.37322 | +0.19% | 1.57x |
| 12 | CAP/USD | 31.444 | 0.091618 | +1.67% | 1.00x |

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

- Persisted scans: 2464; predictions: 21910; observations: 1492988.
- Matured sampled outcomes across 1/6/24/48h: 56757; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 189 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46455709181 · **Generation:** 2464 · **Legacy run:** 46455709181
**Main quote time:** 2026-11-30T16:02:05.691650+00:00 · **Legacy report time:** 2026-11-30T16:03:02.032540+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.07826 | 84.22 | +0.05% | 2.56x | STRONG 87/100 | VERY_HIGH 72/100 | Watch |
| 2 | SPACE/USD | 0.005716 | 78.51 | -0.84% | 2.56x | MODERATE 69/100 | HIGH 66/100 | Watch |
| 3 | 2Z/USD | 0.01718 | 74.24 | +1.53% | 0.32x | MODERATE 67/100 | VERY_HIGH 82/100 | Watch |
| 4 | ZEC/USD | 765.27 | 69.90 | -0.16% | 1.67x | MODERATE 55/100 | HIGH 61/100 | Watch |
| 5 | XNY/USD | 0.004888 | 60.95 | +1.94% | 0.79x | MODERATE 45/100 | EXTREME 96/100 | Do nothing |
| 6 | SKY/USD | 0.04921 | 60.00 | -0.24% | 0.58x | WEAK 30/100 | EXTREME 87/100 | Do nothing |
| 7 | SYRUP/USD ⭐ | 0.07183 | 52.76 | +0.13% | 1.92x | MODERATE 56/100 | EXTREME 89/100 | Do nothing |
| 8 | DOT/USD | 0.6366 | 45.38 | +0.08% | 1.68x | MODERATE 58/100 | HIGH 60/100 | Watch |
| 9 | CAP/USD | 0.091618 | 39.76 | +1.67% | 1.00x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 10 | DRV/USD | 0.37322 | 39.66 | +0.19% | 1.57x | MODERATE 50/100 | HIGH 66/100 | Watch |
| 11 | XTZ/USD | 0.22464 | 36.48 | +0.18% | 0.93x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 12 | FUN/USD | 0.01147 | 34.55 | -0.52% | 1.21x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | USELESS/USD ⭐ | 0.0788 | 77.72 | +0.05% | 2.56x | 2402 | STRONG 84/100 | VERY_HIGH 72/100 | Watch |
| 2 | SYRUP/USD ⭐ | 0.07214 | 69.97 | +0.13% | 1.92x | 2054 | STRONG 70/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** USELESS/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
