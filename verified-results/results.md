# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T01:49:02.511290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47014074205
**Source SHA:** 545fd17e306ac36cdc3812454dad6bcad0c38b93
**Previous ledger commit:** fafa7646e3ae420f5ec050843a51c98c75444c44 (atomic ledger/results publication)
**Ledger generation:** 2802 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.93076 | 74.409 | 57.979 | +0.48% | +0.29% | 7.44x | 0.8 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | STRONG 92/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 777.47 | 72.044 | 59.347 | +0.98% | +0.79% | 1.88x | 5.0 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | XLM/USD | 0.121158 | 66.909 | 56.276 | +0.26% | +0.34% | 1.89x | 1.1 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 4 | PEARL/USD | 1.5333 | 62.302 | 62.306 | +4.77% | +0.36% | 0.82x | 9.1 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 61/100 | HIGH 67/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10026 | 62.224 | 56.870 | +3.50% | +1.70% | 0.69x | 11.0 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XBT/USD | 59401.1 | 59.410 | 61.356 | +0.91% | +0.28% | 0.67x | 0.0 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 71.24 | 58.991 | 61.846 | +1.08% | +0.37% | 0.53x | 1.4 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | SUI/USD | 0.6648 | 58.497 | 54.785 | +1.00% | +0.61% | 1.07x | 3.0 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ETH/USD | 1664.1 | 57.825 | 62.938 | +1.14% | +0.36% | 0.31x | 0.1 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | MON/USD | 0.00926 | 57.534 | 52.507 | +2.32% | +1.31% | 0.85x | 21.6 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | NEAR/USD | 3.1535 | 53.010 | 56.087 | +0.38% | +0.44% | 0.47x | 3.2 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | LINK/USD | 8.91049 | 50.818 | 46.615 | +0.75% | +0.24% | 1.30x | 3.5 | 2026-12-03T01:48:54.390396+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 62.938 | 1664.1 | +0.36% | 0.31x |
| 2 | PEARL/USD | 62.306 | 1.5333 | +0.36% | 0.82x |
| 3 | SOL/USD | 61.846 | 71.24 | +0.37% | 0.53x |
| 4 | XBT/USD | 61.356 | 59401.1 | +0.28% | 0.67x |
| 5 | ZEC/USD | 59.347 | 777.47 | +0.79% | 1.88x |
| 6 | XRP/USD | 57.979 | 0.93076 | +0.29% | 7.44x |
| 7 | USELESS/USD | 56.870 | 0.10026 | +1.70% | 0.69x |
| 8 | XLM/USD | 56.276 | 0.121158 | +0.34% | 1.89x |
| 9 | NEAR/USD | 56.087 | 3.1535 | +0.44% | 0.47x |
| 10 | SUI/USD | 54.785 | 0.6648 | +0.61% | 1.07x |
| 11 | MON/USD | 52.507 | 0.00926 | +1.31% | 0.85x |
| 12 | LINK/USD | 46.615 | 8.91049 | +0.24% | 1.30x |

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

- Persisted scans: 2802; predictions: 25665; observations: 1699309.
- Matured sampled outcomes across 1/6/24/48h: 71380; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 361 (sampled only; not a success-rate estimate).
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

**Writer:** 47014074205 · **Generation:** 2802 · **Legacy run:** 47014074205
**Main quote time:** 2026-12-03T01:49:02.511290+00:00 · **Legacy report time:** 2026-12-03T01:49:57.593645+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.93076 | 74.41 | +0.29% | 7.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 777.47 | 72.04 | +0.79% | 1.88x | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 3 | XLM/USD ⭐ | 0.121158 | 66.91 | +0.34% | 1.89x | STRONG 88/100 | HIGH 55/100 | Consider small entry |
| 4 | PEARL/USD | 1.5333 | 62.30 | +0.36% | 0.82x | MODERATE 61/100 | HIGH 67/100 | Watch |
| 5 | USELESS/USD | 0.10026 | 62.22 | +1.70% | 0.69x | MODERATE 56/100 | VERY_HIGH 76/100 | Watch |
| 6 | XBT/USD | 59401.1 | 59.41 | +0.28% | 0.67x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 71.24 | 58.99 | +0.37% | 0.53x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 8 | SUI/USD ⭐ | 0.6648 | 58.50 | +0.61% | 1.07x | STRONG 74/100 | HIGH 62/100 | Watch |
| 9 | ETH/USD | 1664.1 | 57.83 | +0.36% | 0.31x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 10 | MON/USD | 0.00926 | 57.53 | +1.31% | 0.85x | MODERATE 49/100 | VERY_HIGH 74/100 | Watch |
| 11 | NEAR/USD | 3.1535 | 53.01 | +0.44% | 0.47x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 12 | LINK/USD | 8.91049 | 50.82 | +0.24% | 1.30x | STRONG 70/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.93192 | 67.90 | +0.29% | 7.44x | 20557 | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 2 | PONS/USD | 0.1265 | 64.94 | +0.89% | 1.92x | 2598 | STRONG 72/100 | VERY_HIGH 73/100 | Watch |
| 3 | ZEC/USD ⭐ | 779.38 | 64.13 | +0.79% | 1.88x | 20505 | STRONG 87/100 | HIGH 55/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.12122 | 57.18 | +0.34% | 1.89x | 8476 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6648 | 56.68 | +0.61% | 1.07x | 4344 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, ZEC/USD, XLM/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
