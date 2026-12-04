# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T12:04:30.087484+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47330106302
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 703c74e1e22357a0c6fd3941ccf0bf3ee0fba3dc (atomic ledger/results publication)
**Ledger generation:** 2995 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 4s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 593; OHLC screened: 12.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10323 | 88.390 | 94.671 | +9.85% | +0.11% | 0.32x | 10.7 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | STABLE/USD | 0.02373 | 81.034 | 64.548 | +9.61% | +0.30% | 4.31x | 25.2 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | STRONG 86/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | PIEVERSE/USD | 2.8035 | 69.296 | 67.686 | +9.34% | +1.63% | 0.35x | 21.5 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | MODERATE 55/100 | EXTREME 87/100 | Do nothing | WATCH |
| 4 | WIF/USD | 0.1371 | 42.766 | 39.295 | +1.56% | -0.29% | 1.49x | 7.3 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 5 | BASED/USD | 0.04212 | 35.664 | 38.746 | +2.83% | -1.45% | 1.42x | 23.7 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | WEAK 28/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.090716 | 28.282 | 34.570 | +0.75% | +0.35% | 0.19x | 6.1 | 2026-12-04T12:04:26.587352+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.671 | 0.10323 | +0.11% | 0.32x |
| 2 | PIEVERSE/USD | 67.686 | 2.8035 | +1.63% | 0.35x |
| 3 | STABLE/USD | 64.548 | 0.02373 | +0.30% | 4.31x |
| 4 | WIF/USD | 39.295 | 0.1371 | -0.29% | 1.49x |
| 5 | BASED/USD | 38.746 | 0.04212 | -1.45% | 1.42x |
| 6 | CAP/USD | 34.570 | 0.090716 | +0.35% | 0.19x |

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

- Persisted scans: 2995; predictions: 27307; observations: 1816868.
- Matured sampled outcomes across 1/6/24/48h: 75145; gap abstentions: 29850. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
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

**Writer:** 47330106302 · **Generation:** 2995 · **Legacy run:** 47330106302
**Main quote time:** 2026-12-04T12:04:30.087484+00:00 · **Legacy report time:** 2026-12-04T12:05:23.968537+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10323 | 88.39 | +0.11% | 0.32x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 2 | STABLE/USD | 0.02373 | 81.03 | +0.30% | 4.31x | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | PIEVERSE/USD | 2.8035 | 69.30 | +1.63% | 0.35x | MODERATE 55/100 | EXTREME 87/100 | Do nothing |
| 4 | WIF/USD ⭐ | 0.1371 | 42.77 | -0.29% | 1.49x | MODERATE 51/100 | HIGH 66/100 | Watch |
| 5 | BASED/USD | 0.04212 | 35.66 | -1.45% | 1.42x | WEAK 28/100 | EXTREME 89/100 | Do nothing |
| 6 | CAP/USD | 0.090716 | 28.28 | +0.35% | 0.19x | WEAK 44/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | WIF/USD ⭐ | 0.1376 | 46.86 | +0.51% | 1.60x | 2178 | STRONG 78/100 | HIGH 60/100 | Consider small entry |
| 2 | XPL/USD | 0.04587 | 44.22 | +0.35% | 2.05x | 6604 | STRONG 77/100 | HIGH 60/100 | Watch |

**Same-run overlap:** WIF/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
