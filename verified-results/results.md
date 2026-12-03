# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T23:29:30.143748+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47227040675
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 4643092b38533ac2a43117b0cbd0c2c2f5483068 (atomic ledger/results publication)
**Ledger generation:** 2922 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.051 | 102.132 | 97.301 | +6.96% | -1.00% | 1.99x | 2.0 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 2 | PEARL/USD | 1.5628 | 96.588 | 92.620 | +6.79% | +0.55% | 1.12x | 2.6 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | STRONG 83/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NEAR/USD | 3.4661 | 86.494 | 94.661 | +10.33% | -0.92% | 0.65x | 10.7 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | XAUT/USD | 3709.9 | 78.560 | 63.749 | +2.14% | -0.04% | 11.93x | 0.3 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TRUMP/USD | 0.816 | 69.056 | 75.098 | +5.21% | -0.97% | 0.88x | 6.1 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | INJ/USD | 6.284 | 67.551 | 81.233 | +4.32% | -0.93% | 0.10x | 8.0 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.08 | 66.395 | 62.398 | +1.39% | -0.81% | 1.80x | 4.6 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.61308 | 63.653 | 60.363 | +4.48% | -0.46% | 1.56x | 15.7 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 9 | PAXG/USD | 3711.72 | 62.467 | 70.359 | +2.27% | +0.02% | 0.20x | 1.1 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | JUP/USD | 0.23622 | 56.120 | 55.152 | +3.65% | -0.50% | 1.35x | 11.0 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 11 | DGAI/USD | 0.8861 | 50.069 | 46.380 | +0.79% | +0.33% | 1.20x | 7.7 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XPL/USD | 0.04564 | 34.465 | 33.756 | +0.42% | -0.24% | 1.19x | 6.6 | 2026-12-03T23:29:21.787398+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.301 | 0.051 | -1.00% | 1.99x |
| 2 | NEAR/USD | 94.661 | 3.4661 | -0.92% | 0.65x |
| 3 | PEARL/USD | 92.620 | 1.5628 | +0.55% | 1.12x |
| 4 | INJ/USD | 81.233 | 6.284 | -0.93% | 0.10x |
| 5 | TRUMP/USD | 75.098 | 0.816 | -0.97% | 0.88x |
| 6 | PAXG/USD | 70.359 | 3711.72 | +0.02% | 0.20x |
| 7 | XAUT/USD | 63.749 | 3709.9 | -0.04% | 11.93x |
| 8 | HYPE/USD | 62.398 | 65.08 | -0.81% | 1.80x |
| 9 | MORPHO/USD | 60.363 | 1.61308 | -0.46% | 1.56x |
| 10 | JUP/USD | 55.152 | 0.23622 | -0.50% | 1.35x |
| 11 | DGAI/USD | 46.380 | 0.8861 | +0.33% | 1.20x |
| 12 | XPL/USD | 33.756 | 0.04564 | -0.24% | 1.19x |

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

- Persisted scans: 2922; predictions: 26745; observations: 1772459.
- Matured sampled outcomes across 1/6/24/48h: 73711; gap abstentions: 28659. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47227040675 · **Generation:** 2922 · **Legacy run:** 47227040675
**Main quote time:** 2026-12-03T23:29:30.143748+00:00 · **Legacy report time:** 2026-12-03T23:30:20.240597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.051 | 102.13 | -1.00% | 1.99x | STRONG 70/100 | HIGH 65/100 | Watch |
| 2 | PEARL/USD | 1.5628 | 96.59 | +0.55% | 1.12x | STRONG 83/100 | HIGH 62/100 | Watch |
| 3 | NEAR/USD | 3.4661 | 86.49 | -0.92% | 0.65x | WEAK 43/100 | VERY_HIGH 82/100 | Watch |
| 4 | XAUT/USD | 3709.9 | 78.56 | -0.04% | 11.93x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 5 | TRUMP/USD | 0.816 | 69.06 | -0.97% | 0.88x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | INJ/USD | 6.284 | 67.55 | -0.93% | 0.10x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | HYPE/USD | 65.08 | 66.39 | -0.81% | 1.80x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 8 | MORPHO/USD | 1.61308 | 63.65 | -0.46% | 1.56x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 9 | PAXG/USD | 3711.72 | 62.47 | +0.02% | 0.20x | MODERATE 51/100 | VERY_HIGH 70/100 | Watch |
| 10 | JUP/USD | 0.23622 | 56.12 | -0.50% | 1.35x | WEAK 43/100 | VERY_HIGH 72/100 | Watch |
| 11 | DGAI/USD | 0.8861 | 50.07 | +0.33% | 1.20x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 12 | XPL/USD | 0.04564 | 34.47 | -0.24% | 1.19x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |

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
