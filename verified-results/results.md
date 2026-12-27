# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T14:26:16.126722+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52121753586
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 68f66faac83dae694493152d495a400b3a5e6a9d (atomic ledger/results publication)
**Ledger generation:** 5579 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 42.76 | 61.295 | 54.854 | +1.38% | +0.14% | 1.57x | 2.3 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 66/100 | HIGH 55/100 | Watch | WATCH |
| 2 | ZEC/USD | 806.17 | 58.272 | 55.219 | +0.31% | -0.02% | 1.31x | 4.0 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 49/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1591.87 | 56.801 | 61.068 | +0.87% | +0.13% | 0.51x | 0.1 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.03912 | 55.734 | 52.715 | +2.03% | +0.59% | 1.01x | 2.6 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 63/100 | HIGH 62/100 | Watch | WATCH |
| 5 | XBT/USD | 49710.4 | 53.374 | 60.844 | +0.84% | +0.03% | 0.24x | 0.0 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 60.29 | 52.730 | 58.493 | +0.62% | +0.08% | 0.38x | 1.7 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | DGAI/USD | 0.70338 | 49.001 | 50.346 | +2.07% | +0.11% | 0.81x | 14.1 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 8 | UNI/USD | 4.6062 | 43.411 | 50.314 | +1.37% | +0.22% | 0.20x | 6.7 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | LINK/USD | 7.85792 | 40.953 | 40.006 | +0.53% | +0.24% | 0.97x | 4.8 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 50/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SUI/USD | 0.5741 | 40.396 | 46.007 | +0.68% | +0.17% | 0.35x | 3.5 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | SHIB/USD | 3.181e-06 | 35.165 | 31.070 | +0.38% | +0.06% | 1.38x | 6.3 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | MODERATE 53/100 | HIGH 67/100 | Watch | WATCH |
| 12 | TRX/USD | 0.286916 | 33.672 | 35.874 | +0.42% | +0.00% | 0.78x | 1.9 | 2026-12-27T14:26:08.589790+00:00 | Not calibrated | WEAK 37/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 61.068 | 1591.87 | +0.13% | 0.51x |
| 2 | XBT/USD | 60.844 | 49710.4 | +0.03% | 0.24x |
| 3 | SOL/USD | 58.493 | 60.29 | +0.08% | 0.38x |
| 4 | ZEC/USD | 55.219 | 806.17 | -0.02% | 1.31x |
| 5 | LTC/USD | 54.854 | 42.76 | +0.14% | 1.57x |
| 6 | NIGHT/USD | 52.715 | 0.03912 | +0.59% | 1.01x |
| 7 | DGAI/USD | 50.346 | 0.70338 | +0.11% | 0.81x |
| 8 | UNI/USD | 50.314 | 4.6062 | +0.22% | 0.20x |
| 9 | SUI/USD | 46.007 | 0.5741 | +0.17% | 0.35x |
| 10 | LINK/USD | 40.006 | 7.85792 | +0.24% | 0.97x |
| 11 | TRX/USD | 35.874 | 0.286916 | +0.00% | 0.78x |
| 12 | SHIB/USD | 31.070 | 3.181e-06 | +0.06% | 1.38x |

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

- Persisted scans: 5579; predictions: 53820; observations: 3369011.
- Matured sampled outcomes across 1/6/24/48h: 163154; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52121753586 · **Generation:** 5579 · **Legacy run:** 52121753586
**Main quote time:** 2026-12-27T14:26:16.126722+00:00 · **Legacy report time:** 2026-12-27T14:26:38.911245+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 42.76 | 61.29 | +0.14% | 1.57x | STRONG 76/100 | HIGH 55/100 | Watch |
| 2 | ZEC/USD | 806.17 | 58.27 | -0.02% | 1.31x | MODERATE 49/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1591.87 | 56.80 | +0.13% | 0.51x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 4 | NIGHT/USD ⭐ | 0.03912 | 55.73 | +0.59% | 1.01x | STRONG 73/100 | HIGH 62/100 | Watch |
| 5 | XBT/USD | 49710.4 | 53.37 | +0.03% | 0.24x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 60.29 | 52.73 | +0.08% | 0.38x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | DGAI/USD | 0.70338 | 49.00 | +0.11% | 0.81x | WEAK 40/100 | HIGH 68/100 | Watch |
| 8 | UNI/USD | 4.6062 | 43.41 | +0.22% | 0.20x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | LINK/USD | 7.85792 | 40.95 | +0.24% | 0.97x | MODERATE 50/100 | HIGH 62/100 | Watch |
| 10 | SUI/USD | 0.5741 | 40.40 | +0.17% | 0.35x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 11 | SHIB/USD | 3.181e-06 | 35.17 | +0.06% | 1.38x | MODERATE 53/100 | HIGH 67/100 | Watch |
| 12 | TRX/USD | 0.286916 | 33.67 | +0.00% | 0.78x | WEAK 37/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03912 | 63.95 | +0.59% | 1.01x | 23916 | STRONG 77/100 | HIGH 62/100 | Watch |
| 2 | LTC/USD ⭐ | 42.8 | 62.53 | +0.14% | 1.57x | 9293 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
