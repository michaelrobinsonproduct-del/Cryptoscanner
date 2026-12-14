# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T04:46:27.446542+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49213833215
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b90e016f22a26245a60f0b6d265fef891ffd0939 (atomic ledger/results publication)
**Ledger generation:** 4071 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 57.83 | 73.492 | 59.011 | +0.70% | -0.10% | 2.58x | 1.7 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | DOT/USD | 0.5695 | 63.054 | 47.360 | +2.37% | +0.16% | 2.49x | 3.5 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | STRONG 77/100 | HIGH 60/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7631 | 55.533 | 54.782 | +4.15% | -0.10% | 1.13x | 11.8 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | WEAK 33/100 | EXTREME 86/100 | Do nothing | WATCH |
| 4 | HBAR/USD | 0.04781 | 54.539 | 39.411 | +1.27% | +0.06% | 2.48x | 4.2 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | STRONG 72/100 | HIGH 60/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1043 | 53.376 | 52.274 | +3.58% | -0.48% | 1.35x | 19.2 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 6 | UNI/USD | 3.9994 | 52.782 | 48.026 | +1.10% | +0.14% | 1.41x | 3.8 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | MODERATE 61/100 | HIGH 55/100 | Watch | WATCH |
| 7 | MON/USD | 0.00702 | 51.583 | 54.266 | +3.85% | +0.86% | 0.30x | 14.3 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.5158 | 50.979 | 56.119 | +0.39% | -0.06% | 0.52x | 3.2 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LINK/USD | 7.24245 | 49.876 | 38.856 | +0.48% | +0.23% | 1.99x | 3.0 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 10 | LTC/USD | 40.17 | 48.933 | 49.345 | +0.37% | -0.02% | 0.97x | 5.0 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | WEAK 29/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | NIGHT/USD | 0.03846 | 47.647 | 46.481 | +1.10% | +0.29% | 0.97x | 2.6 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2445 | 46.450 | 54.226 | +3.91% | +0.25% | 0.10x | 8.2 | 2026-12-14T04:46:19.372170+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | SOL/USD | 59.011 | 57.83 | -0.10% | 2.58x |
| 2 | NEAR/USD | 56.119 | 2.5158 | -0.06% | 0.52x |
| 3 | TRUMP/USD | 54.782 | 0.7631 | -0.10% | 1.13x |
| 4 | MON/USD | 54.266 | 0.00702 | +0.86% | 0.30x |
| 5 | TIA/USD | 54.226 | 0.2445 | +0.25% | 0.10x |
| 6 | ENA/USD | 52.274 | 0.1043 | -0.48% | 1.35x |
| 7 | LTC/USD | 49.345 | 40.17 | -0.02% | 0.97x |
| 8 | UNI/USD | 48.026 | 3.9994 | +0.14% | 1.41x |
| 9 | DOT/USD | 47.360 | 0.5695 | +0.16% | 2.49x |
| 10 | NIGHT/USD | 46.481 | 0.03846 | +0.29% | 0.97x |
| 11 | HBAR/USD | 39.411 | 0.04781 | +0.06% | 2.48x |
| 12 | LINK/USD | 38.856 | 7.24245 | +0.23% | 1.99x |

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

- Persisted scans: 4071; predictions: 39050; observations: 2463098.
- Matured sampled outcomes across 1/6/24/48h: 115586; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49213833215 · **Generation:** 4071 · **Legacy run:** 49213833215
**Main quote time:** 2026-12-14T04:46:27.446542+00:00 · **Legacy report time:** 2026-12-14T04:47:20.625027+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD | 57.83 | 73.49 | -0.10% | 2.58x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | DOT/USD ⭐ | 0.5695 | 63.05 | +0.16% | 2.49x | STRONG 87/100 | HIGH 60/100 | Watch |
| 3 | TRUMP/USD | 0.7631 | 55.53 | -0.10% | 1.13x | WEAK 33/100 | EXTREME 86/100 | Do nothing |
| 4 | HBAR/USD | 0.04781 | 54.54 | +0.06% | 2.48x | STRONG 72/100 | HIGH 60/100 | Watch |
| 5 | ENA/USD | 0.1043 | 53.38 | -0.48% | 1.35x | WEAK 42/100 | HIGH 67/100 | Watch |
| 6 | UNI/USD ⭐ | 3.9994 | 52.78 | +0.14% | 1.41x | STRONG 71/100 | HIGH 55/100 | Watch |
| 7 | MON/USD | 0.00702 | 51.58 | +0.86% | 0.30x | MODERATE 51/100 | VERY_HIGH 81/100 | Watch |
| 8 | NEAR/USD | 2.5158 | 50.98 | -0.06% | 0.52x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LINK/USD | 7.24245 | 49.88 | +0.23% | 1.99x | STRONG 70/100 | HIGH 55/100 | Watch |
| 10 | LTC/USD | 40.17 | 48.93 | -0.02% | 0.97x | WEAK 29/100 | HIGH 68/100 | Do nothing |
| 11 | NIGHT/USD | 0.03846 | 47.65 | +0.29% | 0.97x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 12 | TIA/USD | 0.2445 | 46.45 | +0.25% | 0.10x | MODERATE 53/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DOT/USD ⭐ | 0.5701 | 67.69 | +0.16% | 2.49x | 8987 | STRONG 89/100 | HIGH 60/100 | Watch |
| 2 | UNI/USD ⭐ | 3.9994 | 52.08 | +0.14% | 1.41x | 6782 | STRONG 71/100 | HIGH 55/100 | Watch |

**Same-run overlap:** DOT/USD, UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
