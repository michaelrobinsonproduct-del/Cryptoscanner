# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T10:45:22.679447+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51567531959
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 62c79b23e62e17b48dce6ee492b5001bdde06ede (atomic ledger/results publication)
**Ledger generation:** 5263 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 34.078 | 91.133 | 89.493 | +5.18% | +0.85% | 0.74x | 3.5 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | STRONG 76/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 2 | ZEC/USD | 754.74 | 89.469 | 95.115 | +6.04% | +0.18% | 0.35x | 4.4 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | HYPE/USD | 69.67 | 84.244 | 69.388 | +2.26% | -0.03% | 2.71x | 2.9 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | STRONG 72/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PUMP/USD | 0.003037 | 83.317 | 85.500 | +8.78% | +0.63% | 0.47x | 6.6 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1314 | 81.214 | 70.365 | +4.29% | -0.83% | 3.15x | 15.2 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 66/100 | HIGH 67/100 | Watch | WATCH |
| 6 | XBT/USD | 48282.4 | 77.458 | 74.019 | +2.72% | +0.09% | 1.30x | 0.0 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 7 | XRP/USD | 0.78923 | 72.323 | 68.081 | +1.93% | +0.11% | 1.37x | 0.9 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | STRONG 71/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ETH/USD | 1569.46 | 71.694 | 75.079 | +2.95% | +0.07% | 0.63x | 1.1 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | STRK/USD | 0.0582 | 70.635 | 69.198 | +5.74% | -1.46% | 1.87x | 20.7 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 10 | NIGHT/USD | 0.03723 | 68.544 | 58.770 | +2.17% | -0.72% | 2.34x | 2.7 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 11 | NEAR/USD | 2.2661 | 68.503 | 68.424 | +2.39% | +0.08% | 0.97x | 6.6 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0502625 | 66.779 | 60.949 | +1.05% | -0.29% | 1.73x | 2.9 | 2026-12-24T10:45:17.016250+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 95.115 | 754.74 | +0.18% | 0.35x |
| 2 | VVV/USD | 89.493 | 34.078 | +0.85% | 0.74x |
| 3 | PUMP/USD | 85.500 | 0.003037 | +0.63% | 0.47x |
| 4 | ETH/USD | 75.079 | 1569.46 | +0.07% | 0.63x |
| 5 | XBT/USD | 74.019 | 48282.4 | +0.09% | 1.30x |
| 6 | ENA/USD | 70.365 | 0.1314 | -0.83% | 3.15x |
| 7 | HYPE/USD | 69.388 | 69.67 | -0.03% | 2.71x |
| 8 | STRK/USD | 69.198 | 0.0582 | -1.46% | 1.87x |
| 9 | NEAR/USD | 68.424 | 2.2661 | +0.08% | 0.97x |
| 10 | XRP/USD | 68.081 | 0.78923 | +0.11% | 1.37x |
| 11 | XDG/USD | 60.949 | 0.0502625 | -0.29% | 1.73x |
| 12 | NIGHT/USD | 58.770 | 0.03723 | -0.72% | 2.34x |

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

- Persisted scans: 5263; predictions: 50898; observations: 3178402.
- Matured sampled outcomes across 1/6/24/48h: 150446; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1097 (sampled only; not a success-rate estimate).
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

**Writer:** 51567531959 · **Generation:** 5263 · **Legacy run:** 51567531959
**Main quote time:** 2026-12-24T10:45:22.679447+00:00 · **Legacy report time:** 2026-12-24T10:46:05.332854+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 34.078 | 91.13 | +0.85% | 0.74x | STRONG 76/100 | VERY_HIGH 70/100 | Watch |
| 2 | ZEC/USD | 754.74 | 89.47 | +0.18% | 0.35x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 3 | HYPE/USD | 69.67 | 84.24 | -0.03% | 2.71x | STRONG 72/100 | HIGH 61/100 | Watch |
| 4 | PUMP/USD | 0.003037 | 83.32 | +0.63% | 0.47x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 5 | ENA/USD | 0.1314 | 81.21 | -0.83% | 3.15x | MODERATE 66/100 | HIGH 67/100 | Watch |
| 6 | XBT/USD ⭐ | 48282.4 | 77.46 | +0.09% | 1.30x | STRONG 84/100 | HIGH 55/100 | Watch |
| 7 | XRP/USD ⭐ | 0.78923 | 72.32 | +0.11% | 1.37x | STRONG 81/100 | HIGH 55/100 | Watch |
| 8 | ETH/USD | 1569.46 | 71.69 | +0.07% | 0.63x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 9 | STRK/USD | 0.0582 | 70.64 | -1.46% | 1.87x | MODERATE 45/100 | VERY_HIGH 77/100 | Do nothing |
| 10 | NIGHT/USD | 0.03723 | 68.54 | -0.72% | 2.34x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 11 | NEAR/USD | 2.2661 | 68.50 | +0.08% | 0.97x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | XDG/USD | 0.0502625 | 66.78 | -0.29% | 1.73x | MODERATE 53/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 48278.3 | 85.94 | +0.09% | 1.30x | 139348 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | XRP/USD ⭐ | 0.78909 | 76.52 | +0.11% | 1.37x | 21780 | STRONG 83/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
