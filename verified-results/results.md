# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T12:16:26.913234+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48972487119
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 04625e41a1dea76e8075fd94af66989828709116 (atomic ledger/results publication)
**Ledger generation:** 3898 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 47650 | 81.048 | 65.688 | +1.53% | +0.07% | 4.21x | 0.0 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 745.7 | 78.379 | 81.269 | +4.01% | -0.29% | 0.86x | 3.6 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TRX/USD | 0.271405 | 63.917 | 49.285 | +1.40% | -0.07% | 3.06x | 2.5 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78236 | 61.779 | 62.415 | +1.07% | +0.20% | 0.84x | 0.1 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | MODERATE 51/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XLM/USD | 0.124285 | 59.160 | 48.638 | +0.74% | +0.58% | 1.76x | 5.7 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 6 | ETH/USD | 1463.83 | 58.117 | 62.228 | +1.04% | +0.10% | 0.54x | 0.1 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 58 | 57.774 | 61.951 | +1.24% | +0.02% | 0.57x | 3.4 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04711 | 56.971 | 41.227 | +1.03% | +0.15% | 3.85x | 4.2 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | STRONG 73/100 | HIGH 60/100 | Watch | WATCH |
| 9 | PEPE/USD | 3.62e-06 | 48.718 | 38.552 | +0.58% | -0.08% | 2.06x | 5.5 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 60.07 | 48.130 | 57.211 | +0.43% | -0.13% | 0.16x | 1.7 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | LTC/USD | 38.81 | 48.082 | 55.138 | +0.39% | +0.08% | 0.26x | 5.2 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | AVAX/USD | 5.797 | 47.566 | 54.126 | +2.06% | +0.03% | 0.33x | 1.7 | 2026-12-12T12:16:18.883221+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 81.269 | 745.7 | -0.29% | 0.86x |
| 2 | XBT/USD | 65.688 | 47650 | +0.07% | 4.21x |
| 3 | XRP/USD | 62.415 | 0.78236 | +0.20% | 0.84x |
| 4 | ETH/USD | 62.228 | 1463.83 | +0.10% | 0.54x |
| 5 | SOL/USD | 61.951 | 58 | +0.02% | 0.57x |
| 6 | HYPE/USD | 57.211 | 60.07 | -0.13% | 0.16x |
| 7 | LTC/USD | 55.138 | 38.81 | +0.08% | 0.26x |
| 8 | AVAX/USD | 54.126 | 5.797 | +0.03% | 0.33x |
| 9 | TRX/USD | 49.285 | 0.271405 | -0.07% | 3.06x |
| 10 | XLM/USD | 48.638 | 0.124285 | +0.58% | 1.76x |
| 11 | HBAR/USD | 41.227 | 0.04711 | +0.15% | 3.85x |
| 12 | PEPE/USD | 38.552 | 3.62e-06 | -0.08% | 2.06x |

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

- Persisted scans: 3898; predictions: 37013; observations: 2358983.
- Matured sampled outcomes across 1/6/24/48h: 107173; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 811 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48972487119 · **Generation:** 3898 · **Legacy run:** 48972487119
**Main quote time:** 2026-12-12T12:16:26.913234+00:00 · **Legacy report time:** 2026-12-12T12:17:05.674786+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47650 | 81.05 | +0.07% | 4.21x | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 745.7 | 78.38 | -0.29% | 0.86x | WEAK 44/100 | HIGH 68/100 | Watch |
| 3 | TRX/USD | 0.271405 | 63.92 | -0.07% | 3.06x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | XRP/USD | 0.78236 | 61.78 | +0.20% | 0.84x | MODERATE 51/100 | HIGH 62/100 | Watch |
| 5 | XLM/USD | 0.124285 | 59.16 | +0.58% | 1.76x | STRONG 75/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD | 1463.83 | 58.12 | +0.10% | 0.54x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 58 | 57.77 | +0.02% | 0.57x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 8 | HBAR/USD | 0.04711 | 56.97 | +0.15% | 3.85x | STRONG 73/100 | HIGH 60/100 | Watch |
| 9 | PEPE/USD | 3.62e-06 | 48.72 | -0.08% | 2.06x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 60.07 | 48.13 | -0.13% | 0.16x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | LTC/USD | 38.81 | 48.08 | +0.08% | 0.26x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |
| 12 | AVAX/USD | 5.797 | 47.57 | +0.03% | 0.33x | WEAK 44/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47650 | 78.51 | +0.07% | 4.21x | 146653 | STRONG 94/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
