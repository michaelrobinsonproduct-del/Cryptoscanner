# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T14:36:41.560152+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49121725593
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f69ea87dfc3ab8b11daa8b2b2881bb464b1c84da (atomic ledger/results publication)
**Ledger generation:** 4013 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LIGHTER/USD | 2.138 | 87.290 | 68.759 | +7.38% | +0.71% | 4.00x | 18.7 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | STRONG 94/100 | HIGH 66/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 729.56 | 84.155 | 69.100 | +2.18% | +0.01% | 3.44x | 2.3 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 3 | DGAI/USD | 0.86895 | 78.361 | 79.017 | +5.20% | -0.44% | 1.16x | 4.6 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PIEVERSE/USD | 4.7381 | 77.331 | 71.725 | +11.01% | +0.91% | 1.11x | 12.7 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.6 | 76.331 | 81.461 | +3.90% | +0.36% | 0.31x | 1.6 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | KAS/USD | 0.02479 | 73.788 | 72.840 | +11.27% | -0.28% | 1.24x | 20.2 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78407 | 67.485 | 59.547 | +0.89% | +0.08% | 1.75x | 3.3 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 69/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1481.58 | 67.451 | 66.526 | +1.65% | +0.03% | 1.08x | 0.1 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 9 | UNI/USD | 3.9325 | 66.249 | 63.545 | +3.86% | -0.23% | 1.39x | 6.9 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5147 | 62.093 | 64.956 | +1.68% | -0.15% | 0.79x | 3.6 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 11 | XDG/USD | 0.0478995 | 53.618 | 44.436 | +0.72% | +0.11% | 1.86x | 2.5 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 62/100 | HIGH 55/100 | Watch | WATCH |
| 12 | XBT/USD | 47889.9 | 53.333 | 59.213 | +0.60% | +0.07% | 0.38x | 0.0 | 2026-12-13T14:36:32.629189+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 81.461 | 61.6 | +0.36% | 0.31x |
| 2 | DGAI/USD | 79.017 | 0.86895 | -0.44% | 1.16x |
| 3 | KAS/USD | 72.840 | 0.02479 | -0.28% | 1.24x |
| 4 | PIEVERSE/USD | 71.725 | 4.7381 | +0.91% | 1.11x |
| 5 | ZEC/USD | 69.100 | 729.56 | +0.01% | 3.44x |
| 6 | LIGHTER/USD | 68.759 | 2.138 | +0.71% | 4.00x |
| 7 | ETH/USD | 66.526 | 1481.58 | +0.03% | 1.08x |
| 8 | NEAR/USD | 64.956 | 2.5147 | -0.15% | 0.79x |
| 9 | UNI/USD | 63.545 | 3.9325 | -0.23% | 1.39x |
| 10 | XRP/USD | 59.547 | 0.78407 | +0.08% | 1.75x |
| 11 | XBT/USD | 59.213 | 47889.9 | +0.07% | 0.38x |
| 12 | XDG/USD | 44.436 | 0.0478995 | +0.11% | 1.86x |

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

- Persisted scans: 4013; predictions: 38384; observations: 2428182.
- Matured sampled outcomes across 1/6/24/48h: 112687; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 955 (sampled only; not a success-rate estimate).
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

**Writer:** 49121725593 · **Generation:** 4013 · **Legacy run:** 49121725593
**Main quote time:** 2026-12-13T14:36:41.560152+00:00 · **Legacy report time:** 2026-12-13T14:37:40.005096+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.138 | 87.29 | +0.71% | 4.00x | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | ZEC/USD | 729.56 | 84.16 | +0.01% | 3.44x | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | DGAI/USD | 0.86895 | 78.36 | -0.44% | 1.16x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 4 | PIEVERSE/USD ⭐ | 4.7381 | 77.33 | +0.91% | 1.11x | STRONG 79/100 | VERY_HIGH 73/100 | Watch |
| 5 | HYPE/USD | 61.6 | 76.33 | +0.36% | 0.31x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 6 | KAS/USD | 0.02479 | 73.79 | -0.28% | 1.24x | WEAK 37/100 | VERY_HIGH 80/100 | Watch |
| 7 | XRP/USD | 0.78407 | 67.48 | +0.08% | 1.75x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1481.58 | 67.45 | +0.03% | 1.08x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 9 | UNI/USD | 3.9325 | 66.25 | -0.23% | 1.39x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | NEAR/USD | 2.5147 | 62.09 | -0.15% | 0.79x | WEAK 36/100 | HIGH 68/100 | Watch |
| 11 | XDG/USD | 0.0478995 | 53.62 | +0.11% | 1.86x | MODERATE 62/100 | HIGH 55/100 | Watch |
| 12 | XBT/USD | 47889.9 | 53.33 | +0.07% | 0.38x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LIGHTER/USD ⭐ | 2.138 | 81.99 | +0.71% | 4.00x | 2676 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 2 | PIEVERSE/USD ⭐ | 4.7516 | 71.44 | +0.91% | 1.11x | 2215 | STRONG 76/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** LIGHTER/USD, PIEVERSE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
