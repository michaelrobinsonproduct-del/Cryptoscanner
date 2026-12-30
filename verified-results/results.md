# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T10:54:22.363097+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52734313527
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b15e8c4a144cb2211bbcbf2e2c4f28336fd9e0ec (atomic ledger/results publication)
**Ledger generation:** 5931 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 947.28 | 103.330 | 97.836 | +9.53% | +0.29% | 1.40x | 4.3 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Watch | WATCH |
| 2 | CC/USD | 0.09863 | 98.995 | 98.447 | +10.10% | +0.88% | 0.62x | 1.0 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04444 | 91.186 | 96.626 | +8.89% | +0.23% | 0.34x | 6.7 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.12183 | 87.351 | 93.435 | +7.21% | +0.27% | 0.26x | 13.1 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.00354 | 86.399 | 92.765 | +8.03% | -0.65% | 0.69x | 8.5 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | DASH/USD | 31.421 | 83.044 | 84.957 | +7.60% | +0.51% | 0.56x | 9.2 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3942 | 82.234 | 87.716 | +5.03% | +0.43% | 0.24x | 5.0 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6408 | 81.398 | 67.808 | +2.83% | +0.09% | 2.31x | 4.7 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1258 | 80.983 | 78.607 | +7.71% | +0.24% | 1.12x | 8.0 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 10 | ETH/USD | 1578.46 | 78.963 | 73.723 | +2.75% | +0.29% | 1.38x | 1.1 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 11 | PEARL/USD | 1.44 | 71.269 | 57.125 | +2.81% | +1.24% | 1.80x | 0.7 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 48753.8 | 67.910 | 65.642 | +1.52% | +0.27% | 1.09x | 0.0 | 2026-12-30T10:54:14.832072+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 98.447 | 0.09863 | +0.88% | 0.62x |
| 2 | ZEC/USD | 97.836 | 947.28 | +0.29% | 1.40x |
| 3 | NIGHT/USD | 96.626 | 0.04444 | +0.23% | 0.34x |
| 4 | ALGO/USD | 93.435 | 0.12183 | +0.27% | 0.26x |
| 5 | PENGU/USD | 92.765 | 0.00354 | -0.65% | 0.69x |
| 6 | NEAR/USD | 87.716 | 2.3942 | +0.43% | 0.24x |
| 7 | DASH/USD | 84.957 | 31.421 | +0.51% | 0.56x |
| 8 | ENA/USD | 78.607 | 0.1258 | +0.24% | 1.12x |
| 9 | ETH/USD | 73.723 | 1578.46 | +0.29% | 1.38x |
| 10 | UNI/USD | 67.808 | 4.6408 | +0.09% | 2.31x |
| 11 | XBT/USD | 65.642 | 48753.8 | +0.27% | 1.09x |
| 12 | PEARL/USD | 57.125 | 1.44 | +1.24% | 1.80x |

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

- Persisted scans: 5931; predictions: 57202; observations: 3581803.
- Matured sampled outcomes across 1/6/24/48h: 174377; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52734313527 · **Generation:** 5931 · **Legacy run:** 52734313527
**Main quote time:** 2026-12-30T10:54:22.363097+00:00 · **Legacy report time:** 2026-12-30T10:55:03.887324+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 947.28 | 103.33 | +0.29% | 1.40x | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | CC/USD | 0.09863 | 98.99 | +0.88% | 0.62x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 3 | NIGHT/USD | 0.04444 | 91.19 | +0.23% | 0.34x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 4 | ALGO/USD | 0.12183 | 87.35 | +0.27% | 0.26x | MODERATE 69/100 | VERY_HIGH 76/100 | Watch |
| 5 | PENGU/USD | 0.00354 | 86.40 | -0.65% | 0.69x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 6 | DASH/USD | 31.421 | 83.04 | +0.51% | 0.56x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.3942 | 82.23 | +0.43% | 0.24x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | UNI/USD | 4.6408 | 81.40 | +0.09% | 2.31x | STRONG 86/100 | HIGH 55/100 | Watch |
| 9 | ENA/USD ⭐ | 0.1258 | 80.98 | +0.24% | 1.12x | STRONG 85/100 | HIGH 62/100 | Watch |
| 10 | ETH/USD ⭐ | 1578.46 | 78.96 | +0.29% | 1.38x | STRONG 94/100 | HIGH 55/100 | Watch |
| 11 | PEARL/USD ⭐ | 1.44 | 71.27 | +1.24% | 1.80x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD | 48753.8 | 67.91 | +0.27% | 1.09x | MODERATE 69/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 946.61 | 94.67 | +0.29% | 1.40x | 59904 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ETH/USD ⭐ | 1578.6 | 87.38 | +0.29% | 1.38x | 38946 | STRONG 99/100 | HIGH 55/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.44 | 84.56 | +0.85% | 3.38x | 14455 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | USELESS/USD | 0.11124 | 79.54 | +1.51% | 1.40x | 3086 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 5 | ENA/USD ⭐ | 0.1255 | 79.49 | +0.56% | 1.82x | 3605 | STRONG 90/100 | HIGH 61/100 | Consider small entry |
| 6 | ZAMA/USD | 0.03505 | 75.17 | +0.75% | 1.25x | 4757 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** ZEC/USD, ENA/USD, ETH/USD, PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
