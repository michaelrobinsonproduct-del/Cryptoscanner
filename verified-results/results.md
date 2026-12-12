# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T23:55:36.902313+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49042262492
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** bfb4e7586211d99cec2e61befb72dfa6e3adea1e (atomic ledger/results publication)
**Ledger generation:** 3949 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | QNT/USD | 123.01 | 81.594 | 87.686 | +8.03% | +0.47% | 0.16x | 7.3 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | LTC/USD | 39.85 | 73.151 | 75.292 | +3.08% | +0.61% | 0.48x | 2.5 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | TRX/USD | 0.272668 | 62.953 | 47.713 | +1.87% | +0.05% | 4.55x | 1.8 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 4 | XBT/USD | 47617.2 | 58.918 | 65.199 | +1.46% | +0.12% | 0.31x | 0.0 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TNSR/USD | 0.01601 | 58.414 | 63.393 | +8.25% | +0.19% | 0.41x | 25.1 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | WEAK 39/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | ETH/USD | 1458.12 | 54.272 | 59.469 | +0.64% | +0.05% | 0.45x | 0.1 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | XPL/USD | 0.02553 | 52.940 | 36.173 | +1.11% | +0.35% | 25.23x | 7.8 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | STRONG 81/100 | HIGH 60/100 | Watch | WATCH |
| 8 | XRP/USD | 0.77719 | 49.870 | 57.675 | +0.40% | +0.07% | 0.19x | 0.3 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SENT/USD | 0.026685 | 47.795 | 52.222 | +3.29% | +0.33% | 0.39x | 3.4 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | TAO/USD | 147.7321 | 43.898 | 48.303 | +0.69% | +0.25% | 0.44x | 3.0 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | AVAX/USD | 5.719 | 34.302 | 43.180 | +0.69% | +0.12% | 0.05x | 3.5 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BNB/USD | 449.14 | 33.606 | 39.606 | +0.81% | -0.01% | 0.40x | 1.6 | 2026-12-12T23:55:27.908710+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | QNT/USD | 87.686 | 123.01 | +0.47% | 0.16x |
| 2 | LTC/USD | 75.292 | 39.85 | +0.61% | 0.48x |
| 3 | XBT/USD | 65.199 | 47617.2 | +0.12% | 0.31x |
| 4 | TNSR/USD | 63.393 | 0.01601 | +0.19% | 0.41x |
| 5 | ETH/USD | 59.469 | 1458.12 | +0.05% | 0.45x |
| 6 | XRP/USD | 57.675 | 0.77719 | +0.07% | 0.19x |
| 7 | SENT/USD | 52.222 | 0.026685 | +0.33% | 0.39x |
| 8 | TAO/USD | 48.303 | 147.7321 | +0.25% | 0.44x |
| 9 | TRX/USD | 47.713 | 0.272668 | +0.05% | 4.55x |
| 10 | AVAX/USD | 43.180 | 5.719 | +0.12% | 0.05x |
| 11 | BNB/USD | 39.606 | 449.14 | -0.01% | 0.40x |
| 12 | XPL/USD | 36.173 | 0.02553 | +0.35% | 25.23x |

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

- Persisted scans: 3949; predictions: 37625; observations: 2389654.
- Matured sampled outcomes across 1/6/24/48h: 109678; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 883 (sampled only; not a success-rate estimate).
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

**Writer:** 49042262492 · **Generation:** 3949 · **Legacy run:** 49042262492
**Main quote time:** 2026-12-12T23:55:36.902313+00:00 · **Legacy report time:** 2026-12-12T23:56:23.546476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | QNT/USD | 123.01 | 81.59 | +0.47% | 0.16x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 2 | LTC/USD | 39.85 | 73.15 | +0.61% | 0.48x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 3 | TRX/USD | 0.272668 | 62.95 | +0.05% | 4.55x | STRONG 76/100 | HIGH 60/100 | Watch |
| 4 | XBT/USD | 47617.2 | 58.92 | +0.12% | 0.31x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 5 | TNSR/USD | 0.01601 | 58.41 | +0.19% | 0.41x | WEAK 39/100 | EXTREME 94/100 | Do nothing |
| 6 | ETH/USD | 1458.12 | 54.27 | +0.05% | 0.45x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | XPL/USD | 0.02553 | 52.94 | +0.35% | 25.23x | STRONG 81/100 | HIGH 60/100 | Watch |
| 8 | XRP/USD | 0.77719 | 49.87 | +0.07% | 0.19x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | SENT/USD | 0.026685 | 47.79 | +0.33% | 0.39x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |
| 10 | TAO/USD | 147.7321 | 43.90 | +0.25% | 0.44x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 11 | AVAX/USD | 5.719 | 34.30 | +0.12% | 0.05x | WEAK 37/100 | VERY_HIGH 70/100 | Watch |
| 12 | BNB/USD | 449.14 | 33.61 | -0.01% | 0.40x | WEAK 22/100 | VERY_HIGH 81/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XMR/USD | 344.65 | 70.12 | +0.63% | 5.18x | 8516 | STRONG 75/100 | VERY_HIGH 77/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
