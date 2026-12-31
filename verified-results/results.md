# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T14:26:41.394821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52980515466
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 46853f0c8caa4e1e8caeb97394d9ec24cafe2601 (atomic ledger/results publication)
**Ledger generation:** 6058 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.84 | 93.649 | 99.295 | +7.06% | -0.55% | 0.71x | 1.4 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | ACU/USD | 0.1136 | 93.188 | 76.067 | +8.09% | +0.44% | 2.49x | 8.8 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | NEAR/USD | 2.6416 | 92.808 | 79.266 | +3.63% | +0.08% | 2.31x | 2.3 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 1055.84 | 85.766 | 97.443 | +8.47% | -1.23% | 0.45x | 5.1 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | LTC/USD | 41.39 | 83.376 | 74.023 | +3.06% | -0.43% | 2.15x | 4.8 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PUMP/USD | 0.003691 | 80.923 | 87.162 | +6.00% | -0.46% | 0.60x | 8.1 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | STRK/USD | 0.0816 | 80.761 | 94.477 | +10.88% | -2.01% | 0.63x | 11.0 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | SOL/USD | 62.51 | 75.971 | 78.454 | +3.58% | -0.61% | 1.05x | 3.2 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1641.23 | 72.874 | 75.457 | +2.93% | -0.36% | 0.92x | 0.1 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XBT/USD | 50743.1 | 71.065 | 66.140 | +1.59% | -0.45% | 1.72x | 0.0 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 11 | CC/USD | 0.1009 | 69.521 | 77.206 | +3.67% | -2.49% | 1.48x | 6.9 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | MODERATE 55/100 | HIGH 65/100 | Do nothing | WATCH |
| 12 | AERO/USD | 0.4364 | 69.118 | 72.755 | +7.78% | -1.02% | 1.15x | 13.7 | 2026-12-31T14:26:35.240241+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 83/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.295 | 70.84 | -0.55% | 0.71x |
| 2 | ZEC/USD | 97.443 | 1055.84 | -1.23% | 0.45x |
| 3 | STRK/USD | 94.477 | 0.0816 | -2.01% | 0.63x |
| 4 | PUMP/USD | 87.162 | 0.003691 | -0.46% | 0.60x |
| 5 | NEAR/USD | 79.266 | 2.6416 | +0.08% | 2.31x |
| 6 | SOL/USD | 78.454 | 62.51 | -0.61% | 1.05x |
| 7 | CC/USD | 77.206 | 0.1009 | -2.49% | 1.48x |
| 8 | ACU/USD | 76.067 | 0.1136 | +0.44% | 2.49x |
| 9 | ETH/USD | 75.457 | 1641.23 | -0.36% | 0.92x |
| 10 | LTC/USD | 74.023 | 41.39 | -0.43% | 2.15x |
| 11 | AERO/USD | 72.755 | 0.4364 | -1.02% | 1.15x |
| 12 | XBT/USD | 66.140 | 50743.1 | -0.45% | 1.72x |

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

- Persisted scans: 6058; predictions: 58716; observations: 3658632.
- Matured sampled outcomes across 1/6/24/48h: 180749; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1264 (sampled only; not a success-rate estimate).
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

**Writer:** 52980515466 · **Generation:** 6058 · **Legacy run:** 52980515466
**Main quote time:** 2026-12-31T14:26:41.394821+00:00 · **Legacy report time:** 2026-12-31T14:27:28.944597+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.84 | 93.65 | -0.55% | 0.71x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 2 | ACU/USD ⭐ | 0.1136 | 93.19 | +0.44% | 2.49x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | NEAR/USD ⭐ | 2.6416 | 92.81 | +0.08% | 2.31x | STRONG 100/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 1055.84 | 85.77 | -1.23% | 0.45x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | LTC/USD | 41.39 | 83.38 | -0.43% | 2.15x | STRONG 72/100 | HIGH 61/100 | Watch |
| 6 | PUMP/USD | 0.003691 | 80.92 | -0.46% | 0.60x | MODERATE 45/100 | VERY_HIGH 76/100 | Watch |
| 7 | STRK/USD | 0.0816 | 80.76 | -2.01% | 0.63x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 8 | SOL/USD | 62.51 | 75.97 | -0.61% | 1.05x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1641.23 | 72.87 | -0.36% | 0.92x | WEAK 41/100 | HIGH 68/100 | Watch |
| 10 | XBT/USD | 50743.1 | 71.07 | -0.45% | 1.72x | MODERATE 56/100 | HIGH 61/100 | Watch |
| 11 | CC/USD | 0.1009 | 69.52 | -2.49% | 1.48x | MODERATE 55/100 | HIGH 65/100 | Do nothing |
| 12 | AERO/USD | 0.4364 | 69.12 | -1.02% | 1.15x | WEAK 40/100 | VERY_HIGH 83/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD ⭐ | 2.6443 | 90.96 | +0.08% | 2.31x | 27416 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | ACU/USD ⭐ | 0.1142 | 80.59 | +0.44% | 2.49x | 15116 | STRONG 100/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** ACU/USD, NEAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
