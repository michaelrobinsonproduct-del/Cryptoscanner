# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-25T11:52:45.621270+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51779235116
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a14cc9034eb4b3acde51b2f6aa5b2cf978994cb7 (atomic ledger/results publication)
**Ledger generation:** 5374 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03879 | 81.540 | 86.794 | +6.83% | +0.10% | 0.42x | 2.6 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 821.49 | 80.126 | 64.589 | +1.65% | +0.11% | 20.99x | 3.9 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.70409 | 74.573 | 69.166 | +6.97% | +0.74% | 1.17x | 38.1 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | ETH/USD | 1606.33 | 69.457 | 75.569 | +2.94% | +0.00% | 0.39x | 0.1 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SUI/USD | 0.5979 | 65.043 | 71.684 | +2.50% | +0.23% | 0.22x | 1.7 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | ADA/USD | 0.132762 | 64.569 | 59.035 | +1.34% | +0.18% | 1.46x | 2.7 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.82644 | 64.300 | 68.275 | +1.97% | -0.02% | 0.61x | 1.1 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | XBT/USD | 50310 | 63.834 | 71.030 | +2.29% | +0.05% | 0.26x | 0.0 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 62.33 | 60.879 | 67.239 | +1.86% | -0.10% | 0.41x | 1.6 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | BNB/USD | 471.2 | 60.046 | 46.442 | +1.68% | +0.02% | 2.35x | 2.5 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 11 | XMR/USD | 390.42 | 58.504 | 64.356 | +1.63% | -0.18% | 0.50x | 4.1 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 4.024e-06 | 53.890 | 62.035 | +2.92% | +0.02% | 0.17x | 2.5 | 2026-12-25T11:52:39.446977+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 86.794 | 0.03879 | +0.10% | 0.42x |
| 2 | ETH/USD | 75.569 | 1606.33 | +0.00% | 0.39x |
| 3 | SUI/USD | 71.684 | 0.5979 | +0.23% | 0.22x |
| 4 | XBT/USD | 71.030 | 50310 | +0.05% | 0.26x |
| 5 | DGAI/USD | 69.166 | 0.70409 | +0.74% | 1.17x |
| 6 | XRP/USD | 68.275 | 0.82644 | -0.02% | 0.61x |
| 7 | SOL/USD | 67.239 | 62.33 | -0.10% | 0.41x |
| 8 | ZEC/USD | 64.589 | 821.49 | +0.11% | 20.99x |
| 9 | XMR/USD | 64.356 | 390.42 | -0.18% | 0.50x |
| 10 | PEPE/USD | 62.035 | 4.024e-06 | +0.02% | 0.17x |
| 11 | ADA/USD | 59.035 | 0.132762 | +0.18% | 1.46x |
| 12 | BNB/USD | 46.442 | 471.2 | +0.02% | 2.35x |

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

- Persisted scans: 5374; predictions: 52186; observations: 3245332.
- Matured sampled outcomes across 1/6/24/48h: 155295; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1132 (sampled only; not a success-rate estimate).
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

**Writer:** 51779235116 · **Generation:** 5374 · **Legacy run:** 51779235116
**Main quote time:** 2026-12-25T11:52:45.621270+00:00 · **Legacy report time:** 2026-12-25T11:53:14.528911+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03879 | 81.54 | +0.10% | 0.42x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD ⭐ | 821.49 | 80.13 | +0.11% | 20.99x | STRONG 95/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD ⭐ | 0.70409 | 74.57 | +0.74% | 1.17x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 4 | ETH/USD | 1606.33 | 69.46 | +0.00% | 0.39x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 5 | SUI/USD | 0.5979 | 65.04 | +0.23% | 0.22x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 6 | ADA/USD | 0.132762 | 64.57 | +0.18% | 1.46x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD | 0.82644 | 64.30 | -0.02% | 0.61x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 8 | XBT/USD | 50310 | 63.83 | +0.05% | 0.26x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 62.33 | 60.88 | -0.10% | 0.41x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 10 | BNB/USD | 471.2 | 60.05 | +0.02% | 2.35x | STRONG 75/100 | HIGH 60/100 | Watch |
| 11 | XMR/USD | 390.42 | 58.50 | -0.18% | 0.50x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 4.024e-06 | 53.89 | +0.02% | 0.17x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD ⭐ | 0.70471 | 80.86 | +0.74% | 1.17x | 43320 | STRONG 70/100 | VERY_HIGH 84/100 | Watch |
| 2 | ZEC/USD ⭐ | 822.92 | 72.50 | +0.11% | 20.99x | 53942 | STRONG 91/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, DGAI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
