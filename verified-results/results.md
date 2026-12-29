# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T23:43:18.810894+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52638637179
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** eda81e08dcfbe5c8ba80dc772f032e03a4e70aac (atomic ledger/results publication)
**Ledger generation:** 5867 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11311 | 101.959 | 92.816 | +6.10% | +0.34% | 1.75x | 9.7 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.05861 | 87.544 | 83.130 | +7.54% | +0.82% | 1.03x | 15.4 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 74/100 | HIGH 68/100 | Watch | WATCH |
| 3 | ZEC/USD | 864.11 | 86.638 | 93.599 | +5.76% | +0.21% | 0.20x | 3.5 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2866 | 71.062 | 78.758 | +3.64% | +0.20% | 0.13x | 3.5 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | PEARL/USD | 1.402 | 66.189 | 57.074 | +3.24% | +0.44% | 1.69x | 5.7 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | FUN/USD | 0.0086 | 63.490 | 28.940 | +0.47% | +3.91% | 3.15x | 11.6 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 82/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 7 | CC/USD | 0.0888 | 60.824 | 48.785 | +0.34% | +0.47% | 1.97x | 3.4 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 8 | XMR/USD | 395.61 | 51.786 | 45.089 | +0.61% | +0.16% | 1.59x | 6.6 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 9 | TAO/USD | 177.761 | 50.383 | 54.429 | +0.31% | -0.16% | 0.68x | 5.4 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.285932 | 44.865 | 40.588 | +0.58% | +0.01% | 1.42x | 1.8 | 2026-12-29T23:43:10.968438+00:00 | Not calibrated | MODERATE 57/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.599 | 864.11 | +0.21% | 0.20x |
| 2 | ALGO/USD | 92.816 | 0.11311 | +0.34% | 1.75x |
| 3 | STRK/USD | 83.130 | 0.05861 | +0.82% | 1.03x |
| 4 | NEAR/USD | 78.758 | 2.2866 | +0.20% | 0.13x |
| 5 | PEARL/USD | 57.074 | 1.402 | +0.44% | 1.69x |
| 6 | TAO/USD | 54.429 | 177.761 | -0.16% | 0.68x |
| 7 | CC/USD | 48.785 | 0.0888 | +0.47% | 1.97x |
| 8 | XMR/USD | 45.089 | 395.61 | +0.16% | 1.59x |
| 9 | TRX/USD | 40.588 | 0.285932 | +0.01% | 1.42x |
| 10 | FUN/USD | 28.940 | 0.0086 | +3.91% | 3.15x |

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

- Persisted scans: 5867; predictions: 56444; observations: 3543129.
- Matured sampled outcomes across 1/6/24/48h: 171995; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1154 (sampled only; not a success-rate estimate).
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

**Writer:** 52638637179 · **Generation:** 5867 · **Legacy run:** 52638637179
**Main quote time:** 2026-12-29T23:43:18.810894+00:00 · **Legacy report time:** 2026-12-29T23:43:50.220297+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11311 | 101.96 | +0.34% | 1.75x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05861 | 87.54 | +0.82% | 1.03x | STRONG 84/100 | HIGH 68/100 | Watch |
| 3 | ZEC/USD | 864.11 | 86.64 | +0.21% | 0.20x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 4 | NEAR/USD | 2.2866 | 71.06 | +0.20% | 0.13x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 5 | PEARL/USD ⭐ | 1.402 | 66.19 | +0.44% | 1.69x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 6 | FUN/USD | 0.0086 | 63.49 | +3.91% | 3.15x | STRONG 82/100 | VERY_HIGH 83/100 | Watch |
| 7 | CC/USD | 0.0888 | 60.82 | +0.47% | 1.97x | STRONG 75/100 | HIGH 55/100 | Watch |
| 8 | XMR/USD | 395.61 | 51.79 | +0.16% | 1.59x | MODERATE 61/100 | HIGH 55/100 | Watch |
| 9 | TAO/USD | 177.761 | 50.38 | -0.16% | 0.68x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.285932 | 44.87 | +0.01% | 1.42x | MODERATE 57/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11313 | 89.85 | +0.34% | 1.75x | 12292 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05861 | 82.05 | +0.82% | 1.03x | 10156 | STRONG 81/100 | HIGH 68/100 | Watch |
| 3 | PENGU/USD | 0.003273 | 78.40 | +0.06% | 5.13x | 7807 | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | PEARL/USD ⭐ | 1.4035 | 70.65 | +0.44% | 1.69x | 13207 | STRONG 80/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ALGO/USD, STRK/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
