# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T15:55:25.636034+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51618425834
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4c22d9eeae4481a5dfb13624948c173049d80435 (atomic ledger/results publication)
**Ledger generation:** 5288 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.82067 | 101.168 | 95.609 | +5.99% | +0.91% | 1.10x | 2.7 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 770.62 | 95.880 | 97.403 | +8.27% | +0.84% | 0.43x | 5.2 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 49411.9 | 94.447 | 90.840 | +5.12% | +0.46% | 1.13x | 0.0 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.00305 | 83.828 | 88.777 | +9.24% | +0.43% | 0.29x | 6.6 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | SOL/USD | 61.52 | 83.740 | 82.111 | +3.99% | +0.47% | 0.93x | 1.6 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HBAR/USD | 0.0484 | 79.566 | 76.066 | +6.14% | +0.87% | 0.91x | 6.2 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | STRONG 70/100 | HIGH 67/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1315 | 78.258 | 81.753 | +4.37% | +0.46% | 0.42x | 7.6 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1579.29 | 77.084 | 80.102 | +3.59% | +0.34% | 0.53x | 0.1 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LIGHTER/USD | 2.452 | 75.941 | 75.409 | +6.29% | -0.20% | 1.16x | 8.2 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5917 | 74.876 | 74.707 | +3.25% | +0.82% | 0.61x | 5.1 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | INJ/USD | 5.322 | 72.497 | 77.894 | +6.53% | +0.57% | 0.18x | 5.6 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 12 | GBP/USD | 1.27936 | 71.815 | 57.303 | +0.36% | -0.10% | 4.42x | 0.4 | 2026-12-24T15:55:18.125142+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.403 | 770.62 | +0.84% | 0.43x |
| 2 | XRP/USD | 95.609 | 0.82067 | +0.91% | 1.10x |
| 3 | XBT/USD | 90.840 | 49411.9 | +0.46% | 1.13x |
| 4 | PUMP/USD | 88.777 | 0.00305 | +0.43% | 0.29x |
| 5 | SOL/USD | 82.111 | 61.52 | +0.47% | 0.93x |
| 6 | ENA/USD | 81.753 | 0.1315 | +0.46% | 0.42x |
| 7 | ETH/USD | 80.102 | 1579.29 | +0.34% | 0.53x |
| 8 | INJ/USD | 77.894 | 5.322 | +0.57% | 0.18x |
| 9 | HBAR/USD | 76.066 | 0.0484 | +0.87% | 0.91x |
| 10 | LIGHTER/USD | 75.409 | 2.452 | -0.20% | 1.16x |
| 11 | SUI/USD | 74.707 | 0.5917 | +0.82% | 0.61x |
| 12 | GBP/USD | 57.303 | 1.27936 | -0.10% | 4.42x |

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

- Persisted scans: 5288; predictions: 51198; observations: 3193477.
- Matured sampled outcomes across 1/6/24/48h: 151494; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1117 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51618425834 · **Generation:** 5288 · **Legacy run:** 51618425834
**Main quote time:** 2026-12-24T15:55:25.636034+00:00 · **Legacy report time:** 2026-12-24T15:55:51.563956+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD ⭐ | 0.82067 | 101.17 | +0.91% | 1.10x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 770.62 | 95.88 | +0.84% | 0.43x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD ⭐ | 49411.9 | 94.45 | +0.46% | 1.13x | STRONG 92/100 | HIGH 62/100 | Watch |
| 4 | PUMP/USD | 0.00305 | 83.83 | +0.43% | 0.29x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 5 | SOL/USD | 61.52 | 83.74 | +0.47% | 0.93x | STRONG 72/100 | HIGH 62/100 | Watch |
| 6 | HBAR/USD | 0.0484 | 79.57 | +0.87% | 0.91x | STRONG 70/100 | HIGH 67/100 | Watch |
| 7 | ENA/USD | 0.1315 | 78.26 | +0.46% | 0.42x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1579.29 | 77.08 | +0.34% | 0.53x | MODERATE 69/100 | VERY_HIGH 70/100 | Watch |
| 9 | LIGHTER/USD | 2.452 | 75.94 | -0.20% | 1.16x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 10 | SUI/USD | 0.5917 | 74.88 | +0.82% | 0.61x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 11 | INJ/USD | 5.322 | 72.50 | +0.57% | 0.18x | MODERATE 66/100 | VERY_HIGH 75/100 | Watch |
| 12 | GBP/USD | 1.27936 | 71.81 | -0.10% | 4.42x | MODERATE 66/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49405.2 | 100.00 | +0.46% | 1.13x | 149153 | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | XRP/USD ⭐ | 0.82052 | 100.00 | +0.91% | 1.10x | 41466 | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | AVAX/USD | 6.079 | 89.73 | +0.56% | 1.04x | 4115 | STRONG 80/100 | HIGH 62/100 | Watch |
| 4 | LINK/USD | 8.02826 | 88.49 | +0.82% | 1.19x | 5452 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** XRP/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
