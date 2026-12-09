# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T19:59:44.252612+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48391419207
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f0f75f19f5570ae8c01d1860772fa7546f25df9c (atomic ledger/results publication)
**Ledger generation:** 3583 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49900.3 | 91.583 | 93.569 | +5.51% | +0.04% | 0.78x | 0.0 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 2 | HYPE/USD | 62.36 | 82.182 | 89.269 | +5.12% | +0.08% | 0.25x | 3.2 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | ETH/USD | 1492.19 | 81.850 | 85.132 | +4.47% | +0.07% | 0.64x | 2.3 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | SOL/USD | 61.61 | 72.547 | 76.826 | +3.23% | +0.03% | 0.56x | 1.6 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | VVV/USD | 24.005 | 67.334 | 72.259 | +4.38% | +0.32% | 0.35x | 7.9 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | DOT/USD | 0.5315 | 67.188 | 51.526 | +1.28% | +0.13% | 4.23x | 1.9 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 7 | CAP/USD | 0.093155 | 66.611 | 65.957 | +11.72% | -0.16% | 1.14x | 32.5 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.80482 | 61.516 | 68.175 | +2.07% | -0.14% | 0.40x | 2.6 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | AUD/USD | 0.65906 | 61.370 | 52.042 | +0.26% | +0.10% | 1.88x | 1.7 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 10 | PAXG/USD | 3766.13 | 60.904 | 57.222 | +0.99% | +0.14% | 1.30x | 2.2 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | MODERATE 55/100 | HIGH 55/100 | Watch | WATCH |
| 11 | LTC/USD | 35.59 | 59.189 | 64.669 | +1.86% | -0.14% | 0.52x | 5.6 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ADA/USD | 0.129803 | 57.670 | 65.209 | +1.79% | -0.13% | 0.31x | 4.6 | 2026-12-09T19:59:36.505512+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 93.569 | 49900.3 | +0.04% | 0.78x |
| 2 | HYPE/USD | 89.269 | 62.36 | +0.08% | 0.25x |
| 3 | ETH/USD | 85.132 | 1492.19 | +0.07% | 0.64x |
| 4 | SOL/USD | 76.826 | 61.61 | +0.03% | 0.56x |
| 5 | VVV/USD | 72.259 | 24.005 | +0.32% | 0.35x |
| 6 | XRP/USD | 68.175 | 0.80482 | -0.14% | 0.40x |
| 7 | CAP/USD | 65.957 | 0.093155 | -0.16% | 1.14x |
| 8 | ADA/USD | 65.209 | 0.129803 | -0.13% | 0.31x |
| 9 | LTC/USD | 64.669 | 35.59 | -0.14% | 0.52x |
| 10 | PAXG/USD | 57.222 | 3766.13 | +0.14% | 1.30x |
| 11 | AUD/USD | 52.042 | 0.65906 | +0.10% | 1.88x |
| 12 | DOT/USD | 51.526 | 0.5315 | +0.13% | 4.23x |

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

- Persisted scans: 3583; predictions: 33724; observations: 2171200.
- Matured sampled outcomes across 1/6/24/48h: 94639; gap abstentions: 36541. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48391419207 · **Generation:** 3583 · **Legacy run:** 48391419207
**Main quote time:** 2026-12-09T19:59:44.252612+00:00 · **Legacy report time:** 2026-12-09T20:00:21.306676+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49900.3 | 91.58 | +0.04% | 0.78x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 2 | HYPE/USD | 62.36 | 82.18 | +0.08% | 0.25x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 3 | ETH/USD | 1492.19 | 81.85 | +0.07% | 0.64x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 4 | SOL/USD | 61.61 | 72.55 | +0.03% | 0.56x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 5 | VVV/USD | 24.005 | 67.33 | +0.32% | 0.35x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |
| 6 | DOT/USD | 0.5315 | 67.19 | +0.13% | 4.23x | STRONG 79/100 | HIGH 55/100 | Watch |
| 7 | CAP/USD | 0.093155 | 66.61 | -0.16% | 1.14x | WEAK 33/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | XRP/USD | 0.80482 | 61.52 | -0.14% | 0.40x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | AUD/USD | 0.65906 | 61.37 | +0.10% | 1.88x | MODERATE 66/100 | HIGH 55/100 | Watch |
| 10 | PAXG/USD | 3766.13 | 60.90 | +0.14% | 1.30x | MODERATE 55/100 | HIGH 55/100 | Watch |
| 11 | LTC/USD | 35.59 | 59.19 | -0.14% | 0.52x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 12 | ADA/USD | 0.129803 | 57.67 | -0.13% | 0.31x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZRO/USD | 0.663 | 81.41 | +0.76% | 2.05x | 2946 | STRONG 86/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
