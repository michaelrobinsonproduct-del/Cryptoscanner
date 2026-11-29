# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T02:38:09.912506+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46216435694
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 096cdacf7c4cb691f2b274fb17a97a1314da894c (atomic ledger/results publication)
**Ledger generation:** 2240 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 15.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05455 | 70.044 | 75.541 | +3.59% | +0.35% | 0.28x | 9.2 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 722.34 | 69.425 | 55.603 | +0.43% | -0.24% | 11.70x | 4.8 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.759 | 33.493 | 38.067 | +0.53% | +0.13% | 0.48x | 13.2 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ONDO/USD | 0.28879 | 30.066 | 39.721 | +0.88% | -0.23% | 0.15x | 4.8 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.04723 | 24.948 | 32.649 | +0.60% | -0.46% | 0.46x | 10.6 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |
| 6 | SYRUP/USD | 0.0664 | 21.239 | 30.145 | +1.48% | -0.46% | 0.34x | 22.6 | 2026-11-29T02:38:05.624090+00:00 | Not calibrated | WEAK 6/100 | EXTREME 100/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 75.541 | 0.05455 | +0.35% | 0.28x |
| 2 | ZEC/USD | 55.603 | 722.34 | -0.24% | 11.70x |
| 3 | ONDO/USD | 39.721 | 0.28879 | -0.23% | 0.15x |
| 4 | TRUMP/USD | 38.067 | 0.759 | +0.13% | 0.48x |
| 5 | SKY/USD | 32.649 | 0.04723 | -0.46% | 0.46x |
| 6 | SYRUP/USD | 30.145 | 0.0664 | -0.46% | 0.34x |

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

- Persisted scans: 2240; predictions: 19687; observations: 1356588.
- Matured sampled outcomes across 1/6/24/48h: 48783; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46216435694 · **Generation:** 2240 · **Legacy run:** 46216435694
**Main quote time:** 2026-11-29T02:38:09.912506+00:00 · **Legacy report time:** 2026-11-29T02:39:00.589105+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05455 | 70.04 | +0.35% | 0.28x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 722.34 | 69.43 | -0.24% | 11.70x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 3 | TRUMP/USD | 0.759 | 33.49 | +0.13% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ONDO/USD | 0.28879 | 30.07 | -0.23% | 0.15x | WEAK 20/100 | VERY_HIGH 81/100 | Do nothing |
| 5 | SKY/USD | 0.04723 | 24.95 | -0.46% | 0.46x | WEAK 12/100 | EXTREME 87/100 | Do nothing |
| 6 | SYRUP/USD | 0.0664 | 21.24 | -0.46% | 0.34x | WEAK 6/100 | EXTREME 100/100 | Do nothing |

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
