# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-29T00:57:57.400773+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46208645569
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 84cd2c3b118fc4fd32d1420a3965c7989eabce67 (atomic ledger/results publication)
**Ledger generation:** 2230 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 11.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05352 | 78.741 | 61.007 | +1.63% | +0.55% | 5.92x | 7.5 | 2026-11-29T00:57:54.524462+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | SYRUP/USD | 0.06565 | 34.197 | 28.763 | +0.34% | +0.27% | 1.41x | 9.1 | 2026-11-29T00:57:54.524462+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 3 | WIF/USD | 0.1365 | 33.421 | 34.113 | +0.89% | -0.07% | 0.97x | 7.3 | 2026-11-29T00:57:54.524462+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 4 | ONDO/USD | 0.28801 | 26.058 | 36.688 | +0.61% | -0.72% | 0.30x | 5.6 | 2026-11-29T00:57:54.524462+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 61.007 | 0.05352 | +0.55% | 5.92x |
| 2 | ONDO/USD | 36.688 | 0.28801 | -0.72% | 0.30x |
| 3 | WIF/USD | 34.113 | 0.1365 | -0.07% | 0.97x |
| 4 | SYRUP/USD | 28.763 | 0.06565 | +0.27% | 1.41x |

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

- Persisted scans: 2230; predictions: 19598; observations: 1350508.
- Matured sampled outcomes across 1/6/24/48h: 48464; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 159 (sampled only; not a success-rate estimate).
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

**Writer:** 46208645569 · **Generation:** 2230 · **Legacy run:** 46208645569
**Main quote time:** 2026-11-29T00:57:57.400773+00:00 · **Legacy report time:** 2026-11-29T00:58:40.862223+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.05352 | 78.74 | +0.55% | 5.92x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SYRUP/USD ⭐ | 0.06565 | 34.20 | +0.27% | 1.41x | STRONG 72/100 | HIGH 67/100 | Watch |
| 3 | WIF/USD | 0.1365 | 33.42 | -0.07% | 0.97x | WEAK 22/100 | VERY_HIGH 80/100 | Do nothing |
| 4 | ONDO/USD | 0.28801 | 26.06 | -0.72% | 0.30x | WEAK 18/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.0535 | 64.79 | +0.55% | 5.92x | 17011 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 2 | LTC/USD | 43.85 | 47.99 | +0.30% | 1.31x | 11177 | MODERATE 69/100 | HIGH 55/100 | Watch |
| 3 | SYRUP/USD ⭐ | 0.06565 | 21.38 | +0.27% | 1.41x | 1717 | MODERATE 66/100 | HIGH 67/100 | Watch |

**Same-run overlap:** NIGHT/USD, SYRUP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
