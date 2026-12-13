# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T07:06:02.985353+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49079450343
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e7a454bcc15b8d835f2f85b45f7232528f948c55 (atomic ledger/results publication)
**Ledger generation:** 3981 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.3037 | 108.364 | 70.543 | +7.24% | +4.56% | 5.71x | 16.5 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | STRONG 100/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0201 | 97.649 | 82.698 | +6.17% | -0.01% | 5.83x | 6.5 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.5282 | 84.322 | 68.787 | +2.22% | +0.11% | 3.92x | 3.6 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.87 | 78.251 | 83.844 | +4.35% | -0.02% | 0.45x | 3.2 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PEPE/USD | 3.653e-06 | 71.432 | 57.121 | +3.34% | +0.08% | 2.39x | 2.7 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 6 | VVV/USD | 23.543 | 70.747 | 74.637 | +5.73% | -0.21% | 0.72x | 7.2 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | KAS/USD | 0.0238 | 68.561 | 75.897 | +6.82% | -0.08% | 0.31x | 12.6 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 8 | PUMP/USD | 0.002493 | 66.433 | 72.520 | +5.90% | +0.00% | 0.39x | 8.0 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | PIEVERSE/USD | 4.5702 | 65.599 | 70.526 | +7.08% | +0.60% | 0.21x | 17.6 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 10 | XBT/USD | 48372.6 | 64.263 | 66.311 | +1.62% | -0.21% | 0.90x | 0.0 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 58.01 | 62.767 | 65.418 | +1.61% | -0.03% | 0.75x | 1.7 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 12 | ETH/USD | 1487.67 | 62.553 | 69.451 | +2.07% | -0.17% | 0.40x | 0.1 | 2026-12-13T07:05:54.756550+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 83.844 | 61.87 | -0.02% | 0.45x |
| 2 | UNI/USD | 82.698 | 4.0201 | -0.01% | 5.83x |
| 3 | KAS/USD | 75.897 | 0.0238 | -0.08% | 0.31x |
| 4 | VVV/USD | 74.637 | 23.543 | -0.21% | 0.72x |
| 5 | PUMP/USD | 72.520 | 0.002493 | +0.00% | 0.39x |
| 6 | ICNT/USD | 70.543 | 0.3037 | +4.56% | 5.71x |
| 7 | PIEVERSE/USD | 70.526 | 4.5702 | +0.60% | 0.21x |
| 8 | ETH/USD | 69.451 | 1487.67 | -0.17% | 0.40x |
| 9 | NEAR/USD | 68.787 | 2.5282 | +0.11% | 3.92x |
| 10 | XBT/USD | 66.311 | 48372.6 | -0.21% | 0.90x |
| 11 | SOL/USD | 65.418 | 58.01 | -0.03% | 0.75x |
| 12 | PEPE/USD | 57.121 | 3.653e-06 | +0.08% | 2.39x |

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

- Persisted scans: 3981; predictions: 38000; observations: 2408918.
- Matured sampled outcomes across 1/6/24/48h: 111139; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 913 (sampled only; not a success-rate estimate).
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

**Writer:** 49079450343 · **Generation:** 3981 · **Legacy run:** 49079450343
**Main quote time:** 2026-12-13T07:06:02.985353+00:00 · **Legacy report time:** 2026-12-13T07:06:50.766727+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3037 | 108.36 | +4.56% | 5.71x | STRONG 100/100 | VERY_HIGH 76/100 | Watch |
| 2 | UNI/USD | 4.0201 | 97.65 | -0.01% | 5.83x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | NEAR/USD | 2.5282 | 84.32 | +0.11% | 3.92x | STRONG 87/100 | HIGH 55/100 | Watch |
| 4 | HYPE/USD | 61.87 | 78.25 | -0.02% | 0.45x | WEAK 44/100 | VERY_HIGH 76/100 | Watch |
| 5 | PEPE/USD ⭐ | 3.653e-06 | 71.43 | +0.08% | 2.39x | STRONG 91/100 | HIGH 60/100 | Watch |
| 6 | VVV/USD | 23.543 | 70.75 | -0.21% | 0.72x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | KAS/USD | 0.0238 | 68.56 | -0.08% | 0.31x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 8 | PUMP/USD | 0.002493 | 66.43 | +0.00% | 0.39x | MODERATE 53/100 | VERY_HIGH 75/100 | Watch |
| 9 | PIEVERSE/USD | 4.5702 | 65.60 | +0.60% | 0.21x | MODERATE 58/100 | VERY_HIGH 81/100 | Watch |
| 10 | XBT/USD | 48372.6 | 64.26 | -0.21% | 0.90x | WEAK 37/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 58.01 | 62.77 | -0.03% | 0.75x | WEAK 36/100 | HIGH 68/100 | Watch |
| 12 | ETH/USD | 1487.67 | 62.55 | -0.17% | 0.40x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD ⭐ | 0.3031 | 88.27 | +4.56% | 5.71x | 5246 | STRONG 100/100 | VERY_HIGH 70/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.653e-06 | 76.80 | +0.08% | 2.39x | 2201 | STRONG 93/100 | HIGH 60/100 | Watch |
| 3 | DGAI/USD | 0.8525 | 71.50 | +0.17% | 1.05x | 36352 | MODERATE 61/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ICNT/USD, PEPE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
