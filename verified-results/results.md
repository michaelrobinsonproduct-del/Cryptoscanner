# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T09:24:52.349429+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51296339448
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0cd557e8cbf88e51c42e400f2eaeb867c016d205 (atomic ledger/results publication)
**Ledger generation:** 5135 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ONDO/USD | 0.15827 | 65.490 | 44.665 | +0.92% | +1.17% | 30.81x | 13.9 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | STRONG 83/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRX/USD | 0.283891 | 59.434 | 44.364 | +0.33% | +0.01% | 5.83x | 0.4 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 3 | VVV/USD | 29.956 | 55.764 | 58.852 | +1.33% | -0.24% | 0.81x | 8.4 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 4 | MON/USD | 0.00825 | 46.215 | 49.289 | +3.25% | +0.36% | 0.51x | 24.3 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | ENSO/USD | 0.3313 | 27.713 | 29.629 | +0.91% | +0.24% | 0.69x | 15.1 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | WEAK 39/100 | EXTREME 88/100 | Do nothing | WATCH |
| 6 | TRUMP/USD | 0.7637 | 27.123 | 33.078 | +0.45% | +0.45% | 0.18x | 3.9 | 2026-12-23T09:24:45.830042+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 58.852 | 29.956 | -0.24% | 0.81x |
| 2 | MON/USD | 49.289 | 0.00825 | +0.36% | 0.51x |
| 3 | ONDO/USD | 44.665 | 0.15827 | +1.17% | 30.81x |
| 4 | TRX/USD | 44.364 | 0.283891 | +0.01% | 5.83x |
| 5 | TRUMP/USD | 33.078 | 0.7637 | +0.45% | 0.18x |
| 6 | ENSO/USD | 29.629 | 0.3313 | +0.24% | 0.69x |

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

- Persisted scans: 5135; predictions: 49796; observations: 3101387.
- Matured sampled outcomes across 1/6/24/48h: 146297; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1033 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51296339448 · **Generation:** 5135 · **Legacy run:** 51296339448
**Main quote time:** 2026-12-23T09:24:52.349429+00:00 · **Legacy report time:** 2026-12-23T09:25:33.767807+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15827 | 65.49 | +1.17% | 30.81x | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 2 | TRX/USD | 0.283891 | 59.43 | +0.01% | 5.83x | STRONG 75/100 | HIGH 55/100 | Watch |
| 3 | VVV/USD | 29.956 | 55.76 | -0.24% | 0.81x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 4 | MON/USD | 0.00825 | 46.22 | +0.36% | 0.51x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 5 | ENSO/USD | 0.3313 | 27.71 | +0.24% | 0.69x | WEAK 39/100 | EXTREME 88/100 | Do nothing |
| 6 | TRUMP/USD | 0.7637 | 27.12 | +0.45% | 0.18x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD ⭐ | 0.15827 | 53.61 | +1.14% | 15.78x | 14579 | STRONG 87/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** ONDO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
