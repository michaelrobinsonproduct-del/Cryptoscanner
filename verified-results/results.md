# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T15:58:56.236336+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49582114002
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 43b27d85cdcd7760bba596893eadce7045e1f560 (atomic ledger/results publication)
**Ledger generation:** 4264 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09923 | 97.889 | 95.460 | +9.04% | -1.52% | 2.00x | 9.1 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | STRONG 79/100 | HIGH 65/100 | Do nothing | WATCH |
| 2 | PEARL/USD | 1.5595 | 86.627 | 74.022 | +7.23% | -0.48% | 4.57x | 14.8 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | MON/USD | 0.00777 | 85.250 | 72.588 | +6.88% | +1.44% | 1.55x | 25.8 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Consider small entry | WATCH |
| 4 | QNT/USD | 114.77 | 66.826 | 67.101 | +3.22% | +0.31% | 0.82x | 6.1 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | PONS/USD | 0.1426 | 66.079 | 61.487 | +6.34% | +0.77% | 1.07x | 28.1 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | FHE/USD | 0.01974 | 65.303 | 61.102 | +8.64% | +0.36% | 1.24x | 30.5 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 58/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | SAPIEN/USD | 0.04033 | 61.767 | 58.907 | +4.97% | -0.48% | 1.53x | 14.9 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 8 | ADA/USD | 0.120527 | 61.344 | 60.652 | +2.40% | +0.60% | 0.77x | 7.1 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 61/100 | HIGH 62/100 | Watch | WATCH |
| 9 | HYPE/USD | 61.29 | 56.790 | 58.436 | +0.61% | +0.05% | 0.81x | 1.6 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 48/100 | HIGH 62/100 | Watch | WATCH |
| 10 | CC/USD | 0.0724 | 56.498 | 62.013 | +3.50% | +0.17% | 0.37x | 2.8 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | NIGHT/USD | 0.03474 | 52.780 | 55.413 | +0.96% | +0.23% | 0.62x | 2.9 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | TAO/USD | 145.0204 | 49.096 | 54.724 | +0.48% | +0.61% | 0.13x | 7.2 | 2026-12-15T15:58:47.892129+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.460 | 0.09923 | -1.52% | 2.00x |
| 2 | PEARL/USD | 74.022 | 1.5595 | -0.48% | 4.57x |
| 3 | MON/USD | 72.588 | 0.00777 | +1.44% | 1.55x |
| 4 | QNT/USD | 67.101 | 114.77 | +0.31% | 0.82x |
| 5 | CC/USD | 62.013 | 0.0724 | +0.17% | 0.37x |
| 6 | PONS/USD | 61.487 | 0.1426 | +0.77% | 1.07x |
| 7 | FHE/USD | 61.102 | 0.01974 | +0.36% | 1.24x |
| 8 | ADA/USD | 60.652 | 0.120527 | +0.60% | 0.77x |
| 9 | SAPIEN/USD | 58.907 | 0.04033 | -0.48% | 1.53x |
| 10 | HYPE/USD | 58.436 | 61.29 | +0.05% | 0.81x |
| 11 | NIGHT/USD | 55.413 | 0.03474 | +0.23% | 0.62x |
| 12 | TAO/USD | 54.724 | 145.0204 | +0.61% | 0.13x |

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

- Persisted scans: 4264; predictions: 41080; observations: 2578837.
- Matured sampled outcomes across 1/6/24/48h: 121853; gap abstentions: 37799. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49582114002 · **Generation:** 4264 · **Legacy run:** 49582114002
**Main quote time:** 2026-12-15T15:58:56.236336+00:00 · **Legacy report time:** 2026-12-15T15:59:22.669715+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.09923 | 97.89 | -1.52% | 2.00x | STRONG 79/100 | HIGH 65/100 | Do nothing |
| 2 | PEARL/USD | 1.5595 | 86.63 | -0.48% | 4.57x | MODERATE 68/100 | VERY_HIGH 72/100 | Watch |
| 3 | MON/USD ⭐ | 0.00777 | 85.25 | +1.44% | 1.55x | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 4 | QNT/USD | 114.77 | 66.83 | +0.31% | 0.82x | MODERATE 63/100 | HIGH 62/100 | Watch |
| 5 | PONS/USD ⭐ | 0.1426 | 66.08 | +0.77% | 1.07x | MODERATE 68/100 | EXTREME 86/100 | Do nothing |
| 6 | FHE/USD ⭐ | 0.01974 | 65.30 | +0.36% | 1.24x | MODERATE 68/100 | EXTREME 86/100 | Do nothing |
| 7 | SAPIEN/USD | 0.04033 | 61.77 | -0.48% | 1.53x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 8 | ADA/USD | 0.120527 | 61.34 | +0.60% | 0.77x | MODERATE 61/100 | HIGH 62/100 | Watch |
| 9 | HYPE/USD | 61.29 | 56.79 | +0.05% | 0.81x | MODERATE 48/100 | HIGH 62/100 | Watch |
| 10 | CC/USD | 0.0724 | 56.50 | +0.17% | 0.37x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 11 | NIGHT/USD | 0.03474 | 52.78 | +0.23% | 0.62x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 12 | TAO/USD | 145.0204 | 49.10 | +0.61% | 0.13x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD ⭐ | 0.00776 | 82.78 | +1.44% | 1.55x | 7140 | STRONG 86/100 | HIGH 67/100 | Consider small entry |
| 2 | USELESS/USD | 0.0856 | 82.42 | +0.44% | 4.10x | 3287 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 3 | PONS/USD ⭐ | 0.1424 | 73.31 | +0.77% | 1.07x | 3738 | STRONG 72/100 | EXTREME 86/100 | Do nothing |
| 4 | FHE/USD ⭐ | 0.0197 | 60.88 | +0.36% | 1.24x | 1202 | MODERATE 60/100 | EXTREME 96/100 | Do nothing |

**Same-run overlap:** MON/USD, PONS/USD, FHE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
