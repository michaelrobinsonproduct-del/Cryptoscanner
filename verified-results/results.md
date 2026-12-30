# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T10:12:14.712278+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52727088288
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b2180129d45865501f68525bc2bf95b6c88699b8 (atomic ledger/results publication)
**Ledger generation:** 5927 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06412 | 104.275 | 85.839 | +9.27% | +0.69% | 7.26x | 21.8 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | STRONG 95/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 937.87 | 100.593 | 97.813 | +8.44% | +0.78% | 0.89x | 4.4 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |
| 3 | PENGU/USD | 0.003572 | 98.330 | 92.872 | +9.00% | -0.08% | 1.59x | 8.4 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.09758 | 94.651 | 99.156 | +8.93% | -0.14% | 0.62x | 1.0 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.04449 | 88.175 | 98.877 | +9.02% | -1.44% | 0.65x | 2.2 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 6 | VVV/USD | 36.615 | 86.556 | 69.485 | +2.70% | +0.41% | 2.63x | 8.8 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | STRONG 98/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | DASH/USD | 31.892 | 86.347 | 86.349 | +9.21% | -0.21% | 1.10x | 6.6 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 53/100 | HIGH 68/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11975 | 76.798 | 87.622 | +5.38% | -0.85% | 0.34x | 10.0 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.36 | 70.954 | 77.177 | +3.53% | -0.40% | 0.58x | 5.1 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1573.08 | 70.712 | 71.778 | +2.40% | +0.04% | 0.88x | 0.1 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 60.22 | 69.377 | 65.030 | +1.55% | +0.02% | 1.43x | 1.7 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2531 | 67.888 | 68.959 | +5.50% | +0.24% | 0.77x | 11.9 | 2026-12-30T10:12:06.846124+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 99.156 | 0.09758 | -0.14% | 0.62x |
| 2 | NIGHT/USD | 98.877 | 0.04449 | -1.44% | 0.65x |
| 3 | ZEC/USD | 97.813 | 937.87 | +0.78% | 0.89x |
| 4 | PENGU/USD | 92.872 | 0.003572 | -0.08% | 1.59x |
| 5 | ALGO/USD | 87.622 | 0.11975 | -0.85% | 0.34x |
| 6 | DASH/USD | 86.349 | 31.892 | -0.21% | 1.10x |
| 7 | STRK/USD | 85.839 | 0.06412 | +0.69% | 7.26x |
| 8 | NEAR/USD | 77.177 | 2.36 | -0.40% | 0.58x |
| 9 | ETH/USD | 71.778 | 1573.08 | +0.04% | 0.88x |
| 10 | VVV/USD | 69.485 | 36.615 | +0.41% | 2.63x |
| 11 | WLD/USD | 68.959 | 0.2531 | +0.24% | 0.77x |
| 12 | SOL/USD | 65.030 | 60.22 | +0.02% | 1.43x |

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

- Persisted scans: 5927; predictions: 57154; observations: 3579387.
- Matured sampled outcomes across 1/6/24/48h: 174214; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52727088288 · **Generation:** 5927 · **Legacy run:** 52727088288
**Main quote time:** 2026-12-30T10:12:14.712278+00:00 · **Legacy report time:** 2026-12-30T10:13:02.756259+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06412 | 104.28 | +0.69% | 7.26x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | ZEC/USD | 937.87 | 100.59 | +0.78% | 0.89x | STRONG 80/100 | HIGH 62/100 | Watch |
| 3 | PENGU/USD | 0.003572 | 98.33 | -0.08% | 1.59x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.09758 | 94.65 | -0.14% | 0.62x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.04449 | 88.17 | -1.44% | 0.65x | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing |
| 6 | VVV/USD | 36.615 | 86.56 | +0.41% | 2.63x | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | DASH/USD | 31.892 | 86.35 | -0.21% | 1.10x | MODERATE 53/100 | HIGH 68/100 | Watch |
| 8 | ALGO/USD | 0.11975 | 76.80 | -0.85% | 0.34x | WEAK 38/100 | VERY_HIGH 82/100 | Watch |
| 9 | NEAR/USD | 2.36 | 70.95 | -0.40% | 0.58x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1573.08 | 70.71 | +0.04% | 0.88x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 60.22 | 69.38 | +0.02% | 1.43x | STRONG 70/100 | HIGH 55/100 | Watch |
| 12 | WLD/USD | 0.2531 | 67.89 | +0.24% | 0.77x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06415 | 93.13 | +0.69% | 7.26x | 13633 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | ZAMA/USD | 0.03509 | 81.56 | +0.54% | 4.18x | 4752 | STRONG 91/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** STRK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
