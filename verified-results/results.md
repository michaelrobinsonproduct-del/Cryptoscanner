# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T17:21:46.191609+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50655298707
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 104550e4de005b5f81d8c5fde0270a55ed1c1212 (atomic ledger/results publication)
**Ledger generation:** 4801 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 22.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 31.245 | 90.512 | 93.770 | +9.34% | -1.28% | 1.31x | 12.5 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 2 | PIEVERSE/USD | 3.8591 | 88.341 | 68.666 | +7.33% | +0.94% | 6.81x | 20.5 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | STRONG 89/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10929 | 77.910 | 70.446 | +4.60% | +0.19% | 1.65x | 10.1 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04091 | 66.912 | 75.204 | +4.87% | -0.53% | 0.44x | 2.4 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | PROS/USD | 0.6556 | 63.533 | 65.975 | +9.19% | -0.87% | 1.19x | 22.9 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | WEAK 32/100 | EXTREME 85/100 | Do nothing | WATCH |
| 6 | LTC/USD | 44.04 | 62.918 | 56.243 | +0.50% | +0.30% | 1.52x | 4.5 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1609 | 61.498 | 58.265 | +4.62% | -0.43% | 1.54x | 12.5 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | XMR/USD | 381.74 | 58.223 | 53.254 | +0.37% | +0.54% | 1.23x | 8.6 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | MODERATE 64/100 | HIGH 62/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4941 | 44.556 | 45.161 | +2.16% | -0.07% | 0.97x | 9.4 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | MORPHO/USD | 1.75102 | 36.053 | 44.559 | +2.06% | +0.08% | 0.11x | 3.7 | 2026-12-20T17:21:38.699932+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 93.770 | 31.245 | -1.28% | 1.31x |
| 2 | NIGHT/USD | 75.204 | 0.04091 | -0.53% | 0.44x |
| 3 | ALGO/USD | 70.446 | 0.10929 | +0.19% | 1.65x |
| 4 | PIEVERSE/USD | 68.666 | 3.8591 | +0.94% | 6.81x |
| 5 | PROS/USD | 65.975 | 0.6556 | -0.87% | 1.19x |
| 6 | PONS/USD | 58.265 | 0.1609 | -0.43% | 1.54x |
| 7 | LTC/USD | 56.243 | 44.04 | +0.30% | 1.52x |
| 8 | XMR/USD | 53.254 | 381.74 | +0.54% | 1.23x |
| 9 | PEARL/USD | 45.161 | 1.4941 | -0.07% | 0.97x |
| 10 | MORPHO/USD | 44.559 | 1.75102 | +0.08% | 0.11x |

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

- Persisted scans: 4801; predictions: 47220; observations: 2900949.
- Matured sampled outcomes across 1/6/24/48h: 139479; gap abstentions: 45906. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50655298707 · **Generation:** 4801 · **Legacy run:** 50655298707
**Main quote time:** 2026-12-20T17:21:46.191609+00:00 · **Legacy report time:** 2026-12-20T17:22:16.894902+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 31.245 | 90.51 | -1.28% | 1.31x | MODERATE 60/100 | VERY_HIGH 71/100 | Do nothing |
| 2 | PIEVERSE/USD ⭐ | 3.8591 | 88.34 | +0.94% | 6.81x | STRONG 99/100 | VERY_HIGH 72/100 | Watch |
| 3 | ALGO/USD ⭐ | 0.10929 | 77.91 | +0.19% | 1.65x | STRONG 79/100 | HIGH 61/100 | Watch |
| 4 | NIGHT/USD | 0.04091 | 66.91 | -0.53% | 0.44x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 5 | PROS/USD | 0.6556 | 63.53 | -0.87% | 1.19x | WEAK 32/100 | EXTREME 85/100 | Do nothing |
| 6 | LTC/USD ⭐ | 44.04 | 62.92 | +0.30% | 1.52x | STRONG 86/100 | HIGH 55/100 | Consider small entry |
| 7 | PONS/USD | 0.1609 | 61.50 | -0.43% | 1.54x | MODERATE 46/100 | VERY_HIGH 72/100 | Watch |
| 8 | XMR/USD ⭐ | 381.74 | 58.22 | +0.54% | 1.23x | STRONG 74/100 | HIGH 62/100 | Watch |
| 9 | PEARL/USD | 1.4941 | 44.56 | -0.07% | 0.97x | WEAK 27/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | MORPHO/USD | 1.75102 | 36.05 | +0.08% | 0.11x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.10931 | 86.98 | +0.19% | 1.65x | 7368 | STRONG 88/100 | HIGH 55/100 | Watch |
| 2 | PIEVERSE/USD ⭐ | 3.8591 | 83.15 | +0.94% | 6.81x | 3200 | STRONG 100/100 | HIGH 66/100 | Consider small entry |
| 3 | LTC/USD ⭐ | 44.05 | 47.64 | +0.30% | 1.52x | 12506 | STRONG 79/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD ⭐ | 382.15 | 45.59 | +0.54% | 1.23x | 10813 | MODERATE 68/100 | HIGH 62/100 | Watch |

**Same-run overlap:** PIEVERSE/USD, ALGO/USD, LTC/USD, XMR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
