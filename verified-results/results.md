# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T07:54:55.827697+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51279827494
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bd1834ae8191493d256911928ddac9ee5c07fd12 (atomic ledger/results publication)
**Ledger generation:** 5127 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 9.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.151 | 86.085 | 64.634 | +1.99% | +1.29% | 10.63x | 8.6 | 2026-12-23T07:54:53.177341+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | JTO/USD | 0.15017 | 54.011 | 36.438 | +1.92% | +0.51% | 4.09x | 16.7 | 2026-12-23T07:54:53.177341+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | TRX/USD | 0.283965 | 38.264 | 43.968 | +0.35% | +0.09% | 0.38x | 1.5 | 2026-12-23T07:54:53.177341+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | MON/USD | 0.00804 | 32.245 | 30.024 | +0.63% | -0.25% | 1.35x | 24.9 | 2026-12-23T07:54:53.177341+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 4.0343 | 27.475 | 30.252 | +1.17% | +0.77% | 0.34x | 20.6 | 2026-12-23T07:54:53.177341+00:00 | Not calibrated | WEAK 34/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 64.634 | 30.151 | +1.29% | 10.63x |
| 2 | TRX/USD | 43.968 | 0.283965 | +0.09% | 0.38x |
| 3 | JTO/USD | 36.438 | 0.15017 | +0.51% | 4.09x |
| 4 | PIEVERSE/USD | 30.252 | 4.0343 | +0.77% | 0.34x |
| 5 | MON/USD | 30.024 | 0.00804 | -0.25% | 1.35x |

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

- Persisted scans: 5127; predictions: 49755; observations: 3096579.
- Matured sampled outcomes across 1/6/24/48h: 146121; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51279827494 · **Generation:** 5127 · **Legacy run:** 51279827494
**Main quote time:** 2026-12-23T07:54:55.827697+00:00 · **Legacy report time:** 2026-12-23T07:55:47.980897+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.151 | 86.08 | +1.29% | 10.63x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | JTO/USD ⭐ | 0.15017 | 54.01 | +0.51% | 4.09x | STRONG 87/100 | VERY_HIGH 73/100 | Watch |
| 3 | TRX/USD | 0.283965 | 38.26 | +0.09% | 0.38x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |
| 4 | MON/USD ⭐ | 0.00804 | 32.25 | -0.25% | 1.35x | WEAK 36/100 | VERY_HIGH 73/100 | Watch |
| 5 | PIEVERSE/USD | 4.0343 | 27.48 | +0.77% | 0.34x | WEAK 34/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.151 | 65.84 | +1.17% | 1.25x | 9112 | STRONG 78/100 | HIGH 62/100 | Watch |
| 2 | JTO/USD ⭐ | 0.15051 | 53.56 | +0.57% | 4.22x | 2068 | STRONG 77/100 | EXTREME 89/100 | Do nothing |
| 3 | MON/USD ⭐ | 0.00804 | 36.42 | +0.12% | 1.42x | 5382 | MODERATE 53/100 | HIGH 67/100 | Watch |
| 4 | ONDO/USD | 0.15704 | 34.22 | +0.29% | 1.19x | 15009 | MODERATE 47/100 | HIGH 68/100 | Watch |

**Same-run overlap:** VVV/USD, JTO/USD, MON/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
