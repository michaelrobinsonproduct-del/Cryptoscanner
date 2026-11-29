# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T09:18:07.416889+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46246419105
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 292ed603932ff40dc7e2d498a893e2bb996e6ddd (atomic ledger/results publication)
**Ledger generation:** 2281 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 2s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 8.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05601 | 90.585 | 94.171 | +6.36% | +0.30% | 0.49x | 10.7 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | LINK/USD | 9.18697 | 44.599 | 54.419 | +1.63% | -0.20% | 0.12x | 1.9 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 3 | ASTER/USD | 0.49188 | 32.745 | 31.868 | +0.29% | +0.12% | 1.03x | 4.5 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | WEAK 41/100 | HIGH 67/100 | Watch | WATCH |
| 4 | MON/USD | 0.00956 | 26.655 | 30.066 | +1.38% | +0.95% | 0.18x | 20.9 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | WEAK 33/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | FUN/USD | 0.0103 | 25.661 | 34.563 | +1.88% | -0.29% | 0.26x | 19.5 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | WEAK 13/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | TIA/USD | 0.3283 | 23.402 | 33.679 | +0.74% | -0.09% | 0.02x | 6.1 | 2026-11-29T09:18:05.225213+00:00 | Not calibrated | WEAK 17/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 94.171 | 0.05601 | +0.30% | 0.49x |
| 2 | LINK/USD | 54.419 | 9.18697 | -0.20% | 0.12x |
| 3 | FUN/USD | 34.563 | 0.0103 | -0.29% | 0.26x |
| 4 | TIA/USD | 33.679 | 0.3283 | -0.09% | 0.02x |
| 5 | ASTER/USD | 31.868 | 0.49188 | +0.12% | 1.03x |
| 6 | MON/USD | 30.066 | 0.00956 | +0.95% | 0.18x |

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

- Persisted scans: 2281; predictions: 19971; observations: 1381543.
- Matured sampled outcomes across 1/6/24/48h: 50181; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46246419105 · **Generation:** 2281 · **Legacy run:** 46246419105
**Main quote time:** 2026-11-29T09:18:07.416889+00:00 · **Legacy report time:** 2026-11-29T09:18:45.375167+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05601 | 90.58 | +0.30% | 0.49x | STRONG 70/100 | VERY_HIGH 76/100 | Watch |
| 2 | LINK/USD | 9.18697 | 44.60 | -0.20% | 0.12x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 3 | ASTER/USD ⭐ | 0.49188 | 32.75 | +0.12% | 1.03x | MODERATE 51/100 | HIGH 67/100 | Watch |
| 4 | MON/USD | 0.00956 | 26.66 | +0.95% | 0.18x | WEAK 33/100 | EXTREME 94/100 | Do nothing |
| 5 | FUN/USD | 0.0103 | 25.66 | -0.29% | 0.26x | WEAK 13/100 | EXTREME 94/100 | Do nothing |
| 6 | TIA/USD | 0.3283 | 23.40 | -0.09% | 0.02x | WEAK 17/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ASTER/USD ⭐ | 0.49188 | 29.05 | +0.12% | 1.03x | 2134 | MODERATE 50/100 | HIGH 67/100 | Watch |

**Same-run overlap:** ASTER/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
