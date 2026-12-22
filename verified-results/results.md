# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T07:53:14.750638+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51004016396
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91ffdeccbace9dc4965861ab7f2489f15e7b979d (atomic ledger/results publication)
**Ledger generation:** 4989 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 604; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.1509 | 70.415 | 64.621 | +2.18% | -1.00% | 2.08x | 11.3 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Watch | WATCH |
| 2 | DGAI/USD | 0.73381 | 70.097 | 65.185 | +4.16% | +1.01% | 0.99x | 15.4 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 3 | CC/USD | 0.08216 | 66.315 | 50.095 | +2.37% | +0.24% | 3.42x | 6.1 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | STRONG 88/100 | HIGH 60/100 | Watch | WATCH |
| 4 | PROS/USD | 0.6748 | 55.611 | 36.239 | +1.34% | +0.87% | 3.12x | 8.9 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | STRONG 83/100 | HIGH 67/100 | Watch | WATCH |
| 5 | CAP/USD | 0.097476 | 50.818 | 34.876 | +2.06% | +0.19% | 3.64x | 22.8 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | FET/USD | 0.0806 | 42.264 | 37.097 | +2.03% | -0.74% | 1.89x | 24.8 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | PEARL/USD | 1.4471 | 39.708 | 39.279 | +1.97% | +0.02% | 1.03x | 20.1 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | DCR/USD | 7.418 | 37.145 | 37.669 | +1.62% | +0.03% | 0.93x | 10.8 | 2026-12-22T07:53:10.262631+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | DGAI/USD | 65.185 | 0.73381 | +1.01% | 0.99x |
| 2 | ONDO/USD | 64.621 | 0.1509 | -1.00% | 2.08x |
| 3 | CC/USD | 50.095 | 0.08216 | +0.24% | 3.42x |
| 4 | PEARL/USD | 39.279 | 1.4471 | +0.02% | 1.03x |
| 5 | DCR/USD | 37.669 | 7.418 | +0.03% | 0.93x |
| 6 | FET/USD | 37.097 | 0.0806 | -0.74% | 1.89x |
| 7 | PROS/USD | 36.239 | 0.6748 | +0.87% | 3.12x |
| 8 | CAP/USD | 34.876 | 0.097476 | +0.19% | 3.64x |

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

- Persisted scans: 4989; predictions: 48549; observations: 3014469.
- Matured sampled outcomes across 1/6/24/48h: 142342; gap abstentions: 48689. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 997 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51004016396 · **Generation:** 4989 · **Legacy run:** 51004016396
**Main quote time:** 2026-12-22T07:53:14.750638+00:00 · **Legacy report time:** 2026-12-22T07:54:05.822862+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.1509 | 70.42 | -1.00% | 2.08x | MODERATE 60/100 | VERY_HIGH 71/100 | Watch |
| 2 | DGAI/USD | 0.73381 | 70.10 | +1.01% | 0.99x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 3 | CC/USD ⭐ | 0.08216 | 66.31 | +0.24% | 3.42x | STRONG 98/100 | HIGH 60/100 | Consider small entry |
| 4 | PROS/USD ⭐ | 0.6748 | 55.61 | +0.87% | 3.12x | STRONG 93/100 | HIGH 67/100 | Consider small entry |
| 5 | CAP/USD ⭐ | 0.097476 | 50.82 | +0.19% | 3.64x | STRONG 70/100 | VERY_HIGH 72/100 | Watch |
| 6 | FET/USD | 0.0806 | 42.26 | -0.74% | 1.89x | WEAK 31/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | PEARL/USD | 1.4471 | 39.71 | +0.02% | 1.03x | WEAK 35/100 | VERY_HIGH 79/100 | Watch |
| 8 | DCR/USD | 7.418 | 37.14 | +0.03% | 0.93x | WEAK 34/100 | VERY_HIGH 73/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENSO/USD | 0.3434 | 74.15 | +0.35% | 1.53x | 5117 | MODERATE 67/100 | EXTREME 89/100 | Do nothing |
| 2 | CC/USD ⭐ | 0.08211 | 62.33 | +0.24% | 3.42x | 5247 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 3 | CAP/USD ⭐ | 0.097368 | 57.93 | +0.19% | 3.64x | 3724 | STRONG 84/100 | HIGH 60/100 | Watch |
| 4 | PROS/USD ⭐ | 0.677 | 53.42 | +0.87% | 3.12x | 4702 | STRONG 82/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** CC/USD, PROS/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
