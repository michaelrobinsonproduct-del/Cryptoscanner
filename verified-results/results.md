# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T06:08:45.154855+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52691654713
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cf711afcc0eeee41ef95531bad13a4d74fa3020e (atomic ledger/results publication)
**Ledger generation:** 5904 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09568 | 94.015 | 93.786 | +6.81% | +0.55% | 0.75x | 9.4 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003566 | 91.591 | 88.383 | +8.82% | +1.28% | 0.68x | 5.6 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ZEC/USD | 934.36 | 90.987 | 97.324 | +8.04% | +0.52% | 0.11x | 5.4 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04339 | 83.431 | 90.550 | +6.32% | +0.09% | 0.24x | 2.3 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.11606 | 78.665 | 67.322 | +2.13% | +1.71% | 1.28x | 5.2 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 6 | STRK/USD | 0.06375 | 78.309 | 90.380 | +8.64% | -2.55% | 1.07x | 6.3 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 7 | XBT/USD | 48730.2 | 73.548 | 65.298 | +1.47% | +0.44% | 1.61x | 0.0 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | ETH/USD | 1575.37 | 66.628 | 72.155 | +2.55% | +0.46% | 0.22x | 1.4 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | DASH/USD | 31.017 | 63.804 | 73.386 | +6.21% | -0.66% | 0.37x | 10.7 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | WEAK 32/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | NEAR/USD | 2.3321 | 61.041 | 66.859 | +2.31% | +0.33% | 0.25x | 8.6 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | HYPE/USD | 65.91 | 60.889 | 66.452 | +1.74% | +0.24% | 0.32x | 1.5 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | UNI/USD | 4.6375 | 60.153 | 67.246 | +2.76% | +0.49% | 0.04x | 6.9 | 2026-12-30T06:08:38.868066+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.324 | 934.36 | +0.52% | 0.11x |
| 2 | CC/USD | 93.786 | 0.09568 | +0.55% | 0.75x |
| 3 | NIGHT/USD | 90.550 | 0.04339 | +0.09% | 0.24x |
| 4 | STRK/USD | 90.380 | 0.06375 | -2.55% | 1.07x |
| 5 | PENGU/USD | 88.383 | 0.003566 | +1.28% | 0.68x |
| 6 | DASH/USD | 73.386 | 31.017 | -0.66% | 0.37x |
| 7 | ETH/USD | 72.155 | 1575.37 | +0.46% | 0.22x |
| 8 | ALGO/USD | 67.322 | 0.11606 | +1.71% | 1.28x |
| 9 | UNI/USD | 67.246 | 4.6375 | +0.49% | 0.04x |
| 10 | NEAR/USD | 66.859 | 2.3321 | +0.33% | 0.25x |
| 11 | HYPE/USD | 66.452 | 65.91 | +0.24% | 0.32x |
| 12 | XBT/USD | 65.298 | 48730.2 | +0.44% | 1.61x |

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

- Persisted scans: 5904; predictions: 56878; observations: 3565492.
- Matured sampled outcomes across 1/6/24/48h: 173345; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1163 (sampled only; not a success-rate estimate).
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

**Writer:** 52691654713 · **Generation:** 5904 · **Legacy run:** 52691654713
**Main quote time:** 2026-12-30T06:08:45.154855+00:00 · **Legacy report time:** 2026-12-30T06:09:16.004626+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09568 | 94.01 | +0.55% | 0.75x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 2 | PENGU/USD | 0.003566 | 91.59 | +1.28% | 0.68x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 3 | ZEC/USD | 934.36 | 90.99 | +0.52% | 0.11x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD | 0.04339 | 83.43 | +0.09% | 0.24x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.11606 | 78.67 | +1.71% | 1.28x | STRONG 74/100 | HIGH 55/100 | Watch |
| 6 | STRK/USD | 0.06375 | 78.31 | -2.55% | 1.07x | MODERATE 49/100 | VERY_HIGH 72/100 | Do nothing |
| 7 | XBT/USD ⭐ | 48730.2 | 73.55 | +0.44% | 1.61x | STRONG 92/100 | HIGH 55/100 | Consider small entry |
| 8 | ETH/USD | 1575.37 | 66.63 | +0.46% | 0.22x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 9 | DASH/USD | 31.017 | 63.80 | -0.66% | 0.37x | WEAK 32/100 | EXTREME 87/100 | Do nothing |
| 10 | NEAR/USD | 2.3321 | 61.04 | +0.33% | 0.25x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | HYPE/USD | 65.91 | 60.89 | +0.24% | 0.32x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 12 | UNI/USD | 4.6375 | 60.15 | +0.49% | 0.04x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48732.3 | 73.42 | +0.44% | 1.61x | 127391 | STRONG 92/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
