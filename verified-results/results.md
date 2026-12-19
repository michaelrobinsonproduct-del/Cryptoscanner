# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T13:46:27.809633+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50494186121
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ca2fe72818eaa01ff8c882400cb1d8c41803c383 (atomic ledger/results publication)
**Ledger generation:** 4686 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03855 | 100.633 | 92.761 | +7.44% | -0.93% | 2.25x | 2.6 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 60.11 | 98.948 | 83.532 | +4.19% | +0.08% | 4.14x | 1.7 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | TAO/USD | 180.4116 | 88.861 | 96.197 | +9.86% | +0.20% | 0.17x | 7.6 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | LTC/USD | 43.19 | 81.342 | 76.307 | +3.37% | +0.02% | 1.49x | 4.6 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PEPE/USD | 4.17e-06 | 78.683 | 89.807 | +5.33% | -0.83% | 0.30x | 2.4 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | XDG/USD | 0.0500434 | 77.108 | 80.139 | +4.50% | -0.24% | 0.82x | 0.0 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ETH/USD | 1559.33 | 77.090 | 75.641 | +2.95% | -0.06% | 1.17x | 0.1 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 8 | INJ/USD | 5.024 | 76.223 | 60.725 | +3.04% | +0.10% | 4.57x | 2.0 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79309 | 75.872 | 75.881 | +2.99% | -0.36% | 1.18x | 0.1 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 10 | WLD/USD | 0.2563 | 73.842 | 79.982 | +9.25% | -0.89% | 0.83x | 11.7 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 11 | XBT/USD | 47214.4 | 71.655 | 78.184 | +3.31% | -0.13% | 0.41x | 0.0 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | LINK/USD | 8.01651 | 69.278 | 70.340 | +2.32% | +0.01% | 0.89x | 1.8 | 2026-12-19T13:46:19.732000+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.197 | 180.4116 | +0.20% | 0.17x |
| 2 | NIGHT/USD | 92.761 | 0.03855 | -0.93% | 2.25x |
| 3 | PEPE/USD | 89.807 | 4.17e-06 | -0.83% | 0.30x |
| 4 | SOL/USD | 83.532 | 60.11 | +0.08% | 4.14x |
| 5 | XDG/USD | 80.139 | 0.0500434 | -0.24% | 0.82x |
| 6 | WLD/USD | 79.982 | 0.2563 | -0.89% | 0.83x |
| 7 | XBT/USD | 78.184 | 47214.4 | -0.13% | 0.41x |
| 8 | LTC/USD | 76.307 | 43.19 | +0.02% | 1.49x |
| 9 | XRP/USD | 75.881 | 0.79309 | -0.36% | 1.18x |
| 10 | ETH/USD | 75.641 | 1559.33 | -0.06% | 1.17x |
| 11 | LINK/USD | 70.340 | 8.01651 | +0.01% | 0.89x |
| 12 | INJ/USD | 60.725 | 5.024 | +0.10% | 4.57x |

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

- Persisted scans: 4686; predictions: 46096; observations: 2831699.
- Matured sampled outcomes across 1/6/24/48h: 136138; gap abstentions: 44299. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50494186121 · **Generation:** 4686 · **Legacy run:** 50494186121
**Main quote time:** 2026-12-19T13:46:27.809633+00:00 · **Legacy report time:** 2026-12-19T13:46:53.578015+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03855 | 100.63 | -0.93% | 2.25x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD ⭐ | 60.11 | 98.95 | +0.08% | 4.14x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | TAO/USD | 180.4116 | 88.86 | +0.20% | 0.17x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 4 | LTC/USD | 43.19 | 81.34 | +0.02% | 1.49x | STRONG 76/100 | HIGH 55/100 | Watch |
| 5 | PEPE/USD | 4.17e-06 | 78.68 | -0.83% | 0.30x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 6 | XDG/USD | 0.0500434 | 77.11 | -0.24% | 0.82x | WEAK 44/100 | HIGH 68/100 | Watch |
| 7 | ETH/USD | 1559.33 | 77.09 | -0.06% | 1.17x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 8 | INJ/USD | 5.024 | 76.22 | +0.10% | 4.57x | STRONG 83/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.79309 | 75.87 | -0.36% | 1.18x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 10 | WLD/USD | 0.2563 | 73.84 | -0.89% | 0.83x | WEAK 37/100 | VERY_HIGH 74/100 | Watch |
| 11 | XBT/USD | 47214.4 | 71.65 | -0.13% | 0.41x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | LINK/USD | 8.01651 | 69.28 | +0.01% | 0.89x | MODERATE 55/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.13 | 100.00 | +0.08% | 4.14x | 41745 | STRONG 100/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
