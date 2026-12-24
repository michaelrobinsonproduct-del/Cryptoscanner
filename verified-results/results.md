# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T12:06:14.681124+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51580368097
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b26835e1df250841d0f908a9dd2d1ce12a02a7ff (atomic ledger/results publication)
**Ledger generation:** 5270 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ENA/USD | 0.1337 | 107.045 | 89.035 | +6.11% | +0.60% | 4.26x | 7.5 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ZEC/USD | 753.44 | 97.105 | 93.433 | +5.86% | +0.42% | 1.16x | 5.2 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 3 | INJ/USD | 5.346 | 94.914 | 75.486 | +7.01% | +0.89% | 2.93x | 7.5 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 100/100 | HIGH 60/100 | Consider small entry | WATCH |
| 4 | PUMP/USD | 0.002996 | 87.045 | 85.603 | +7.31% | +0.33% | 0.98x | 6.7 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 74/100 | HIGH 62/100 | Watch | WATCH |
| 5 | STRK/USD | 0.06009 | 85.909 | 75.500 | +9.18% | +1.69% | 1.19x | 18.4 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 73/100 | HIGH 68/100 | Watch | WATCH |
| 6 | VVV/USD | 34.207 | 84.340 | 90.970 | +5.58% | +0.43% | 0.12x | 6.1 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | HYPE/USD | 69 | 78.794 | 63.214 | +1.28% | +0.12% | 5.67x | 1.4 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 8 | LIGHTER/USD | 2.488 | 74.498 | 75.944 | +7.85% | +0.24% | 0.73x | 8.1 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | XBT/USD | 48260.9 | 74.188 | 73.699 | +2.67% | +0.12% | 0.99x | 0.0 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | TAO/USD | 169.723 | 73.367 | 58.895 | +0.57% | -0.11% | 3.70x | 0.1 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ETH/USD | 1561.9 | 73.150 | 71.669 | +2.45% | +0.23% | 1.03x | 1.0 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5794 | 71.748 | 56.661 | +1.10% | +0.02% | 3.66x | 1.7 | 2026-12-24T12:06:07.913165+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 93.433 | 753.44 | +0.42% | 1.16x |
| 2 | VVV/USD | 90.970 | 34.207 | +0.43% | 0.12x |
| 3 | ENA/USD | 89.035 | 0.1337 | +0.60% | 4.26x |
| 4 | PUMP/USD | 85.603 | 0.002996 | +0.33% | 0.98x |
| 5 | LIGHTER/USD | 75.944 | 2.488 | +0.24% | 0.73x |
| 6 | STRK/USD | 75.500 | 0.06009 | +1.69% | 1.19x |
| 7 | INJ/USD | 75.486 | 5.346 | +0.89% | 2.93x |
| 8 | XBT/USD | 73.699 | 48260.9 | +0.12% | 0.99x |
| 9 | ETH/USD | 71.669 | 1561.9 | +0.23% | 1.03x |
| 10 | HYPE/USD | 63.214 | 69 | +0.12% | 5.67x |
| 11 | TAO/USD | 58.895 | 169.723 | -0.11% | 3.70x |
| 12 | SUI/USD | 56.661 | 0.5794 | +0.02% | 3.66x |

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

- Persisted scans: 5270; predictions: 50982; observations: 3182623.
- Matured sampled outcomes across 1/6/24/48h: 150689; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1104 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51580368097 · **Generation:** 5270 · **Legacy run:** 51580368097
**Main quote time:** 2026-12-24T12:06:14.681124+00:00 · **Legacy report time:** 2026-12-24T12:07:10.198304+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD ⭐ | 0.1337 | 107.04 | +0.60% | 4.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ZEC/USD ⭐ | 753.44 | 97.10 | +0.42% | 1.16x | STRONG 94/100 | HIGH 62/100 | Watch |
| 3 | INJ/USD ⭐ | 5.346 | 94.91 | +0.89% | 2.93x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | PUMP/USD | 0.002996 | 87.04 | +0.33% | 0.98x | STRONG 74/100 | HIGH 62/100 | Watch |
| 5 | STRK/USD ⭐ | 0.06009 | 85.91 | +1.69% | 1.19x | STRONG 83/100 | HIGH 68/100 | Watch |
| 6 | VVV/USD | 34.207 | 84.34 | +0.43% | 0.12x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 7 | HYPE/USD | 69 | 78.79 | +0.12% | 5.67x | STRONG 84/100 | HIGH 55/100 | Watch |
| 8 | LIGHTER/USD | 2.488 | 74.50 | +0.24% | 0.73x | MODERATE 67/100 | VERY_HIGH 75/100 | Watch |
| 9 | XBT/USD | 48260.9 | 74.19 | +0.12% | 0.99x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | TAO/USD | 169.723 | 73.37 | -0.11% | 3.70x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 11 | ETH/USD ⭐ | 1561.9 | 73.15 | +0.23% | 1.03x | STRONG 82/100 | HIGH 62/100 | Watch |
| 12 | SUI/USD | 0.5794 | 71.75 | +0.02% | 3.66x | STRONG 81/100 | HIGH 55/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 754.14 | 93.40 | +0.42% | 1.16x | 40418 | STRONG 92/100 | HIGH 62/100 | Watch |
| 2 | ENA/USD ⭐ | 0.1335 | 91.79 | +0.60% | 4.26x | 6312 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | INJ/USD ⭐ | 5.353 | 82.97 | +0.89% | 2.93x | 2862 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 4 | ARB/USD | 0.1118 | 82.68 | +0.54% | 2.84x | 2499 | STRONG 96/100 | HIGH 55/100 | Consider small entry |
| 5 | STRK/USD ⭐ | 0.05991 | 81.65 | +1.69% | 1.19x | 5517 | STRONG 81/100 | HIGH 68/100 | Watch |
| 6 | ETH/USD ⭐ | 1562.75 | 80.20 | +0.23% | 1.03x | 45737 | STRONG 85/100 | HIGH 62/100 | Watch |
| 7 | CC/USD | 0.08229 | 78.91 | +0.10% | 2.23x | 5720 | STRONG 84/100 | HIGH 60/100 | Watch |
| 8 | NEAR/USD | 2.265 | 68.06 | +0.11% | 1.01x | 10482 | MODERATE 59/100 | HIGH 62/100 | Watch |

**Same-run overlap:** ENA/USD, ZEC/USD, INJ/USD, STRK/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
