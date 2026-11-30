# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T18:04:33.135142+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46479372520
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 7245b056e8badeed0eda135d1ac4a7bb3019b6f1 (atomic ledger/results publication)
**Ledger generation:** 2476 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 629; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 611; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SKY/USD | 0.04933 | 82.490 | 66.982 | +5.29% | +0.10% | 2.78x | 12.2 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.747 | 67.477 | 72.272 | +5.36% | +0.81% | 0.12x | 1.3 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | 2Z/USD | 0.01713 | 66.519 | 62.075 | +9.25% | -0.80% | 1.84x | 29.2 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.9801 | 65.350 | 58.812 | +0.88% | +0.28% | 1.51x | 4.7 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 5 | AVAX/USD | 6.411 | 62.456 | 46.599 | +0.39% | +0.17% | 2.97x | 1.6 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ZEC/USD | 766.26 | 62.452 | 66.318 | +2.11% | -0.22% | 0.72x | 6.9 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XDG/USD | 0.0580346 | 52.610 | 62.159 | +1.04% | -0.03% | 0.06x | 0.2 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SENT/USD | 0.024582 | 46.733 | 49.814 | +3.04% | -0.12% | 0.75x | 4.5 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.094457 | 44.883 | 53.741 | +3.50% | -0.65% | 0.44x | 6.2 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 10 | DOT/USD | 0.6427 | 39.240 | 43.096 | +1.90% | +0.52% | 0.36x | 6.2 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | ATOM/USD | 1.1694 | 28.428 | 31.834 | +0.67% | -0.01% | 0.66x | 9.4 | 2026-11-30T18:04:26.965912+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 72.272 | 0.747 | +0.81% | 0.12x |
| 2 | SKY/USD | 66.982 | 0.04933 | +0.10% | 2.78x |
| 3 | ZEC/USD | 66.318 | 766.26 | -0.22% | 0.72x |
| 4 | XDG/USD | 62.159 | 0.0580346 | -0.03% | 0.06x |
| 5 | 2Z/USD | 62.075 | 0.01713 | -0.80% | 1.84x |
| 6 | NEAR/USD | 58.812 | 2.9801 | +0.28% | 1.51x |
| 7 | CAP/USD | 53.741 | 0.094457 | -0.65% | 0.44x |
| 8 | SENT/USD | 49.814 | 0.024582 | -0.12% | 0.75x |
| 9 | AVAX/USD | 46.599 | 6.411 | +0.17% | 2.97x |
| 10 | DOT/USD | 43.096 | 0.6427 | +0.52% | 0.36x |
| 11 | ATOM/USD | 31.834 | 1.1694 | -0.01% | 0.66x |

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

- Persisted scans: 2476; predictions: 22053; observations: 1500308.
- Matured sampled outcomes across 1/6/24/48h: 57250; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 194 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46479372520 · **Generation:** 2476 · **Legacy run:** 46479372520
**Main quote time:** 2026-11-30T18:04:33.135142+00:00 · **Legacy report time:** 2026-11-30T18:05:20.657864+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04933 | 82.49 | +0.10% | 2.78x | STRONG 91/100 | HIGH 66/100 | Watch |
| 2 | TRUMP/USD | 0.747 | 67.48 | +0.81% | 0.12x | MODERATE 64/100 | VERY_HIGH 75/100 | Watch |
| 3 | 2Z/USD | 0.01713 | 66.52 | -0.80% | 1.84x | WEAK 43/100 | VERY_HIGH 78/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.9801 | 65.35 | +0.28% | 1.51x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 5 | AVAX/USD | 6.411 | 62.46 | +0.17% | 2.97x | STRONG 76/100 | HIGH 55/100 | Watch |
| 6 | ZEC/USD | 766.26 | 62.45 | -0.22% | 0.72x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 7 | XDG/USD | 0.0580346 | 52.61 | -0.03% | 0.06x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SENT/USD | 0.024582 | 46.73 | -0.12% | 0.75x | WEAK 28/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | CAP/USD | 0.094457 | 44.88 | -0.65% | 0.44x | WEAK 27/100 | VERY_HIGH 81/100 | Do nothing |
| 10 | DOT/USD | 0.6427 | 39.24 | +0.52% | 0.36x | MODERATE 50/100 | VERY_HIGH 75/100 | Watch |
| 11 | ATOM/USD | 1.1694 | 28.43 | -0.01% | 0.66x | WEAK 19/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SKY/USD ⭐ | 0.04927 | 80.71 | +0.43% | 2.45x | 6550 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | NEAR/USD ⭐ | 2.9755 | 65.55 | +0.29% | 2.17x | 12327 | STRONG 98/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** SKY/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
