# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T21:14:15.783106+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52614368764
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e44400f937c07841ce03423e3ee498b9a6aa30e8 (atomic ledger/results publication)
**Ledger generation:** 5852 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11223 | 100.561 | 86.987 | +5.27% | -0.29% | 4.92x | 9.8 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 857.95 | 88.386 | 87.902 | +5.01% | +0.86% | 0.62x | 4.3 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05879 | 81.879 | 81.975 | +7.87% | +1.21% | 0.38x | 18.8 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | ZAMA/USD | 0.03025 | 81.836 | 56.409 | +4.53% | +2.09% | 9.60x | 13.2 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.265 | 71.224 | 71.666 | +2.67% | +0.91% | 0.50x | 4.0 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CAP/USD | 0.103744 | 67.911 | 58.269 | +3.96% | +0.07% | 1.93x | 4.8 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | MODERATE 69/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PEARL/USD | 1.4265 | 58.200 | 68.907 | +5.04% | -0.93% | 0.40x | 6.3 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | TRX/USD | 0.286634 | 41.580 | 42.570 | +0.82% | +0.04% | 0.88x | 0.5 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | WEAK 41/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PENGU/USD | 0.003186 | 37.696 | 40.764 | +0.47% | +0.85% | 0.27x | 6.3 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | AKT/USD | 0.35 | 30.072 | 28.509 | +0.43% | +0.60% | 0.85x | 11.4 | 2026-12-29T21:14:07.438054+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 87.902 | 857.95 | +0.86% | 0.62x |
| 2 | ALGO/USD | 86.987 | 0.11223 | -0.29% | 4.92x |
| 3 | STRK/USD | 81.975 | 0.05879 | +1.21% | 0.38x |
| 4 | NEAR/USD | 71.666 | 2.265 | +0.91% | 0.50x |
| 5 | PEARL/USD | 68.907 | 1.4265 | -0.93% | 0.40x |
| 6 | CAP/USD | 58.269 | 0.103744 | +0.07% | 1.93x |
| 7 | ZAMA/USD | 56.409 | 0.03025 | +2.09% | 9.60x |
| 8 | TRX/USD | 42.570 | 0.286634 | +0.04% | 0.88x |
| 9 | PENGU/USD | 40.764 | 0.003186 | +0.85% | 0.27x |
| 10 | AKT/USD | 28.509 | 0.35 | +0.60% | 0.85x |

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

- Persisted scans: 5852; predictions: 56287; observations: 3534061.
- Matured sampled outcomes across 1/6/24/48h: 171423; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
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

**Writer:** 52614368764 · **Generation:** 5852 · **Legacy run:** 52614368764
**Main quote time:** 2026-12-29T21:14:15.783106+00:00 · **Legacy report time:** 2026-12-29T21:14:58.903640+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11223 | 100.56 | -0.29% | 4.92x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 857.95 | 88.39 | +0.86% | 0.62x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 3 | STRK/USD | 0.05879 | 81.88 | +1.21% | 0.38x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | ZAMA/USD ⭐ | 0.03025 | 81.84 | +2.09% | 9.60x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 5 | NEAR/USD | 2.265 | 71.22 | +0.91% | 0.50x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 6 | CAP/USD ⭐ | 0.103744 | 67.91 | +0.07% | 1.93x | STRONG 79/100 | HIGH 60/100 | Watch |
| 7 | PEARL/USD | 1.4265 | 58.20 | -0.93% | 0.40x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | TRX/USD | 0.286634 | 41.58 | +0.04% | 0.88x | WEAK 41/100 | HIGH 62/100 | Watch |
| 9 | PENGU/USD | 0.003186 | 37.70 | +0.85% | 0.27x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 10 | AKT/USD | 0.35 | 30.07 | +0.60% | 0.85x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.03025 | 84.96 | +2.09% | 9.60x | 2630 | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 2 | CAP/USD ⭐ | 0.103744 | 81.96 | +0.07% | 1.93x | 4837 | STRONG 86/100 | HIGH 60/100 | Watch |

**Same-run overlap:** ZAMA/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
