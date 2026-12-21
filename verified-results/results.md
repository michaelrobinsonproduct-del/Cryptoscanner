# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-21T17:42:19.991830+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50860254880
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b38757140e7f9189fc5ee1bb3f08182d0dce133c (atomic ledger/results publication)
**Ledger generation:** 4905 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | GEN/USD | 0.02778 | 80.724 | 58.697 | +9.28% | +4.94% | 0.73x | 39.6 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 97/100 | Do nothing | WATCH |
| 2 | CFG/USD | 0.05481 | 80.274 | 66.821 | +7.47% | -0.31% | 2.80x | 18.3 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | ENSO/USD | 0.3227 | 58.164 | 53.818 | +3.46% | -0.28% | 1.57x | 3.1 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | FUN/USD | 0.00842 | 48.607 | 53.814 | +4.99% | +0.36% | 0.30x | 23.8 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | WEAK 44/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | SKY/USD | 0.0452 | 42.992 | 37.661 | +1.39% | +1.58% | 0.74x | 8.9 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | AUD/USD | 0.64855 | 34.492 | 40.066 | +0.34% | +0.04% | 0.42x | 0.9 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | CAP/USD | 0.092939 | 33.023 | 37.021 | +1.31% | +0.22% | 0.49x | 6.1 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | XCN/USD | 0.00256 | 22.598 | 24.943 | +0.31% | +0.19% | 0.67x | 19.5 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 9 | PROS/USD | 0.6705 | 20.845 | 28.647 | +0.46% | -0.43% | 0.43x | 13.4 | 2026-12-21T17:42:15.476060+00:00 | Not calibrated | WEAK 10/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CFG/USD | 66.821 | 0.05481 | -0.31% | 2.80x |
| 2 | GEN/USD | 58.697 | 0.02778 | +4.94% | 0.73x |
| 3 | ENSO/USD | 53.818 | 0.3227 | -0.28% | 1.57x |
| 4 | FUN/USD | 53.814 | 0.00842 | +0.36% | 0.30x |
| 5 | AUD/USD | 40.066 | 0.64855 | +0.04% | 0.42x |
| 6 | SKY/USD | 37.661 | 0.0452 | +1.58% | 0.74x |
| 7 | CAP/USD | 37.021 | 0.092939 | +0.22% | 0.49x |
| 8 | PROS/USD | 28.647 | 0.6705 | -0.43% | 0.43x |
| 9 | XCN/USD | 24.943 | 0.00256 | +0.19% | 0.67x |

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

- Persisted scans: 4905; predictions: 47945; observations: 2963740.
- Matured sampled outcomes across 1/6/24/48h: 141245; gap abstentions: 47852. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50860254880 · **Generation:** 4905 · **Legacy run:** 50860254880
**Main quote time:** 2026-12-21T17:42:19.991830+00:00 · **Legacy report time:** 2026-12-21T17:42:56.340777+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.02778 | 80.72 | +4.94% | 0.73x | MODERATE 55/100 | EXTREME 97/100 | Do nothing |
| 2 | CFG/USD | 0.05481 | 80.27 | -0.31% | 2.80x | MODERATE 65/100 | VERY_HIGH 79/100 | Watch |
| 3 | ENSO/USD | 0.3227 | 58.16 | -0.28% | 1.57x | MODERATE 49/100 | VERY_HIGH 73/100 | Watch |
| 4 | FUN/USD | 0.00842 | 48.61 | +0.36% | 0.30x | WEAK 44/100 | EXTREME 94/100 | Do nothing |
| 5 | SKY/USD | 0.0452 | 42.99 | +1.58% | 0.74x | MODERATE 51/100 | VERY_HIGH 75/100 | Watch |
| 6 | AUD/USD | 0.64855 | 34.49 | +0.04% | 0.42x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 7 | CAP/USD | 0.092939 | 33.02 | +0.22% | 0.49x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 8 | XCN/USD | 0.00256 | 22.60 | +0.19% | 0.67x | WEAK 26/100 | VERY_HIGH 81/100 | Do nothing |
| 9 | PROS/USD | 0.6705 | 20.84 | -0.43% | 0.43x | WEAK 10/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SAPIEN/USD | 0.04084 | 69.29 | +0.72% | 2.72x | 1404 | STRONG 90/100 | HIGH 67/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
