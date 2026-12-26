# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-26T16:26:24.255646+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51974319123
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 58e124283f15852402785c1b27b2c5b43a5d5e28 (atomic ledger/results publication)
**Ledger generation:** 5490 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FUN/USD | 0.0092 | 63.362 | 59.695 | +6.98% | +0.33% | 1.20x | 32.6 | 2026-12-26T16:26:20.053319+00:00 | Not calibrated | MODERATE 57/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | TAO/USD | 177.7902 | 59.748 | 66.966 | +2.34% | +0.35% | 0.10x | 8.8 | 2026-12-26T16:26:20.053319+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | CC/USD | 0.09024 | 46.632 | 47.117 | +1.72% | +0.30% | 0.80x | 5.5 | 2026-12-26T16:26:20.053319+00:00 | Not calibrated | MODERATE 53/100 | HIGH 62/100 | Watch | WATCH |
| 4 | DCR/USD | 7.667 | 22.287 | 26.602 | +0.82% | +0.01% | 0.56x | 19.6 | 2026-12-26T16:26:20.053319+00:00 | Not calibrated | WEAK 26/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 66.966 | 177.7902 | +0.35% | 0.10x |
| 2 | FUN/USD | 59.695 | 0.0092 | +0.33% | 1.20x |
| 3 | CC/USD | 47.117 | 0.09024 | +0.30% | 0.80x |
| 4 | DCR/USD | 26.602 | 7.667 | +0.01% | 0.56x |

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

- Persisted scans: 5490; predictions: 53158; observations: 3315278.
- Matured sampled outcomes across 1/6/24/48h: 160211; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1133 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51974319123 · **Generation:** 5490 · **Legacy run:** 51974319123
**Main quote time:** 2026-12-26T16:26:24.255646+00:00 · **Legacy report time:** 2026-12-26T16:26:52.641314+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FUN/USD ⭐ | 0.0092 | 63.36 | +0.33% | 1.20x | MODERATE 67/100 | EXTREME 86/100 | Do nothing |
| 2 | TAO/USD | 177.7902 | 59.75 | +0.35% | 0.10x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 3 | CC/USD | 0.09024 | 46.63 | +0.30% | 0.80x | MODERATE 53/100 | HIGH 62/100 | Watch |
| 4 | DCR/USD | 7.667 | 22.29 | +0.01% | 0.56x | WEAK 26/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD | 4.6168 | 67.40 | +1.80% | 1.20x | 1370 | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 2 | FUN/USD ⭐ | 0.00921 | 67.34 | +0.33% | 1.20x | 2032 | STRONG 74/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** FUN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
