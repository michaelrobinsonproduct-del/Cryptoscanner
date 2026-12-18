# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-18T14:44:43.959461+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50316742418
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d14654e0e4a1e74cb5d9bd3478d700cc2254a410 (atomic ledger/results publication)
**Ledger generation:** 4594 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PUMP/USD | 0.002643 | 83.198 | 65.711 | +4.88% | +0.50% | 3.11x | 15.1 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | STRONG 92/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.5681 | 81.991 | 64.150 | +1.81% | +0.68% | 2.45x | 7.0 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | MON/USD | 0.00836 | 79.927 | 73.877 | +4.89% | +1.36% | 0.93x | 24.0 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | VVV/USD | 27.263 | 79.534 | 76.013 | +4.51% | +0.22% | 1.24x | 9.2 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | STRONG 75/100 | HIGH 62/100 | Watch | WATCH |
| 5 | INIT/USD | 0.2616 | 63.724 | 56.908 | +7.70% | +1.39% | 0.98x | 42.3 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 47/100 | EXTREME 89/100 | Do nothing | WATCH |
| 6 | PEPE/USD | 3.78e-06 | 62.502 | 47.101 | +0.80% | +0.08% | 4.43x | 5.3 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1452.54 | 62.432 | 63.241 | +1.19% | +0.42% | 0.71x | 0.2 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | LINK/USD | 7.60815 | 60.688 | 63.413 | +2.13% | +0.57% | 0.44x | 8.8 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.255 | 59.444 | 59.140 | +1.13% | +0.28% | 0.89x | 7.5 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CC/USD | 0.07479 | 58.296 | 52.121 | +2.19% | +0.26% | 1.49x | 5.4 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0460511 | 58.139 | 55.375 | +0.93% | +0.52% | 1.02x | 6.2 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 12 | HYPE/USD | 63.8 | 57.786 | 65.525 | +2.06% | +0.06% | 0.19x | 7.8 | 2026-12-18T14:44:34.609173+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 76.013 | 27.263 | +0.22% | 1.24x |
| 2 | MON/USD | 73.877 | 0.00836 | +1.36% | 0.93x |
| 3 | PUMP/USD | 65.711 | 0.002643 | +0.50% | 3.11x |
| 4 | HYPE/USD | 65.525 | 63.8 | +0.06% | 0.19x |
| 5 | SUI/USD | 64.150 | 0.5681 | +0.68% | 2.45x |
| 6 | LINK/USD | 63.413 | 7.60815 | +0.57% | 0.44x |
| 7 | ETH/USD | 63.241 | 1452.54 | +0.42% | 0.71x |
| 8 | NEAR/USD | 59.140 | 2.255 | +0.28% | 0.89x |
| 9 | INIT/USD | 56.908 | 0.2616 | +1.39% | 0.98x |
| 10 | XDG/USD | 55.375 | 0.0460511 | +0.52% | 1.02x |
| 11 | CC/USD | 52.121 | 0.07479 | +0.26% | 1.49x |
| 12 | PEPE/USD | 47.101 | 3.78e-06 | +0.08% | 4.43x |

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

- Persisted scans: 4594; predictions: 44992; observations: 2776328.
- Matured sampled outcomes across 1/6/24/48h: 134537; gap abstentions: 41447. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50316742418 · **Generation:** 4594 · **Legacy run:** 50316742418
**Main quote time:** 2026-12-18T14:44:43.959461+00:00 · **Legacy report time:** 2026-12-18T14:45:21.659155+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PUMP/USD | 0.002643 | 83.20 | +0.50% | 3.11x | STRONG 92/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.5681 | 81.99 | +0.68% | 2.45x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | MON/USD ⭐ | 0.00836 | 79.93 | +1.36% | 0.93x | STRONG 70/100 | VERY_HIGH 74/100 | Watch |
| 4 | VVV/USD | 27.263 | 79.53 | +0.22% | 1.24x | STRONG 75/100 | HIGH 62/100 | Watch |
| 5 | INIT/USD | 0.2616 | 63.72 | +1.39% | 0.98x | MODERATE 47/100 | EXTREME 89/100 | Do nothing |
| 6 | PEPE/USD | 3.78e-06 | 62.50 | +0.08% | 4.43x | STRONG 76/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD ⭐ | 1452.54 | 62.43 | +0.42% | 0.71x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 8 | LINK/USD | 7.60815 | 60.69 | +0.57% | 0.44x | MODERATE 60/100 | VERY_HIGH 70/100 | Watch |
| 9 | NEAR/USD | 2.255 | 59.44 | +0.28% | 0.89x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 10 | CC/USD ⭐ | 0.07479 | 58.30 | +0.26% | 1.49x | STRONG 84/100 | HIGH 55/100 | Watch |
| 11 | XDG/USD ⭐ | 0.0460511 | 58.14 | +0.52% | 1.02x | STRONG 74/100 | HIGH 62/100 | Watch |
| 12 | HYPE/USD | 63.8 | 57.79 | +0.06% | 0.19x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00837 | 91.05 | +3.20% | 1.01x | 11261 | STRONG 86/100 | VERY_HIGH 78/100 | Watch |
| 2 | SUI/USD ⭐ | 0.5707 | 80.13 | +1.55% | 2.67x | 7798 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PONS/USD | 0.1434 | 76.36 | +3.23% | 1.13x | 3644 | MODERATE 68/100 | EXTREME 90/100 | Do nothing |
| 4 | AAVE/USD | 93.12 | 71.11 | +1.29% | 4.42x | 3422 | STRONG 91/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD ⭐ | 0.0462906 | 68.09 | +1.47% | 1.37x | 8466 | STRONG 89/100 | HIGH 55/100 | Watch |
| 6 | ETH/USD ⭐ | 1461.37 | 66.05 | +1.94% | 1.33x | 56398 | STRONG 88/100 | HIGH 55/100 | Watch |
| 7 | CC/USD ⭐ | 0.07496 | 58.52 | +0.59% | 1.00x | 7543 | MODERATE 69/100 | HIGH 68/100 | Watch |

**Same-run overlap:** SUI/USD, MON/USD, ETH/USD, CC/USD, XDG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
