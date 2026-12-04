# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-04T10:29:28.022873+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47315638568
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** c5fcc3bd0258f34ece779146283048ccf2120f2d (atomic ledger/results publication)
**Ledger generation:** 2986 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10311 | 97.897 | 94.667 | +9.73% | +1.52% | 0.56x | 10.7 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PIEVERSE/USD | 2.7716 | 93.488 | 63.570 | +8.09% | +2.98% | 8.69x | 29.3 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | STRONG 92/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ASTER/USD | 0.40492 | 69.451 | 44.822 | +0.77% | +1.93% | 4.59x | 12.1 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | STRONG 85/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUMP/USD | 0.8217 | 62.609 | 39.074 | +0.39% | +1.71% | 2.72x | 12.2 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | STRONG 81/100 | HIGH 61/100 | Watch | WATCH |
| 5 | WIF/USD | 0.138 | 52.170 | 40.423 | +2.22% | +1.40% | 1.47x | 14.5 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | MODERATE 66/100 | HIGH 66/100 | Watch | WATCH |
| 6 | STABLE/USD | 0.02278 | 46.575 | 55.391 | +5.22% | -0.92% | 0.58x | 26.4 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | WEAK 18/100 | EXTREME 93/100 | Do nothing | WATCH |
| 7 | BILL/USD | 0.004528 | 46.339 | 46.306 | +2.89% | +0.67% | 0.67x | 15.5 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | DCR/USD | 9.855 | 36.997 | 34.520 | +0.54% | +0.28% | 1.11x | 1.0 | 2026-12-04T10:29:21.571359+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 74/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 94.667 | 0.10311 | +1.52% | 0.56x |
| 2 | PIEVERSE/USD | 63.570 | 2.7716 | +2.98% | 8.69x |
| 3 | STABLE/USD | 55.391 | 0.02278 | -0.92% | 0.58x |
| 4 | BILL/USD | 46.306 | 0.004528 | +0.67% | 0.67x |
| 5 | ASTER/USD | 44.822 | 0.40492 | +1.93% | 4.59x |
| 6 | WIF/USD | 40.423 | 0.138 | +1.40% | 1.47x |
| 7 | TRUMP/USD | 39.074 | 0.8217 | +1.71% | 2.72x |
| 8 | DCR/USD | 34.520 | 9.855 | +0.28% | 1.11x |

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

- Persisted scans: 2986; predictions: 27243; observations: 1811435.
- Matured sampled outcomes across 1/6/24/48h: 75004; gap abstentions: 29771. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 407 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47315638568 · **Generation:** 2986 · **Legacy run:** 47315638568
**Main quote time:** 2026-12-04T10:29:28.022873+00:00 · **Legacy report time:** 2026-12-04T10:30:19.421193+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10311 | 97.90 | +1.52% | 0.56x | STRONG 74/100 | VERY_HIGH 76/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 2.7716 | 93.49 | +2.98% | 8.69x | STRONG 100/100 | VERY_HIGH 72/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40492 | 69.45 | +1.93% | 4.59x | STRONG 95/100 | HIGH 61/100 | Consider small entry |
| 4 | TRUMP/USD | 0.8217 | 62.61 | +1.71% | 2.72x | STRONG 81/100 | HIGH 61/100 | Watch |
| 5 | WIF/USD ⭐ | 0.138 | 52.17 | +1.40% | 1.47x | STRONG 76/100 | HIGH 66/100 | Watch |
| 6 | STABLE/USD | 0.02278 | 46.57 | -0.92% | 0.58x | WEAK 18/100 | EXTREME 93/100 | Do nothing |
| 7 | BILL/USD | 0.004528 | 46.34 | +0.67% | 0.67x | MODERATE 48/100 | VERY_HIGH 81/100 | Watch |
| 8 | DCR/USD ⭐ | 9.855 | 37.00 | +0.28% | 1.11x | MODERATE 63/100 | VERY_HIGH 74/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PIEVERSE/USD ⭐ | 2.7291 | 82.32 | +3.17% | 8.12x | 1965 | STRONG 91/100 | VERY_HIGH 82/100 | Watch |
| 2 | WIF/USD ⭐ | 0.1378 | 51.40 | +1.69% | 1.48x | 2187 | STRONG 76/100 | HIGH 66/100 | Watch |
| 3 | ASTER/USD ⭐ | 0.40492 | 51.35 | +0.94% | 4.87x | 10586 | STRONG 86/100 | HIGH 61/100 | Consider small entry |
| 4 | DCR/USD ⭐ | 9.854 | 44.75 | +0.54% | 1.26x | 3331 | MODERATE 67/100 | HIGH 67/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, ASTER/USD, WIF/USD, DCR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
