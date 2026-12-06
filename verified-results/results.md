# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T04:45:32.052203+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47609283044
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3470e52afb6dccc39338e3120130e537d6ebeb47 (atomic ledger/results publication)
**Ledger generation:** 3200 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ETH/USD | 1389.86 | 94.841 | 86.301 | +4.67% | -0.56% | 2.13x | 2.7 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PEAQ/USD | 0.02032 | 85.977 | 70.977 | +7.68% | +0.00% | 3.75x | 9.8 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | STRONG 88/100 | HIGH 67/100 | Watch | WATCH |
| 3 | SOL/USD | 58.73 | 83.749 | 81.134 | +3.85% | -0.41% | 1.47x | 1.7 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 147.0377 | 78.621 | 66.177 | +2.02% | -0.51% | 2.57x | 5.9 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XDG/USD | 0.0452306 | 77.129 | 66.463 | +1.66% | -0.38% | 2.26x | 0.4 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 6 | BNB/USD | 438.83 | 77.010 | 73.285 | +3.31% | -0.54% | 1.64x | 3.2 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 7 | HYPE/USD | 61.02 | 76.839 | 79.837 | +3.90% | -0.72% | 1.06x | 4.9 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 8 | UNI/USD | 3.8085 | 74.536 | 64.279 | +1.70% | -0.52% | 2.29x | 5.3 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XMR/USD | 257.25 | 73.397 | 75.876 | +3.93% | -0.31% | 0.91x | 13.2 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | AVAX/USD | 5.424 | 71.985 | 60.374 | +1.44% | -0.68% | 4.51x | 3.7 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 11 | XBT/USD | 44079 | 69.287 | 72.090 | +2.44% | -0.55% | 0.99x | 0.0 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 12 | LTC/USD | 32.82 | 67.025 | 66.069 | +1.80% | -0.33% | 1.26x | 3.0 | 2026-12-06T04:45:24.254490+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 86.301 | 1389.86 | -0.56% | 2.13x |
| 2 | SOL/USD | 81.134 | 58.73 | -0.41% | 1.47x |
| 3 | HYPE/USD | 79.837 | 61.02 | -0.72% | 1.06x |
| 4 | XMR/USD | 75.876 | 257.25 | -0.31% | 0.91x |
| 5 | BNB/USD | 73.285 | 438.83 | -0.54% | 1.64x |
| 6 | XBT/USD | 72.090 | 44079 | -0.55% | 0.99x |
| 7 | PEAQ/USD | 70.977 | 0.02032 | +0.00% | 3.75x |
| 8 | XDG/USD | 66.463 | 0.0452306 | -0.38% | 2.26x |
| 9 | TAO/USD | 66.177 | 147.0377 | -0.51% | 2.57x |
| 10 | LTC/USD | 66.069 | 32.82 | -0.33% | 1.26x |
| 11 | UNI/USD | 64.279 | 3.8085 | -0.52% | 2.29x |
| 12 | AVAX/USD | 60.374 | 5.424 | -0.68% | 4.51x |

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

- Persisted scans: 3200; predictions: 29361; observations: 1940746.
- Matured sampled outcomes across 1/6/24/48h: 82125; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 481 (sampled only; not a success-rate estimate).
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

**Writer:** 47609283044 · **Generation:** 3200 · **Legacy run:** 47609283044
**Main quote time:** 2026-12-06T04:45:32.052203+00:00 · **Legacy report time:** 2026-12-06T04:45:56.028394+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD | 1389.86 | 94.84 | -0.56% | 2.13x | STRONG 77/100 | HIGH 61/100 | Watch |
| 2 | PEAQ/USD | 0.02032 | 85.98 | +0.00% | 3.75x | STRONG 88/100 | HIGH 67/100 | Watch |
| 3 | SOL/USD | 58.73 | 83.75 | -0.41% | 1.47x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 147.0377 | 78.62 | -0.51% | 2.57x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | XDG/USD | 0.0452306 | 77.13 | -0.38% | 2.26x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 6 | BNB/USD | 438.83 | 77.01 | -0.54% | 1.64x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 7 | HYPE/USD | 61.02 | 76.84 | -0.72% | 1.06x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 8 | UNI/USD | 3.8085 | 74.54 | -0.52% | 2.29x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | XMR/USD | 257.25 | 73.40 | -0.31% | 0.91x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 10 | AVAX/USD | 5.424 | 71.98 | -0.68% | 4.51x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 11 | XBT/USD | 44079 | 69.29 | -0.55% | 0.99x | WEAK 40/100 | HIGH 68/100 | Watch |
| 12 | LTC/USD | 32.82 | 67.02 | -0.33% | 1.26x | WEAK 44/100 | HIGH 61/100 | Watch |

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
