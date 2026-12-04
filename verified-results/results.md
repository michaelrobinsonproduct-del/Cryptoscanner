# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T06:59:21.097352+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47284999636
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 54920a257d88901e4938f9c5566e2eefc376b29c (atomic ledger/results publication)
**Ledger generation:** 2965 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 16.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09985 | 106.135 | 91.763 | +6.26% | +0.40% | 2.24x | 14.1 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | TRUMP/USD | 0.8266 | 60.617 | 46.279 | +0.99% | -0.13% | 3.02x | 6.1 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 3 | WIF/USD | 0.1387 | 60.353 | 47.860 | +2.74% | -0.50% | 3.71x | 7.2 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | MODERATE 60/100 | HIGH 66/100 | Watch | WATCH |
| 4 | CT/USD | 0.1471 | 49.246 | 51.261 | +3.74% | -1.14% | 1.37x | 13.6 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.5733 | 40.922 | 42.628 | +1.11% | -0.47% | 1.06x | 21.0 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | STABLE/USD | 0.02407 | 40.884 | 66.518 | +11.18% | -10.43% | 0.94x | 20.8 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 15/100 | EXTREME 89/100 | Do nothing | WATCH |
| 7 | LIGHTER/USD | 2.485 | 36.861 | 30.128 | +0.49% | -0.12% | 1.73x | 28.2 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 8 | SPX/USD | 0.2667 | 32.541 | 27.334 | +0.26% | -0.93% | 1.98x | 18.7 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | SPACE/USD | 0.006153 | 29.391 | 33.517 | +0.62% | -0.10% | 0.64x | 4.9 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 20/100 | EXTREME 88/100 | Do nothing | WATCH |
| 10 | TRIA/USD | 0.002559 | 23.137 | 27.001 | +1.99% | +0.00% | 0.61x | 35.3 | 2026-12-04T06:59:16.241614+00:00 | Not calibrated | WEAK 17/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 91.763 | 0.09985 | +0.40% | 2.24x |
| 2 | STABLE/USD | 66.518 | 0.02407 | -10.43% | 0.94x |
| 3 | CT/USD | 51.261 | 0.1471 | -1.14% | 1.37x |
| 4 | WIF/USD | 47.860 | 0.1387 | -0.50% | 3.71x |
| 5 | TRUMP/USD | 46.279 | 0.8266 | -0.13% | 3.02x |
| 6 | PEARL/USD | 42.628 | 1.5733 | -0.47% | 1.06x |
| 7 | SPACE/USD | 33.517 | 0.006153 | -0.10% | 0.64x |
| 8 | LIGHTER/USD | 30.128 | 2.485 | -0.12% | 1.73x |
| 9 | SPX/USD | 27.334 | 0.2667 | -0.93% | 1.98x |
| 10 | TRIA/USD | 27.001 | 0.002559 | +0.00% | 0.61x |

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

- Persisted scans: 2965; predictions: 27101; observations: 1798646.
- Matured sampled outcomes across 1/6/24/48h: 74605; gap abstentions: 29550. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47284999636 · **Generation:** 2965 · **Legacy run:** 47284999636
**Main quote time:** 2026-12-04T06:59:21.097352+00:00 · **Legacy report time:** 2026-12-04T07:00:11.628858+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09985 | 106.14 | +0.40% | 2.24x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | TRUMP/USD | 0.8266 | 60.62 | -0.13% | 3.02x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 3 | WIF/USD | 0.1387 | 60.35 | -0.50% | 3.71x | MODERATE 60/100 | HIGH 66/100 | Watch |
| 4 | CT/USD | 0.1471 | 49.25 | -1.14% | 1.37x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEARL/USD | 1.5733 | 40.92 | -0.47% | 1.06x | WEAK 20/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | STABLE/USD | 0.02407 | 40.88 | -10.43% | 0.94x | WEAK 15/100 | EXTREME 89/100 | Do nothing |
| 7 | LIGHTER/USD | 2.485 | 36.86 | -0.12% | 1.73x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |
| 8 | SPX/USD | 0.2667 | 32.54 | -0.93% | 1.98x | WEAK 31/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | SPACE/USD | 0.006153 | 29.39 | -0.10% | 0.64x | WEAK 20/100 | EXTREME 88/100 | Do nothing |
| 10 | TRIA/USD | 0.002559 | 23.14 | +0.00% | 0.61x | WEAK 17/100 | EXTREME 94/100 | Do nothing |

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
