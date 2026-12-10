# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T12:48:51.970937+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48548745022
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0271a6d03023eaf5a3622d52b37b309b8c65dfc9 (atomic ledger/results publication)
**Ledger generation:** 3678 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 579; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 26.312 | 100.505 | 91.286 | +5.86% | +0.40% | 1.72x | 9.5 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | FET/USD | 0.0921 | 83.631 | 75.637 | +5.98% | +0.11% | 1.75x | 21.7 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | MODERATE 67/100 | HIGH 67/100 | Watch | WATCH |
| 3 | APE/USD | 0.05001 | 73.622 | 41.248 | +2.82% | +3.94% | 2.27x | 19.9 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 83/100 | Watch | WATCH |
| 4 | CAP/USD | 0.095767 | 65.778 | 59.363 | +2.83% | +1.24% | 1.02x | 6.2 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 5 | TAO/USD | 151.1843 | 54.735 | 57.483 | +0.71% | +0.37% | 0.54x | 4.9 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | STRN/USD | 0.11562 | 54.327 | 44.712 | +1.51% | -1.08% | 9.17x | 39.1 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 7 | DOT/USD | 0.5451 | 48.894 | 52.696 | +1.23% | +0.39% | 0.43x | 1.8 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | MORPHO/USD | 1.2874 | 45.938 | 30.725 | +0.37% | +0.60% | 2.22x | 7.5 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | STRONG 78/100 | HIGH 60/100 | Watch | WATCH |
| 9 | TRUST/USD | 0.07907 | 45.530 | 51.307 | +2.82% | -0.74% | 0.79x | 11.4 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 10 | TIA/USD | 0.2517 | 32.460 | 37.678 | +1.49% | +0.60% | 0.18x | 7.9 | 2026-12-10T12:48:44.123553+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 91.286 | 26.312 | +0.40% | 1.72x |
| 2 | FET/USD | 75.637 | 0.0921 | +0.11% | 1.75x |
| 3 | CAP/USD | 59.363 | 0.095767 | +1.24% | 1.02x |
| 4 | TAO/USD | 57.483 | 151.1843 | +0.37% | 0.54x |
| 5 | DOT/USD | 52.696 | 0.5451 | +0.39% | 0.43x |
| 6 | TRUST/USD | 51.307 | 0.07907 | -0.74% | 0.79x |
| 7 | STRN/USD | 44.712 | 0.11562 | -1.08% | 9.17x |
| 8 | APE/USD | 41.248 | 0.05001 | +3.94% | 2.27x |
| 9 | TIA/USD | 37.678 | 0.2517 | +0.60% | 0.18x |
| 10 | MORPHO/USD | 30.725 | 1.2874 | +0.60% | 2.22x |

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

- Persisted scans: 3678; predictions: 34524; observations: 2227813.
- Matured sampled outcomes across 1/6/24/48h: 97381; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48548745022 · **Generation:** 3678 · **Legacy run:** 48548745022
**Main quote time:** 2026-12-10T12:48:51.970937+00:00 · **Legacy report time:** 2026-12-10T12:49:23.779971+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.312 | 100.51 | +0.40% | 1.72x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0921 | 83.63 | +0.11% | 1.75x | STRONG 77/100 | HIGH 67/100 | Watch |
| 3 | APE/USD ⭐ | 0.05001 | 73.62 | +3.94% | 2.27x | STRONG 97/100 | VERY_HIGH 83/100 | Watch |
| 4 | CAP/USD ⭐ | 0.095767 | 65.78 | +1.24% | 1.02x | STRONG 78/100 | HIGH 62/100 | Watch |
| 5 | TAO/USD | 151.1843 | 54.73 | +0.37% | 0.54x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 6 | STRN/USD | 0.11562 | 54.33 | -1.08% | 9.17x | WEAK 42/100 | VERY_HIGH 77/100 | Watch |
| 7 | DOT/USD | 0.5451 | 48.89 | +0.39% | 0.43x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 8 | MORPHO/USD | 1.2874 | 45.94 | +0.60% | 2.22x | STRONG 78/100 | HIGH 60/100 | Watch |
| 9 | TRUST/USD | 0.07907 | 45.53 | -0.74% | 0.79x | WEAK 23/100 | VERY_HIGH 74/100 | Do nothing |
| 10 | TIA/USD | 0.2517 | 32.46 | +0.60% | 0.18x | MODERATE 46/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 26.281 | 89.09 | +0.40% | 1.72x | 11935 | STRONG 90/100 | HIGH 67/100 | Consider small entry |
| 2 | FET/USD ⭐ | 0.0921 | 82.09 | +0.11% | 1.75x | 6788 | STRONG 76/100 | HIGH 67/100 | Watch |
| 3 | APE/USD ⭐ | 0.05 | 69.51 | +3.94% | 2.27x | 5123 | STRONG 90/100 | EXTREME 89/100 | Do nothing |
| 4 | CAP/USD ⭐ | 0.095767 | 67.31 | +1.24% | 1.02x | 17600 | MODERATE 64/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** VVV/USD, FET/USD, APE/USD, CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
