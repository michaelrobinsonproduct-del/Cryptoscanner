# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T09:44:50.245136+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47308575915
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** db13e4c1ef40e3ac86a85613d0c951eaac52cae7 (atomic ledger/results publication)
**Ledger generation:** 2981 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.0992 | 81.089 | 88.911 | +5.57% | -0.94% | 0.69x | 10.1 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02326 | 58.039 | 57.621 | +7.44% | +0.61% | 0.74x | 38.8 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 44/100 | EXTREME 87/100 | Do nothing | WATCH |
| 3 | XPL/USD | 0.04619 | 55.855 | 40.314 | +1.05% | +0.11% | 7.65x | 2.2 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 4 | RARE/USD | 0.01161 | 52.355 | 62.934 | +7.10% | -1.38% | 0.63x | 25.9 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 21/100 | EXTREME 100/100 | Do nothing | WATCH |
| 5 | BILL/USD | 0.004476 | 33.025 | 39.133 | +1.70% | -0.97% | 0.87x | 13.4 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.091292 | 32.517 | 39.273 | +1.39% | -0.18% | 0.42x | 6.1 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | WIF/USD | 0.1361 | 28.665 | 34.288 | +0.81% | -1.02% | 0.95x | 7.4 | 2026-12-04T09:44:45.670736+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 77/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 88.911 | 0.0992 | -0.94% | 0.69x |
| 2 | RARE/USD | 62.934 | 0.01161 | -1.38% | 0.63x |
| 3 | STABLE/USD | 57.621 | 0.02326 | +0.61% | 0.74x |
| 4 | XPL/USD | 40.314 | 0.04619 | +0.11% | 7.65x |
| 5 | CAP/USD | 39.273 | 0.091292 | -0.18% | 0.42x |
| 6 | BILL/USD | 39.133 | 0.004476 | -0.97% | 0.87x |
| 7 | WIF/USD | 34.288 | 0.1361 | -1.02% | 0.95x |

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

- Persisted scans: 2981; predictions: 27206; observations: 1808390.
- Matured sampled outcomes across 1/6/24/48h: 74930; gap abstentions: 29737. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47308575915 · **Generation:** 2981 · **Legacy run:** 47308575915
**Main quote time:** 2026-12-04T09:44:50.245136+00:00 · **Legacy report time:** 2026-12-04T09:45:49.440538+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.0992 | 81.09 | -0.94% | 0.69x | WEAK 41/100 | VERY_HIGH 82/100 | Watch |
| 2 | STABLE/USD | 0.02326 | 58.04 | +0.61% | 0.74x | WEAK 44/100 | EXTREME 87/100 | Do nothing |
| 3 | XPL/USD | 0.04619 | 55.86 | +0.11% | 7.65x | STRONG 73/100 | HIGH 60/100 | Watch |
| 4 | RARE/USD | 0.01161 | 52.36 | -1.38% | 0.63x | WEAK 21/100 | EXTREME 100/100 | Do nothing |
| 5 | BILL/USD ⭐ | 0.004476 | 33.03 | -0.97% | 0.87x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |
| 6 | CAP/USD | 0.091292 | 32.52 | -0.18% | 0.42x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | WIF/USD | 0.1361 | 28.66 | -1.02% | 0.95x | WEAK 19/100 | VERY_HIGH 77/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD ⭐ | 0.004486 | 49.03 | +0.13% | 1.28x | 4222 | MODERATE 55/100 | HIGH 66/100 | Watch |

**Same-run overlap:** BILL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
