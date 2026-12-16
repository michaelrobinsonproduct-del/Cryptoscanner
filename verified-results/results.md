# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T15:30:33.511092+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49832222446
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 681396b45f22f08b49e08bc56b55550dbaf02302 (atomic ledger/results publication)
**Ledger generation:** 4395 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TRUMP/USD | 0.8083 | 75.911 | 75.823 | +6.64% | +0.29% | 0.87x | 8.7 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | MODERATE 68/100 | HIGH 67/100 | Watch | WATCH |
| 2 | VVV/USD | 23.852 | 72.688 | 69.406 | +3.62% | +0.13% | 1.26x | 14.3 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | MODERATE 56/100 | HIGH 61/100 | Watch | WATCH |
| 3 | TAO/USD | 147.5274 | 59.999 | 64.641 | +2.16% | -0.51% | 0.79x | 10.9 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.0998 | 58.159 | 58.876 | +3.53% | -0.60% | 1.23x | 20.1 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 5 | FIL/USD | 0.3824 | 56.038 | 42.992 | +1.95% | -0.39% | 5.96x | 5.2 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 6 | SENT/USD | 0.023812 | 54.061 | 59.588 | +5.01% | -0.89% | 0.89x | 12.6 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 27/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | PEPE/USD | 3.54e-06 | 53.692 | 58.998 | +2.40% | -0.23% | 0.58x | 5.6 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | FARTCOIN/USD | 0.05972 | 47.537 | 49.688 | +2.68% | -0.13% | 0.85x | 15.1 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | AVAX/USD | 5.526 | 47.048 | 41.117 | +0.66% | -0.13% | 1.66x | 7.2 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 44/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.00309 | 46.731 | 40.486 | +1.85% | -0.13% | 1.69x | 9.7 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 11 | MORPHO/USD | 1.31184 | 44.326 | 33.390 | +0.54% | -0.81% | 4.02x | 3.2 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 12 | ZEREBRO/USD | 0.02172 | 42.948 | 24.704 | +0.42% | +0.65% | 2.52x | 18.5 | 2026-12-16T15:30:24.438574+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUMP/USD | 75.823 | 0.8083 | +0.29% | 0.87x |
| 2 | VVV/USD | 69.406 | 23.852 | +0.13% | 1.26x |
| 3 | TAO/USD | 64.641 | 147.5274 | -0.51% | 0.79x |
| 4 | SENT/USD | 59.588 | 0.023812 | -0.89% | 0.89x |
| 5 | PEPE/USD | 58.998 | 3.54e-06 | -0.23% | 0.58x |
| 6 | ENA/USD | 58.876 | 0.0998 | -0.60% | 1.23x |
| 7 | FARTCOIN/USD | 49.688 | 0.05972 | -0.13% | 0.85x |
| 8 | FIL/USD | 42.992 | 0.3824 | -0.39% | 5.96x |
| 9 | AVAX/USD | 41.117 | 5.526 | -0.13% | 1.66x |
| 10 | PENGU/USD | 40.486 | 0.00309 | -0.13% | 1.69x |
| 11 | MORPHO/USD | 33.390 | 1.31184 | -0.81% | 4.02x |
| 12 | ZEREBRO/USD | 24.704 | 0.02172 | +0.65% | 2.52x |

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

- Persisted scans: 4395; predictions: 42633; observations: 2657048.
- Matured sampled outcomes across 1/6/24/48h: 125345; gap abstentions: 39991. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 49832222446 · **Generation:** 4395 · **Legacy run:** 49832222446
**Main quote time:** 2026-12-16T15:30:33.511092+00:00 · **Legacy report time:** 2026-12-16T15:31:02.563141+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TRUMP/USD | 0.8083 | 75.91 | +0.29% | 0.87x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 2 | VVV/USD ⭐ | 23.852 | 72.69 | +0.13% | 1.26x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | TAO/USD | 147.5274 | 60.00 | -0.51% | 0.79x | WEAK 30/100 | VERY_HIGH 74/100 | Do nothing |
| 4 | ENA/USD | 0.0998 | 58.16 | -0.60% | 1.23x | WEAK 29/100 | VERY_HIGH 80/100 | Do nothing |
| 5 | FIL/USD | 0.3824 | 56.04 | -0.39% | 5.96x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 6 | SENT/USD | 0.023812 | 54.06 | -0.89% | 0.89x | WEAK 27/100 | EXTREME 86/100 | Do nothing |
| 7 | PEPE/USD | 3.54e-06 | 53.69 | -0.23% | 0.58x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | FARTCOIN/USD | 0.05972 | 47.54 | -0.13% | 0.85x | WEAK 24/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | AVAX/USD | 5.526 | 47.05 | -0.13% | 1.66x | WEAK 44/100 | HIGH 61/100 | Watch |
| 10 | PENGU/USD | 0.00309 | 46.73 | -0.13% | 1.69x | WEAK 43/100 | HIGH 66/100 | Watch |
| 11 | MORPHO/USD | 1.31184 | 44.33 | -0.81% | 4.02x | MODERATE 52/100 | VERY_HIGH 73/100 | Watch |
| 12 | ZEREBRO/USD | 0.02172 | 42.95 | +0.65% | 2.52x | STRONG 71/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.856 | 79.84 | +0.13% | 1.26x | 11676 | STRONG 70/100 | HIGH 61/100 | Watch |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
