# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T15:19:17.099221+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48577783630
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b96d43eafd281c6ce7bf58d0427cb255e0d59df7 (atomic ledger/results publication)
**Ledger generation:** 3692 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 585; OHLC screened: 21.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.0916 | 83.165 | 76.352 | +5.41% | -0.97% | 2.16x | 10.9 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CAP/USD | 0.09976 | 80.134 | 84.405 | +7.11% | -0.60% | 0.88x | 13.2 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | VVV/USD | 25.723 | 78.968 | 75.758 | +3.49% | -0.95% | 1.80x | 7.4 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | ANTS/USD | 0.3227 | 63.050 | 67.176 | +5.84% | +0.34% | 0.42x | 9.3 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | AAVE/USD | 93.61 | 59.618 | 51.357 | +1.03% | -0.23% | 1.94x | 6.4 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 6 | WIF/USD | 0.1195 | 52.813 | 45.782 | +3.28% | -0.66% | 2.03x | 16.8 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5403 | 47.299 | 46.465 | +0.33% | +0.02% | 1.07x | 1.9 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 49/100 | HIGH 62/100 | Watch | WATCH |
| 8 | TIA/USD | 0.252 | 42.208 | 38.554 | +1.61% | +0.72% | 1.01x | 8.0 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | ZBCN/USD | 0.001375 | 39.153 | 37.479 | +3.54% | -0.36% | 1.35x | 36.5 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | WEAK 25/100 | EXTREME 85/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.28808 | 26.622 | 30.860 | +0.42% | -0.64% | 0.90x | 7.7 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 11 | PEARL/USD | 1.4461 | 25.059 | 24.392 | +0.52% | -0.27% | 1.20x | 23.5 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | WEAK 13/100 | EXTREME 85/100 | Do nothing | WATCH |
| 12 | ICP/USD | 1.591 | 23.859 | 31.401 | +0.38% | -0.75% | 0.62x | 12.6 | 2026-12-10T15:19:10.020972+00:00 | Not calibrated | WEAK 12/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CAP/USD | 84.405 | 0.09976 | -0.60% | 0.88x |
| 2 | FET/USD | 76.352 | 0.0916 | -0.97% | 2.16x |
| 3 | VVV/USD | 75.758 | 25.723 | -0.95% | 1.80x |
| 4 | ANTS/USD | 67.176 | 0.3227 | +0.34% | 0.42x |
| 5 | AAVE/USD | 51.357 | 93.61 | -0.23% | 1.94x |
| 6 | DOT/USD | 46.465 | 0.5403 | +0.02% | 1.07x |
| 7 | WIF/USD | 45.782 | 0.1195 | -0.66% | 2.03x |
| 8 | TIA/USD | 38.554 | 0.252 | +0.72% | 1.01x |
| 9 | ZBCN/USD | 37.479 | 0.001375 | -0.36% | 1.35x |
| 10 | ICP/USD | 31.401 | 1.591 | -0.75% | 0.62x |
| 11 | MORPHO/USD | 30.860 | 1.28808 | -0.64% | 0.90x |
| 12 | PEARL/USD | 24.392 | 1.4461 | -0.27% | 1.20x |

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

- Persisted scans: 3692; predictions: 34690; observations: 2235990.
- Matured sampled outcomes across 1/6/24/48h: 97817; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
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

**Writer:** 48577783630 · **Generation:** 3692 · **Legacy run:** 48577783630
**Main quote time:** 2026-12-10T15:19:17.099221+00:00 · **Legacy report time:** 2026-12-10T15:19:54.362223+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD | 0.0916 | 83.17 | -0.97% | 2.16x | MODERATE 67/100 | HIGH 67/100 | Watch |
| 2 | CAP/USD | 0.09976 | 80.13 | -0.60% | 0.88x | WEAK 40/100 | VERY_HIGH 74/100 | Watch |
| 3 | VVV/USD | 25.723 | 78.97 | -0.95% | 1.80x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | ANTS/USD | 0.3227 | 63.05 | +0.34% | 0.42x | MODERATE 62/100 | VERY_HIGH 82/100 | Watch |
| 5 | AAVE/USD | 93.61 | 59.62 | -0.23% | 1.94x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 6 | WIF/USD | 0.1195 | 52.81 | -0.66% | 2.03x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 7 | DOT/USD | 0.5403 | 47.30 | +0.02% | 1.07x | MODERATE 49/100 | HIGH 62/100 | Watch |
| 8 | TIA/USD ⭐ | 0.252 | 42.21 | +0.72% | 1.01x | MODERATE 66/100 | VERY_HIGH 74/100 | Watch |
| 9 | ZBCN/USD | 0.001375 | 39.15 | -0.36% | 1.35x | WEAK 25/100 | EXTREME 85/100 | Do nothing |
| 10 | MORPHO/USD | 1.28808 | 26.62 | -0.64% | 0.90x | WEAK 18/100 | VERY_HIGH 73/100 | Do nothing |
| 11 | PEARL/USD | 1.4461 | 25.06 | -0.27% | 1.20x | WEAK 13/100 | EXTREME 85/100 | Do nothing |
| 12 | ICP/USD | 1.591 | 23.86 | -0.75% | 0.62x | WEAK 12/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.05578 | 76.25 | +1.41% | 1.23x | 5716 | MODERATE 58/100 | EXTREME 89/100 | Do nothing |
| 2 | TIA/USD ⭐ | 0.2506 | 33.98 | +0.72% | 1.01x | 2216 | MODERATE 62/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** TIA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
