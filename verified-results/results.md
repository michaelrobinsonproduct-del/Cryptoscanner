# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T13:42:51.951134+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51071870804
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 554e43767ec2292020e91ccb5c7718b939a21d7a (atomic ledger/results publication)
**Ledger generation:** 5024 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 23.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10223 | 102.968 | 96.922 | +6.06% | +0.26% | 1.47x | 1.0 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ONDO/USD | 0.15281 | 76.923 | 74.077 | +3.47% | +0.18% | 1.19x | 10.5 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | WLD/USD | 0.2455 | 71.156 | 54.104 | +2.68% | +0.41% | 2.80x | 8.2 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | DGAI/USD | 0.72989 | 58.120 | 60.261 | +3.61% | -0.26% | 0.92x | 16.9 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 5 | XBT/USD | 45157.8 | 57.301 | 57.478 | +0.36% | -0.01% | 0.99x | 0.0 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | WEAK 34/100 | HIGH 68/100 | Do nothing | WATCH |
| 6 | LTC/USD | 41.98 | 54.765 | 53.792 | +0.77% | +0.33% | 0.93x | 2.4 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278267 | 50.979 | 48.069 | +0.30% | +0.04% | 1.27x | 1.4 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | MODERATE 50/100 | HIGH 55/100 | Watch | WATCH |
| 8 | CC/USD | 0.08154 | 45.387 | 46.038 | +1.59% | +0.31% | 0.78x | 7.4 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 9 | DCR/USD | 7.444 | 30.512 | 38.788 | +1.97% | -0.04% | 0.19x | 12.1 | 2026-12-22T13:42:45.346730+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 96.922 | 0.10223 | +0.26% | 1.47x |
| 2 | ONDO/USD | 74.077 | 0.15281 | +0.18% | 1.19x |
| 3 | DGAI/USD | 60.261 | 0.72989 | -0.26% | 0.92x |
| 4 | XBT/USD | 57.478 | 45157.8 | -0.01% | 0.99x |
| 5 | WLD/USD | 54.104 | 0.2455 | +0.41% | 2.80x |
| 6 | LTC/USD | 53.792 | 41.98 | +0.33% | 0.93x |
| 7 | TRX/USD | 48.069 | 0.278267 | +0.04% | 1.27x |
| 8 | CC/USD | 46.038 | 0.08154 | +0.31% | 0.78x |
| 9 | DCR/USD | 38.788 | 7.444 | -0.04% | 0.19x |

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

- Persisted scans: 5024; predictions: 48936; observations: 3035142.
- Matured sampled outcomes across 1/6/24/48h: 143216; gap abstentions: 48929. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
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

**Writer:** 51071870804 · **Generation:** 5024 · **Legacy run:** 51071870804
**Main quote time:** 2026-12-22T13:42:51.951134+00:00 · **Legacy report time:** 2026-12-22T13:43:31.141545+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10223 | 102.97 | +0.26% | 1.47x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15281 | 76.92 | +0.18% | 1.19x | MODERATE 68/100 | HIGH 68/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2455 | 71.16 | +0.41% | 2.80x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | DGAI/USD | 0.72989 | 58.12 | -0.26% | 0.92x | WEAK 29/100 | VERY_HIGH 74/100 | Do nothing |
| 5 | XBT/USD | 45157.8 | 57.30 | -0.01% | 0.99x | WEAK 34/100 | HIGH 68/100 | Do nothing |
| 6 | LTC/USD | 41.98 | 54.76 | +0.33% | 0.93x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 7 | TRX/USD | 0.278267 | 50.98 | +0.04% | 1.27x | MODERATE 50/100 | HIGH 55/100 | Watch |
| 8 | CC/USD | 0.08154 | 45.39 | +0.31% | 0.78x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 9 | DCR/USD | 7.444 | 30.51 | -0.04% | 0.19x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1022 | 100.00 | +0.26% | 1.47x | 14003 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ONDO/USD ⭐ | 0.15281 | 80.01 | +0.18% | 1.19x | 29603 | STRONG 75/100 | HIGH 62/100 | Watch |
| 3 | WLD/USD ⭐ | 0.2455 | 68.22 | +0.41% | 2.80x | 6787 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, ONDO/USD, WLD/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
