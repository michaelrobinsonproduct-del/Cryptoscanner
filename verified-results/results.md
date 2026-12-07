# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-07T15:43:46.562721+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47856763952
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** f8b4cbba1fdc256ac67af821139e236b5457a4fb (atomic ledger/results publication)
**Ledger generation:** 3407 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 618; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 600; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.758e-06 | 120.292 | 94.674 | +7.10% | +2.12% | 6.35x | 10.7 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | XMR/USD | 320.33 | 110.299 | 91.702 | +7.41% | +2.41% | 1.65x | 16.6 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1473.72 | 99.667 | 76.014 | +3.01% | +1.75% | 2.49x | 0.1 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XLM/USD | 0.125483 | 98.703 | 80.370 | +4.87% | +2.96% | 1.36x | 7.5 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STX/USD | 0.2183 | 94.684 | 72.511 | +6.33% | +1.43% | 3.64x | 9.2 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 6 | XRP/USD | 0.80073 | 94.139 | 83.631 | +4.10% | +1.84% | 1.13x | 0.1 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 7 | KAS/USD | 0.02793 | 88.918 | 78.326 | +7.05% | +3.24% | 0.44x | 14.3 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | MODERATE 69/100 | EXTREME 86/100 | Do nothing | WATCH |
| 8 | BCH/USD | 189.16 | 82.545 | 70.650 | +4.86% | +1.91% | 1.23x | 10.6 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 71/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XPL/USD | 0.02515 | 77.720 | 78.093 | +7.39% | -0.98% | 1.45x | 4.0 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 10 | XBT/USD | 47655.2 | 77.546 | 74.146 | +2.74% | +1.66% | 0.51x | 0.0 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SOL/USD | 61.8 | 74.639 | 61.632 | +1.06% | +1.64% | 1.48x | 1.6 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 12 | LTC/USD | 35.37 | 68.156 | 66.096 | +1.99% | +1.20% | 0.60x | 5.7 | 2026-12-07T15:43:40.277832+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 94.674 | 3.758e-06 | +2.12% | 6.35x |
| 2 | XMR/USD | 91.702 | 320.33 | +2.41% | 1.65x |
| 3 | XRP/USD | 83.631 | 0.80073 | +1.84% | 1.13x |
| 4 | XLM/USD | 80.370 | 0.125483 | +2.96% | 1.36x |
| 5 | KAS/USD | 78.326 | 0.02793 | +3.24% | 0.44x |
| 6 | XPL/USD | 78.093 | 0.02515 | -0.98% | 1.45x |
| 7 | ETH/USD | 76.014 | 1473.72 | +1.75% | 2.49x |
| 8 | XBT/USD | 74.146 | 47655.2 | +1.66% | 0.51x |
| 9 | STX/USD | 72.511 | 0.2183 | +1.43% | 3.64x |
| 10 | BCH/USD | 70.650 | 189.16 | +1.91% | 1.23x |
| 11 | LTC/USD | 66.096 | 35.37 | +1.20% | 0.60x |
| 12 | SOL/USD | 61.632 | 61.8 | +1.64% | 1.48x |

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

- Persisted scans: 3407; predictions: 31808; observations: 2066470.
- Matured sampled outcomes across 1/6/24/48h: 90613; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 621 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 0; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47856763952 · **Generation:** 3407 · **Legacy run:** 47856763952
**Main quote time:** 2026-12-07T15:43:46.562721+00:00 · **Legacy report time:** 2026-12-07T15:44:18.188687+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD ⭐ | 3.758e-06 | 120.29 | +2.12% | 6.35x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | XMR/USD ⭐ | 320.33 | 110.30 | +2.41% | 1.65x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1473.72 | 99.67 | +1.75% | 2.49x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XLM/USD ⭐ | 0.125483 | 98.70 | +2.96% | 1.36x | STRONG 100/100 | HIGH 55/100 | Watch |
| 5 | STX/USD ⭐ | 0.2183 | 94.68 | +1.43% | 3.64x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 6 | XRP/USD ⭐ | 0.80073 | 94.14 | +1.84% | 1.13x | STRONG 92/100 | HIGH 62/100 | Watch |
| 7 | KAS/USD | 0.02793 | 88.92 | +3.24% | 0.44x | MODERATE 69/100 | EXTREME 86/100 | Do nothing |
| 8 | BCH/USD ⭐ | 189.16 | 82.55 | +1.91% | 1.23x | STRONG 81/100 | HIGH 68/100 | Watch |
| 9 | XPL/USD | 0.02515 | 77.72 | -0.98% | 1.45x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 10 | XBT/USD | 47655.2 | 77.55 | +1.66% | 0.51x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 11 | SOL/USD | 61.8 | 74.64 | +1.64% | 1.48x | STRONG 82/100 | HIGH 55/100 | Watch |
| 12 | LTC/USD | 35.37 | 68.16 | +1.20% | 0.60x | MODERATE 64/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.7988 | 100.00 | +1.84% | 1.13x | 45100 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | PEPE/USD ⭐ | 3.759e-06 | 99.37 | +2.12% | 6.35x | 9547 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XMR/USD ⭐ | 319.49 | 94.85 | +2.41% | 1.65x | 13354 | STRONG 92/100 | HIGH 67/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1472.41 | 91.68 | +1.75% | 2.49x | 54121 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XLM/USD ⭐ | 0.125483 | 91.45 | +2.96% | 1.36x | 9250 | STRONG 100/100 | HIGH 55/100 | Watch |
| 6 | BCH/USD ⭐ | 188.71 | 83.80 | +1.91% | 1.23x | 4003 | STRONG 87/100 | HIGH 62/100 | Watch |
| 7 | STX/USD ⭐ | 0.2176 | 78.13 | +1.43% | 3.64x | 1939 | STRONG 99/100 | HIGH 66/100 | Consider small entry |
| 8 | CRO/USD | 0.03547 | 77.03 | +1.25% | 4.18x | 1570 | STRONG 94/100 | HIGH 67/100 | Consider small entry |
| 9 | BILL/USD | 0.003738 | 72.34 | +1.46% | 1.13x | 2239 | MODERATE 66/100 | VERY_HIGH 80/100 | Watch |

**Same-run overlap:** PEPE/USD, XMR/USD, ETH/USD, XLM/USD, STX/USD, XRP/USD, BCH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
