# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T18:48:38.803723+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49618601704
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 2f0644bbbaaf322d0f65dd5cc462aa938f1d346f (atomic ledger/results publication)
**Ledger generation:** 4281 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 594; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.09903 | 101.540 | 95.961 | +8.82% | +0.83% | 1.14x | 8.1 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 2 | STRK/USD | 0.04532 | 93.549 | 86.883 | +7.06% | +1.11% | 1.11x | 6.6 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | STRONG 82/100 | HIGH 62/100 | Watch | WATCH |
| 3 | HYPE/USD | 63.76 | 89.363 | 86.065 | +4.66% | -0.11% | 1.38x | 3.1 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | MODERATE 65/100 | HIGH 61/100 | Watch | WATCH |
| 4 | VVV/USD | 22.84 | 84.669 | 88.372 | +6.13% | -0.71% | 0.98x | 7.9 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 5 | CC/USD | 0.07271 | 82.605 | 65.529 | +3.95% | +0.42% | 5.11x | 4.1 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | STRONG 96/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | ZBCN/USD | 0.001415 | 73.969 | 66.263 | +8.85% | +0.64% | 1.45x | 21.2 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | QNT/USD | 114.76 | 67.144 | 67.384 | +3.21% | +0.19% | 0.88x | 6.1 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 8 | LINK/USD | 7.05108 | 65.945 | 68.737 | +2.34% | -0.01% | 0.73x | 5.3 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | FARTCOIN/USD | 0.05756 | 65.914 | 70.982 | +5.60% | -0.28% | 0.63x | 12.2 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 10 | XRP/USD | 0.74941 | 57.504 | 58.451 | +0.54% | -0.29% | 1.05x | 0.7 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 11 | ETH/USD | 1400.8 | 56.954 | 63.687 | +1.25% | -0.29% | 0.47x | 0.1 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 39.88 | 53.854 | 58.517 | +0.68% | -0.25% | 0.66x | 2.5 | 2026-12-15T18:48:30.224503+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 95.961 | 0.09903 | +0.83% | 1.14x |
| 2 | VVV/USD | 88.372 | 22.84 | -0.71% | 0.98x |
| 3 | STRK/USD | 86.883 | 0.04532 | +1.11% | 1.11x |
| 4 | HYPE/USD | 86.065 | 63.76 | -0.11% | 1.38x |
| 5 | FARTCOIN/USD | 70.982 | 0.05756 | -0.28% | 0.63x |
| 6 | LINK/USD | 68.737 | 7.05108 | -0.01% | 0.73x |
| 7 | QNT/USD | 67.384 | 114.76 | +0.19% | 0.88x |
| 8 | ZBCN/USD | 66.263 | 0.001415 | +0.64% | 1.45x |
| 9 | CC/USD | 65.529 | 0.07271 | +0.42% | 5.11x |
| 10 | ETH/USD | 63.687 | 1400.8 | -0.29% | 0.47x |
| 11 | LTC/USD | 58.517 | 39.88 | -0.25% | 0.66x |
| 12 | XRP/USD | 58.451 | 0.74941 | -0.29% | 1.05x |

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

- Persisted scans: 4281; predictions: 41284; observations: 2588935.
- Matured sampled outcomes across 1/6/24/48h: 122213; gap abstentions: 38147. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49618601704 · **Generation:** 4281 · **Legacy run:** 49618601704
**Main quote time:** 2026-12-15T18:48:38.803723+00:00 · **Legacy report time:** 2026-12-15T18:49:06.187044+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09903 | 101.54 | +0.83% | 1.14x | STRONG 95/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD ⭐ | 0.04532 | 93.55 | +1.11% | 1.11x | STRONG 92/100 | HIGH 62/100 | Watch |
| 3 | HYPE/USD | 63.76 | 89.36 | -0.11% | 1.38x | MODERATE 65/100 | HIGH 61/100 | Watch |
| 4 | VVV/USD | 22.84 | 84.67 | -0.71% | 0.98x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 5 | CC/USD ⭐ | 0.07271 | 82.61 | +0.42% | 5.11x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ZBCN/USD ⭐ | 0.001415 | 73.97 | +0.64% | 1.45x | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 7 | QNT/USD | 114.76 | 67.14 | +0.19% | 0.88x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 8 | LINK/USD | 7.05108 | 65.94 | -0.01% | 0.73x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 9 | FARTCOIN/USD | 0.05756 | 65.91 | -0.28% | 0.63x | WEAK 33/100 | VERY_HIGH 82/100 | Do nothing |
| 10 | XRP/USD | 0.74941 | 57.50 | -0.29% | 1.05x | WEAK 39/100 | HIGH 68/100 | Watch |
| 11 | ETH/USD | 1400.8 | 56.95 | -0.29% | 0.47x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 39.88 | 53.85 | -0.25% | 0.66x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD ⭐ | 0.0727 | 96.66 | +0.42% | 5.11x | 7947 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ICNT/USD | 0.4549 | 88.68 | +3.86% | 5.89x | 4387 | STRONG 89/100 | VERY_HIGH 82/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.099 | 88.06 | +0.83% | 1.14x | 12635 | STRONG 89/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD ⭐ | 0.04526 | 82.88 | +1.11% | 1.11x | 10382 | STRONG 76/100 | VERY_HIGH 74/100 | Watch |
| 5 | ZBCN/USD ⭐ | 0.001421 | 74.84 | +0.64% | 1.45x | 4289 | STRONG 77/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** ALGO/USD, STRK/USD, CC/USD, ZBCN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
