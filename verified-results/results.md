# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T17:48:11.412001+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50518560957
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0a5a80dfc28e81fa8f0523f09b62d09bd3e2479b (atomic ledger/results publication)
**Ledger generation:** 4703 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 178.032 | 92.948 | 96.232 | +8.41% | -0.12% | 0.73x | 7.5 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | PEPE/USD | 4.099e-06 | 92.628 | 77.261 | +3.54% | +0.07% | 10.78x | 4.9 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 3 | SOL/USD | 59.43 | 91.367 | 75.271 | +3.02% | +0.22% | 3.60x | 1.7 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | WLD/USD | 0.2589 | 89.223 | 82.872 | +10.36% | -0.80% | 2.04x | 7.7 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002871 | 88.372 | 74.603 | +4.67% | +0.07% | 2.34x | 7.0 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XDG/USD | 0.049483 | 86.220 | 71.411 | +3.33% | -0.04% | 7.45x | 0.2 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NIGHT/USD | 0.0384 | 84.084 | 90.200 | +7.02% | -0.29% | 0.53x | 2.6 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XMR/USD | 375.6 | 82.270 | 86.546 | +4.92% | +0.03% | 0.56x | 5.9 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LTC/USD | 42.96 | 81.539 | 72.442 | +2.82% | +0.37% | 1.72x | 4.7 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 86/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | SUI/USD | 0.5948 | 75.316 | 59.138 | +0.71% | +0.24% | 8.62x | 1.7 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 11 | XRP/USD | 0.78694 | 74.710 | 70.290 | +2.19% | +0.22% | 1.33x | 0.1 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | ETH/USD | 1541.89 | 72.812 | 67.580 | +1.80% | +0.44% | 1.30x | 0.1 | 2026-12-19T17:48:02.806298+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.232 | 178.032 | -0.12% | 0.73x |
| 2 | NIGHT/USD | 90.200 | 0.0384 | -0.29% | 0.53x |
| 3 | XMR/USD | 86.546 | 375.6 | +0.03% | 0.56x |
| 4 | WLD/USD | 82.872 | 0.2589 | -0.80% | 2.04x |
| 5 | PEPE/USD | 77.261 | 4.099e-06 | +0.07% | 10.78x |
| 6 | SOL/USD | 75.271 | 59.43 | +0.22% | 3.60x |
| 7 | PUMP/USD | 74.603 | 0.002871 | +0.07% | 2.34x |
| 8 | LTC/USD | 72.442 | 42.96 | +0.37% | 1.72x |
| 9 | XDG/USD | 71.411 | 0.049483 | -0.04% | 7.45x |
| 10 | XRP/USD | 70.290 | 0.78694 | +0.22% | 1.33x |
| 11 | ETH/USD | 67.580 | 1541.89 | +0.44% | 1.30x |
| 12 | SUI/USD | 59.138 | 0.5948 | +0.24% | 8.62x |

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

- Persisted scans: 4703; predictions: 46300; observations: 2841917.
- Matured sampled outcomes across 1/6/24/48h: 136558; gap abstentions: 44666. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50518560957 · **Generation:** 4703 · **Legacy run:** 50518560957
**Main quote time:** 2026-12-19T17:48:11.412001+00:00 · **Legacy report time:** 2026-12-19T17:48:44.782509+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 178.032 | 92.95 | -0.12% | 0.73x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |
| 2 | PEPE/USD ⭐ | 4.099e-06 | 92.63 | +0.07% | 10.78x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | SOL/USD ⭐ | 59.43 | 91.37 | +0.22% | 3.60x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | WLD/USD | 0.2589 | 89.22 | -0.80% | 2.04x | STRONG 75/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002871 | 88.37 | +0.07% | 2.34x | STRONG 99/100 | HIGH 55/100 | Watch |
| 6 | XDG/USD | 0.049483 | 86.22 | -0.04% | 7.45x | STRONG 73/100 | HIGH 61/100 | Watch |
| 7 | NIGHT/USD | 0.0384 | 84.08 | -0.29% | 0.53x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | XMR/USD | 375.6 | 82.27 | +0.03% | 0.56x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 9 | LTC/USD ⭐ | 42.96 | 81.54 | +0.37% | 1.72x | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 10 | SUI/USD | 0.5948 | 75.32 | +0.24% | 8.62x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 11 | XRP/USD ⭐ | 0.78694 | 74.71 | +0.22% | 1.33x | STRONG 92/100 | HIGH 55/100 | Watch |
| 12 | ETH/USD ⭐ | 1541.89 | 72.81 | +0.44% | 1.30x | STRONG 91/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.45 | 93.90 | +0.22% | 3.60x | 37340 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD ⭐ | 4.102e-06 | 93.79 | +0.07% | 10.78x | 11680 | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002872 | 92.86 | +0.07% | 2.34x | 6286 | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | LTC/USD ⭐ | 42.95 | 84.96 | +0.37% | 1.72x | 17175 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 5 | XRP/USD ⭐ | 0.78663 | 77.28 | +0.22% | 1.33x | 33075 | STRONG 94/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1542.01 | 76.12 | +0.44% | 1.30x | 49335 | STRONG 93/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PEPE/USD, SOL/USD, PUMP/USD, LTC/USD, XRP/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
