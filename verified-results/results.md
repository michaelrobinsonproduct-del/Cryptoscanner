# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T12:33:10.069527+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50624763956
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 114bafc8f41065f2128cca43ce7a1f1a6182bbfd (atomic ledger/results publication)
**Ledger generation:** 4781 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.046 | 91.493 | 84.551 | +5.15% | +0.23% | 1.58x | 8.3 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | BASED/USD | 0.06291 | 86.646 | 69.559 | +9.43% | +0.42% | 3.82x | 12.7 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | STRONG 93/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.10857 | 60.019 | 66.217 | +3.91% | -0.06% | 0.41x | 7.4 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | EIGEN/USD | 0.0884 | 58.604 | 48.462 | +4.62% | +2.53% | 0.75x | 34.0 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | USELESS/USD | 0.12646 | 58.095 | 58.260 | +11.56% | +0.93% | 0.52x | 44.4 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 44/100 | EXTREME 97/100 | Do nothing | WATCH |
| 6 | NIGHT/USD | 0.03959 | 44.961 | 46.527 | +1.49% | +0.13% | 0.78x | 5.1 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 42/100 | HIGH 62/100 | Watch | WATCH |
| 7 | LINK/USD | 7.93523 | 39.530 | 42.104 | +0.42% | +0.02% | 0.73x | 3.1 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | PIEVERSE/USD | 3.6994 | 39.062 | 45.032 | +2.89% | +0.47% | 0.17x | 17.9 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4764 | 37.010 | 40.832 | +0.95% | -0.73% | 0.98x | 4.1 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 10 | AERO/USD | 0.4234 | 36.466 | 40.718 | +2.02% | +0.36% | 0.40x | 11.8 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 11 | PONS/USD | 0.1557 | 28.495 | 33.206 | +1.24% | -0.51% | 0.79x | 12.9 | 2026-12-20T12:33:04.077027+00:00 | Not calibrated | WEAK 14/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 84.551 | 30.046 | +0.23% | 1.58x |
| 2 | BASED/USD | 69.559 | 0.06291 | +0.42% | 3.82x |
| 3 | ALGO/USD | 66.217 | 0.10857 | -0.06% | 0.41x |
| 4 | USELESS/USD | 58.260 | 0.12646 | +0.93% | 0.52x |
| 5 | EIGEN/USD | 48.462 | 0.0884 | +2.53% | 0.75x |
| 6 | NIGHT/USD | 46.527 | 0.03959 | +0.13% | 0.78x |
| 7 | PIEVERSE/USD | 45.032 | 3.6994 | +0.47% | 0.17x |
| 8 | LINK/USD | 42.104 | 7.93523 | +0.02% | 0.73x |
| 9 | PEARL/USD | 40.832 | 1.4764 | -0.73% | 0.98x |
| 10 | AERO/USD | 40.718 | 0.4234 | +0.36% | 0.40x |
| 11 | PONS/USD | 33.206 | 0.1557 | -0.51% | 0.79x |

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

- Persisted scans: 4781; predictions: 47018; observations: 2888889.
- Matured sampled outcomes across 1/6/24/48h: 138861; gap abstentions: 45707. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50624763956 · **Generation:** 4781 · **Legacy run:** 50624763956
**Main quote time:** 2026-12-20T12:33:10.069527+00:00 · **Legacy report time:** 2026-12-20T12:33:38.882862+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.046 | 91.49 | +0.23% | 1.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | BASED/USD ⭐ | 0.06291 | 86.65 | +0.42% | 3.82x | STRONG 100/100 | VERY_HIGH 73/100 | Watch |
| 3 | ALGO/USD | 0.10857 | 60.02 | -0.06% | 0.41x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 4 | EIGEN/USD | 0.0884 | 58.60 | +2.53% | 0.75x | MODERATE 49/100 | EXTREME 87/100 | Do nothing |
| 5 | USELESS/USD | 0.12646 | 58.09 | +0.93% | 0.52x | WEAK 44/100 | EXTREME 97/100 | Do nothing |
| 6 | NIGHT/USD | 0.03959 | 44.96 | +0.13% | 0.78x | WEAK 42/100 | HIGH 62/100 | Watch |
| 7 | LINK/USD | 7.93523 | 39.53 | +0.02% | 0.73x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 8 | PIEVERSE/USD | 3.6994 | 39.06 | +0.47% | 0.17x | MODERATE 45/100 | VERY_HIGH 81/100 | Watch |
| 9 | PEARL/USD | 1.4764 | 37.01 | -0.73% | 0.98x | WEAK 24/100 | VERY_HIGH 73/100 | Do nothing |
| 10 | AERO/USD | 0.4234 | 36.47 | +0.36% | 0.40x | WEAK 43/100 | VERY_HIGH 81/100 | Watch |
| 11 | PONS/USD | 0.1557 | 28.50 | -0.51% | 0.79x | WEAK 14/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.296 | 86.78 | +0.23% | 1.58x | 8274 | STRONG 88/100 | HIGH 67/100 | Consider small entry |
| 2 | BASED/USD ⭐ | 0.06291 | 64.48 | +0.42% | 3.82x | 800 | STRONG 92/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, BASED/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
