# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T16:53:39.088823+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52567819182
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32d657b8130f05fa07e1b2c4150814a780a98bf9 (atomic ledger/results publication)
**Ledger generation:** 5827 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 868.2 | 101.528 | 98.092 | +6.26% | +0.34% | 1.18x | 1.5 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.263 | 83.629 | 70.812 | +2.57% | -0.44% | 6.31x | 4.4 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.00342 | 82.908 | 81.472 | +7.85% | +0.71% | 0.79x | 5.8 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | STRONG 71/100 | HIGH 62/100 | Watch | WATCH |
| 4 | CC/USD | 0.09486 | 80.631 | 88.993 | +7.19% | -2.17% | 1.25x | 3.2 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 5 | GEN/USD | 0.0235 | 72.430 | 32.430 | +0.64% | +6.36% | 3.69x | 8.5 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | STRONG 91/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | LTC/USD | 40.06 | 71.553 | 56.053 | +0.60% | +0.10% | 3.12x | 5.0 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ZEREBRO/USD | 0.02265 | 71.176 | 67.076 | +8.43% | +0.27% | 1.28x | 17.7 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 8 | STRK/USD | 0.05992 | 69.788 | 75.533 | +9.95% | +0.42% | 0.21x | 26.9 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.11032 | 69.100 | 68.273 | +3.48% | +0.13% | 1.02x | 10.0 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | FIL/USD | 0.4367 | 56.644 | 58.014 | +4.27% | +0.16% | 0.78x | 6.9 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286434 | 56.182 | 41.478 | +0.75% | -0.06% | 2.68x | 1.8 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 12 | CAP/USD | 0.104866 | 54.141 | 59.415 | +5.09% | +0.03% | 0.46x | 18.6 | 2026-12-29T16:53:32.455890+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 81/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.092 | 868.2 | +0.34% | 1.18x |
| 2 | CC/USD | 88.993 | 0.09486 | -2.17% | 1.25x |
| 3 | PENGU/USD | 81.472 | 0.00342 | +0.71% | 0.79x |
| 4 | STRK/USD | 75.533 | 0.05992 | +0.42% | 0.21x |
| 5 | NEAR/USD | 70.812 | 2.263 | -0.44% | 6.31x |
| 6 | ALGO/USD | 68.273 | 0.11032 | +0.13% | 1.02x |
| 7 | ZEREBRO/USD | 67.076 | 0.02265 | +0.27% | 1.28x |
| 8 | CAP/USD | 59.415 | 0.104866 | +0.03% | 0.46x |
| 9 | FIL/USD | 58.014 | 0.4367 | +0.16% | 0.78x |
| 10 | LTC/USD | 56.053 | 40.06 | +0.10% | 3.12x |
| 11 | TRX/USD | 41.478 | 0.286434 | -0.06% | 2.68x |
| 12 | GEN/USD | 32.430 | 0.0235 | +6.36% | 3.69x |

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

- Persisted scans: 5827; predictions: 55995; observations: 3518945.
- Matured sampled outcomes across 1/6/24/48h: 170471; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52567819182 · **Generation:** 5827 · **Legacy run:** 52567819182
**Main quote time:** 2026-12-29T16:53:39.088823+00:00 · **Legacy report time:** 2026-12-29T16:54:21.303303+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 868.2 | 101.53 | +0.34% | 1.18x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | NEAR/USD | 2.263 | 83.63 | -0.44% | 6.31x | STRONG 72/100 | HIGH 61/100 | Watch |
| 3 | PENGU/USD | 0.00342 | 82.91 | +0.71% | 0.79x | STRONG 71/100 | HIGH 62/100 | Watch |
| 4 | CC/USD | 0.09486 | 80.63 | -2.17% | 1.25x | MODERATE 50/100 | VERY_HIGH 72/100 | Do nothing |
| 5 | GEN/USD | 0.0235 | 72.43 | +6.36% | 3.69x | STRONG 91/100 | VERY_HIGH 70/100 | Watch |
| 6 | LTC/USD | 40.06 | 71.55 | +0.10% | 3.12x | STRONG 81/100 | HIGH 55/100 | Watch |
| 7 | ZEREBRO/USD ⭐ | 0.02265 | 71.18 | +0.27% | 1.28x | STRONG 76/100 | VERY_HIGH 73/100 | Watch |
| 8 | STRK/USD | 0.05992 | 69.79 | +0.42% | 0.21x | MODERATE 55/100 | VERY_HIGH 82/100 | Watch |
| 9 | ALGO/USD ⭐ | 0.11032 | 69.10 | +0.13% | 1.02x | STRONG 70/100 | HIGH 62/100 | Watch |
| 10 | FIL/USD | 0.4367 | 56.64 | +0.16% | 0.78x | MODERATE 48/100 | VERY_HIGH 74/100 | Watch |
| 11 | TRX/USD | 0.286434 | 56.18 | -0.06% | 2.68x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 12 | CAP/USD | 0.104866 | 54.14 | +0.03% | 0.46x | WEAK 42/100 | VERY_HIGH 81/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 866.72 | 86.71 | +0.34% | 1.18x | 35589 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | ALGO/USD ⭐ | 0.11059 | 78.63 | +0.13% | 1.02x | 8660 | MODERATE 69/100 | HIGH 68/100 | Watch |
| 3 | ZEREBRO/USD ⭐ | 0.02265 | 61.09 | +0.27% | 1.28x | 1275 | MODERATE 66/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ZEC/USD, ZEREBRO/USD, ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
