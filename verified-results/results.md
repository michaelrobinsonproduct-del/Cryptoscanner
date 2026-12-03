# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T02:28:04.917125+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47019448762
**Source SHA:** 86f1b9fa1c8d83cc2288ff50f704594675eec70a
**Previous ledger commit:** e6e3983cbcef9635143346bef7b96f6cb5f612a0 (atomic ledger/results publication)
**Ledger generation:** 2806 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1662.43 | 75.581 | 62.228 | +1.04% | -0.33% | 4.34x | 0.1 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 779.62 | 75.522 | 62.590 | +1.26% | -0.41% | 19.67x | 2.4 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XMR/USD | 393.84 | 75.306 | 59.628 | +1.35% | +0.16% | 2.49x | 9.7 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XRP/USD | 0.92955 | 56.653 | 57.387 | +0.35% | -0.38% | 1.12x | 0.1 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 5 | XBT/USD | 59365.5 | 56.102 | 60.932 | +0.85% | -0.28% | 0.66x | 0.0 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | ADA/USD | 0.14443 | 54.420 | 48.575 | +0.56% | -0.10% | 1.63x | 5.5 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SOL/USD | 71.07 | 52.045 | 60.156 | +0.84% | -0.34% | 0.36x | 1.4 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.6629 | 50.713 | 53.306 | +0.71% | -0.36% | 0.92x | 1.5 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 30/100 | HIGH 68/100 | Do nothing | WATCH |
| 9 | TAO/USD | 182.6648 | 48.269 | 50.718 | +0.57% | -0.35% | 0.93x | 5.7 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 10 | MON/USD | 0.0092 | 45.566 | 53.091 | +1.66% | -0.87% | 0.68x | 10.9 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.04787 | 45.050 | 45.075 | +0.40% | -0.13% | 1.06x | 2.1 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 12 | XDG/USD | 0.058004 | 39.508 | 47.371 | +0.48% | -0.26% | 0.35x | 0.5 | 2026-12-03T02:27:56.863484+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 62.590 | 779.62 | -0.41% | 19.67x |
| 2 | ETH/USD | 62.228 | 1662.43 | -0.33% | 4.34x |
| 3 | XBT/USD | 60.932 | 59365.5 | -0.28% | 0.66x |
| 4 | SOL/USD | 60.156 | 71.07 | -0.34% | 0.36x |
| 5 | XMR/USD | 59.628 | 393.84 | +0.16% | 2.49x |
| 6 | XRP/USD | 57.387 | 0.92955 | -0.38% | 1.12x |
| 7 | SUI/USD | 53.306 | 0.6629 | -0.36% | 0.92x |
| 8 | MON/USD | 53.091 | 0.0092 | -0.87% | 0.68x |
| 9 | TAO/USD | 50.718 | 182.6648 | -0.35% | 0.93x |
| 10 | ADA/USD | 48.575 | 0.14443 | -0.10% | 1.63x |
| 11 | XDG/USD | 47.371 | 0.058004 | -0.26% | 0.35x |
| 12 | NIGHT/USD | 45.075 | 0.04787 | -0.13% | 1.06x |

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

- Persisted scans: 2806; predictions: 25713; observations: 1701749.
- Matured sampled outcomes across 1/6/24/48h: 71495; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 365 (sampled only; not a success-rate estimate).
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

**Writer:** 47019448762 · **Generation:** 2806 · **Legacy run:** 47019448762
**Main quote time:** 2026-12-03T02:28:04.917125+00:00 · **Legacy report time:** 2026-12-03T02:28:45.530883+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1662.43 | 75.58 | -0.33% | 4.34x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 779.62 | 75.52 | -0.41% | 19.67x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | XMR/USD ⭐ | 393.84 | 75.31 | +0.16% | 2.49x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | XRP/USD | 0.92955 | 56.65 | -0.38% | 1.12x | WEAK 38/100 | HIGH 68/100 | Watch |
| 5 | XBT/USD | 59365.5 | 56.10 | -0.28% | 0.66x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | ADA/USD | 0.14443 | 54.42 | -0.10% | 1.63x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 7 | SOL/USD | 71.07 | 52.05 | -0.34% | 0.36x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.6629 | 50.71 | -0.36% | 0.92x | WEAK 30/100 | HIGH 68/100 | Do nothing |
| 9 | TAO/USD | 182.6648 | 48.27 | -0.35% | 0.93x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 10 | MON/USD | 0.0092 | 45.57 | -0.87% | 0.68x | WEAK 23/100 | VERY_HIGH 82/100 | Do nothing |
| 11 | NIGHT/USD | 0.04787 | 45.05 | -0.13% | 1.06x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 12 | XDG/USD | 0.058004 | 39.51 | -0.26% | 0.35x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD ⭐ | 393.84 | 59.64 | +0.16% | 2.49x | 12283 | STRONG 80/100 | HIGH 61/100 | Watch |

**Same-run overlap:** XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
