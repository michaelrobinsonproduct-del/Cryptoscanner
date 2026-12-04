# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T06:19:38.925575+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47279794677
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 7ecceb03f0a830b496fd23f5090ee3b0691e6771 (atomic ledger/results publication)
**Ledger generation:** 2961 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02024 | 67.288 | 27.288 | +1.05% | +5.99% | 6.71x | 39.7 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.0968 | 62.629 | 70.916 | +3.01% | -0.59% | 0.47x | 10.3 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | SPACE/USD | 0.00617 | 56.638 | 30.584 | +0.90% | +2.21% | 4.58x | 14.6 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5714 | 49.309 | 52.309 | +0.98% | -0.89% | 1.15x | 0.6 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1363 | 35.117 | 35.247 | +0.96% | +0.52% | 0.73x | 7.4 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 6 | TRIA/USD | 0.00254 | 30.147 | 21.593 | +1.24% | -1.29% | 2.89x | 35.5 | 2026-12-04T06:19:36.031424+00:00 | Not calibrated | WEAK 30/100 | EXTREME 89/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 70.916 | 0.0968 | -0.59% | 0.47x |
| 2 | PEARL/USD | 52.309 | 1.5714 | -0.89% | 1.15x |
| 3 | WIF/USD | 35.247 | 0.1363 | +0.52% | 0.73x |
| 4 | SPACE/USD | 30.584 | 0.00617 | +2.21% | 4.58x |
| 5 | FIGHT/USD | 27.288 | 0.02024 | +5.99% | 6.71x |
| 6 | TRIA/USD | 21.593 | 0.00254 | -1.29% | 2.89x |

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

- Persisted scans: 2961; predictions: 27064; observations: 1796210.
- Matured sampled outcomes across 1/6/24/48h: 74538; gap abstentions: 29503. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47279794677 · **Generation:** 2961 · **Legacy run:** 47279794677
**Main quote time:** 2026-12-04T06:19:38.925575+00:00 · **Legacy report time:** 2026-12-04T06:20:40.624421+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02024 | 67.29 | +5.99% | 6.71x | STRONG 74/100 | VERY_HIGH 77/100 | Watch |
| 2 | ALGO/USD | 0.0968 | 62.63 | -0.59% | 0.47x | WEAK 31/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | SPACE/USD ⭐ | 0.00617 | 56.64 | +2.21% | 4.58x | STRONG 88/100 | VERY_HIGH 73/100 | Watch |
| 4 | PEARL/USD | 1.5714 | 49.31 | -0.89% | 1.15x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | WIF/USD ⭐ | 0.1363 | 35.12 | +0.52% | 0.73x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 6 | TRIA/USD ⭐ | 0.00254 | 30.15 | -1.29% | 2.89x | WEAK 40/100 | EXTREME 89/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | TRIA/USD ⭐ | 0.00255 | 53.62 | +1.20% | 3.37x | 2810 | STRONG 77/100 | VERY_HIGH 79/100 | Watch |
| 2 | SPACE/USD ⭐ | 0.00617 | 45.45 | +1.23% | 23.79x | 4703 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 3 | WIF/USD ⭐ | 0.1363 | 33.22 | +0.52% | 1.30x | 2113 | MODERATE 57/100 | HIGH 66/100 | Watch |

**Same-run overlap:** SPACE/USD, WIF/USD, TRIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
