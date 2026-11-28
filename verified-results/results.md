# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-28T19:22:52.427711+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46180570293
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 6c5b1d465ea0112389870bd2075a87ad9a744648 (atomic ledger/results publication)
**Ledger generation:** 2196 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 14.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05235 | 78.605 | 79.334 | +4.20% | +0.23% | 0.81x | 7.7 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 2 | MNT/USD | 0.3942 | 67.103 | 70.873 | +7.06% | -0.03% | 0.64x | 10.2 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | WEAK 34/100 | EXTREME 94/100 | Do nothing | WATCH |
| 3 | VVV/USD | 26.497 | 61.893 | 58.671 | +2.90% | +0.08% | 1.28x | 6.8 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | MODERATE 56/100 | HIGH 55/100 | Watch | WATCH |
| 4 | CC/USD | 0.07527 | 57.971 | 43.959 | +1.51% | +0.21% | 2.29x | 2.7 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | STRONG 84/100 | HIGH 60/100 | Watch | WATCH |
| 5 | XMR/USD | 420.09 | 48.984 | 66.442 | +3.15% | -3.33% | 0.92x | 21.2 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing | WATCH |
| 6 | PEARL/USD | 1.7176 | 42.820 | 32.069 | +1.04% | -0.85% | 3.06x | 16.8 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | AKE/USD | 0.00112662 | 39.104 | 38.784 | +3.69% | +0.82% | 0.62x | 42.9 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | WEAK 35/100 | EXTREME 97/100 | Do nothing | WATCH |
| 8 | BCH/USD | 208.53 | 34.402 | 36.159 | +0.74% | -0.54% | 1.10x | 5.3 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 9 | SENT/USD | 0.024156 | 33.191 | 40.461 | +1.86% | -0.10% | 0.32x | 7.8 | 2026-11-28T19:22:47.368400+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 79.334 | 0.05235 | +0.23% | 0.81x |
| 2 | MNT/USD | 70.873 | 0.3942 | -0.03% | 0.64x |
| 3 | XMR/USD | 66.442 | 420.09 | -3.33% | 0.92x |
| 4 | VVV/USD | 58.671 | 26.497 | +0.08% | 1.28x |
| 5 | CC/USD | 43.959 | 0.07527 | +0.21% | 2.29x |
| 6 | SENT/USD | 40.461 | 0.024156 | -0.10% | 0.32x |
| 7 | AKE/USD | 38.784 | 0.00112662 | +0.82% | 0.62x |
| 8 | BCH/USD | 36.159 | 208.53 | -0.54% | 1.10x |
| 9 | PEARL/USD | 32.069 | 1.7176 | -0.85% | 3.06x |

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

- Persisted scans: 2196; predictions: 19393; observations: 1329836.
- Matured sampled outcomes across 1/6/24/48h: 47301; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 158 (sampled only; not a success-rate estimate).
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

**Writer:** 46180570293 · **Generation:** 2196 · **Legacy run:** 46180570293
**Main quote time:** 2026-11-28T19:22:52.427711+00:00 · **Legacy report time:** 2026-11-28T19:23:41.083544+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05235 | 78.60 | +0.23% | 0.81x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 2 | MNT/USD | 0.3942 | 67.10 | -0.03% | 0.64x | WEAK 34/100 | EXTREME 94/100 | Do nothing |
| 3 | VVV/USD ⭐ | 26.497 | 61.89 | +0.08% | 1.28x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 4 | CC/USD ⭐ | 0.07527 | 57.97 | +0.21% | 2.29x | STRONG 94/100 | HIGH 60/100 | Consider small entry |
| 5 | XMR/USD | 420.09 | 48.98 | -3.33% | 0.92x | WEAK 19/100 | VERY_HIGH 84/100 | Do nothing |
| 6 | PEARL/USD | 1.7176 | 42.82 | -0.85% | 3.06x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 7 | AKE/USD | 0.00112662 | 39.10 | +0.82% | 0.62x | WEAK 35/100 | EXTREME 97/100 | Do nothing |
| 8 | BCH/USD | 208.53 | 34.40 | -0.54% | 1.10x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 9 | SENT/USD | 0.024156 | 33.19 | -0.10% | 0.32x | WEAK 22/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.507 | 66.40 | +0.08% | 1.28x | 6656 | MODERATE 68/100 | HIGH 55/100 | Watch |
| 2 | CC/USD ⭐ | 0.07537 | 57.44 | +0.21% | 2.29x | 4979 | STRONG 94/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** VVV/USD, CC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
