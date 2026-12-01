# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-01T02:01:31.492748+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46557639436
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** b4b3be8c4de4fd5e358a13a8c31b8768af823205 (atomic ledger/results publication)
**Ledger generation:** 2523 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ADA/USD | 0.148208 | 67.444 | 50.565 | +0.70% | +0.38% | 6.37x | 4.5 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 2 | VVV/USD | 24.454 | 55.935 | 50.516 | +0.32% | -0.47% | 1.78x | 13.5 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | WEAK 43/100 | HIGH 67/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.05228 | 53.558 | 53.369 | +0.81% | +0.60% | 0.72x | 1.9 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07159 | 51.407 | 40.144 | +2.21% | -0.75% | 4.66x | 14.0 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.0138 | 35.626 | 51.590 | +5.50% | -2.46% | 0.64x | 43.5 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | WEAK 8/100 | EXTREME 100/100 | Do nothing | WATCH |
| 6 | XTZ/USD | 0.23004 | 29.316 | 33.075 | +1.15% | +0.34% | 0.46x | 12.2 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | WEAK 40/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | ALGO/USD | 0.08037 | 28.904 | 38.848 | +1.46% | -0.22% | 0.12x | 10.0 | 2026-12-01T02:01:25.281684+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 53.369 | 0.05228 | +0.60% | 0.72x |
| 2 | WLFI/USD | 51.590 | 0.0138 | -2.46% | 0.64x |
| 3 | ADA/USD | 50.565 | 0.148208 | +0.38% | 6.37x |
| 4 | VVV/USD | 50.516 | 24.454 | -0.47% | 1.78x |
| 5 | SYRUP/USD | 40.144 | 0.07159 | -0.75% | 4.66x |
| 6 | ALGO/USD | 38.848 | 0.08037 | -0.22% | 0.12x |
| 7 | XTZ/USD | 33.075 | 0.23004 | +0.34% | 0.46x |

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

- Persisted scans: 2523; predictions: 22472; observations: 1528977.
- Matured sampled outcomes across 1/6/24/48h: 59061; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 195 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46557639436 · **Generation:** 2523 · **Legacy run:** 46557639436
**Main quote time:** 2026-12-01T02:01:31.492748+00:00 · **Legacy report time:** 2026-12-01T02:02:28.803882+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.148208 | 67.44 | +0.38% | 6.37x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | VVV/USD | 24.454 | 55.94 | -0.47% | 1.78x | WEAK 43/100 | HIGH 67/100 | Watch |
| 3 | NIGHT/USD | 0.05228 | 53.56 | +0.60% | 0.72x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 4 | SYRUP/USD | 0.07159 | 51.41 | -0.75% | 4.66x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 5 | WLFI/USD | 0.0138 | 35.63 | -2.46% | 0.64x | WEAK 8/100 | EXTREME 100/100 | Do nothing |
| 6 | XTZ/USD | 0.23004 | 29.32 | +0.34% | 0.46x | WEAK 40/100 | EXTREME 88/100 | Do nothing |
| 7 | ALGO/USD | 0.08037 | 28.90 | -0.22% | 0.12x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ADA/USD ⭐ | 0.148127 | 51.41 | +0.38% | 6.37x | 7370 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 2 | AUD/USD | 0.66237 | 42.59 | +0.09% | 1.57x | 4167 | MODERATE 56/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
