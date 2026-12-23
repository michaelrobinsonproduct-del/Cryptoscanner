# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T07:43:27.523477+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51278126400
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 11ae60e99aa231510e62740ca6eb94e157fb3307 (atomic ledger/results publication)
**Ledger generation:** 5126 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 3s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 10.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 29.802 | 72.797 | 57.898 | +0.81% | -0.02% | 5.95x | 5.0 | 2026-12-23T07:43:24.191625+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TRX/USD | 0.283991 | 41.743 | 44.053 | +0.36% | -0.07% | 0.80x | 1.5 | 2026-12-23T07:43:24.191625+00:00 | Not calibrated | WEAK 26/100 | HIGH 68/100 | Do nothing | WATCH |
| 3 | MON/USD | 0.00803 | 30.765 | 29.085 | +0.50% | -0.50% | 1.42x | 25.0 | 2026-12-23T07:43:24.191625+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 4 | JTO/USD | 0.1498 | 29.419 | 36.235 | +1.67% | -0.33% | 0.48x | 13.3 | 2026-12-23T07:43:24.191625+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | PIEVERSE/USD | 4.0109 | 27.799 | 30.091 | +0.59% | +0.18% | 0.68x | 12.7 | 2026-12-23T07:43:24.191625+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 57.898 | 29.802 | -0.02% | 5.95x |
| 2 | TRX/USD | 44.053 | 0.283991 | -0.07% | 0.80x |
| 3 | JTO/USD | 36.235 | 0.1498 | -0.33% | 0.48x |
| 4 | PIEVERSE/USD | 30.091 | 4.0109 | +0.18% | 0.68x |
| 5 | MON/USD | 29.085 | 0.00803 | -0.50% | 1.42x |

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

- Persisted scans: 5126; predictions: 49750; observations: 3095978.
- Matured sampled outcomes across 1/6/24/48h: 146088; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1032 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51278126400 · **Generation:** 5126 · **Legacy run:** 51278126400
**Main quote time:** 2026-12-23T07:43:27.523477+00:00 · **Legacy report time:** 2026-12-23T07:44:06.889907+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 29.802 | 72.80 | -0.02% | 5.95x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | TRX/USD | 0.283991 | 41.74 | -0.07% | 0.80x | WEAK 26/100 | HIGH 68/100 | Do nothing |
| 3 | MON/USD | 0.00803 | 30.76 | -0.50% | 1.42x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 4 | JTO/USD | 0.1498 | 29.42 | -0.33% | 0.48x | WEAK 15/100 | EXTREME 94/100 | Do nothing |
| 5 | PIEVERSE/USD | 4.0109 | 27.80 | +0.18% | 0.68x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ONDO/USD | 0.15702 | 41.08 | +0.19% | 4.74x | 15105 | MODERATE 61/100 | HIGH 61/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
