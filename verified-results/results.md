# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T08:47:26.093128+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49247040819
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e94b16f65aa17d2941eed52f52cbbb31b52b0473 (atomic ledger/results publication)
**Ledger generation:** 4088 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00746 | 78.865 | 76.495 | +10.36% | -0.40% | 1.44x | 13.4 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 54/100 | HIGH 67/100 | Watch | WATCH |
| 2 | UNI/USD | 4.0021 | 60.743 | 44.018 | +1.17% | +0.34% | 3.77x | 4.5 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.09492 | 59.786 | 52.448 | +2.12% | -0.01% | 1.74x | 6.3 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XPL/USD | 0.02678 | 54.583 | 40.251 | +1.86% | +0.22% | 2.32x | 11.2 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | STRONG 77/100 | HIGH 66/100 | Watch | WATCH |
| 5 | XDC/USD | 0.02484 | 50.100 | 48.126 | +3.80% | +0.20% | 1.10x | 20.1 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 50/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | TIA/USD | 0.2397 | 44.309 | 43.211 | +1.87% | +0.33% | 0.94x | 4.2 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 52/100 | HIGH 67/100 | Watch | WATCH |
| 7 | TRX/USD | 0.277574 | 42.179 | 37.375 | +0.50% | -0.06% | 1.51x | 0.7 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | WEAK 41/100 | HIGH 66/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04785 | 41.408 | 39.886 | +1.36% | +0.15% | 1.08x | 4.2 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 9 | XCN/USD | 0.002596 | 37.451 | 26.130 | +0.58% | +0.00% | 2.13x | 19.3 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | MODERATE 59/100 | HIGH 66/100 | Watch | WATCH |
| 10 | CC/USD | 0.07083 | 35.372 | 38.818 | +1.00% | +0.11% | 0.60x | 1.4 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5608 | 34.118 | 36.398 | +0.81% | +0.11% | 0.72x | 3.6 | 2026-12-14T08:47:19.030925+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 76.495 | 0.00746 | -0.40% | 1.44x |
| 2 | ALGO/USD | 52.448 | 0.09492 | -0.01% | 1.74x |
| 3 | XDC/USD | 48.126 | 0.02484 | +0.20% | 1.10x |
| 4 | UNI/USD | 44.018 | 4.0021 | +0.34% | 3.77x |
| 5 | TIA/USD | 43.211 | 0.2397 | +0.33% | 0.94x |
| 6 | XPL/USD | 40.251 | 0.02678 | +0.22% | 2.32x |
| 7 | HBAR/USD | 39.886 | 0.04785 | +0.15% | 1.08x |
| 8 | CC/USD | 38.818 | 0.07083 | +0.11% | 0.60x |
| 9 | TRX/USD | 37.375 | 0.277574 | -0.06% | 1.51x |
| 10 | DOT/USD | 36.398 | 0.5608 | +0.11% | 0.72x |
| 11 | XCN/USD | 26.130 | 0.002596 | +0.00% | 2.13x |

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

- Persisted scans: 4088; predictions: 39249; observations: 2473332.
- Matured sampled outcomes across 1/6/24/48h: 116354; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49247040819 · **Generation:** 4088 · **Legacy run:** 49247040819
**Main quote time:** 2026-12-14T08:47:26.093128+00:00 · **Legacy report time:** 2026-12-14T08:48:18.200763+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00746 | 78.86 | -0.40% | 1.44x | MODERATE 54/100 | HIGH 67/100 | Watch |
| 2 | UNI/USD | 4.0021 | 60.74 | +0.34% | 3.77x | STRONG 85/100 | HIGH 55/100 | Watch |
| 3 | ALGO/USD | 0.09492 | 59.79 | -0.01% | 1.74x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 4 | XPL/USD ⭐ | 0.02678 | 54.58 | +0.22% | 2.32x | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 5 | XDC/USD ⭐ | 0.02484 | 50.10 | +0.20% | 1.10x | MODERATE 60/100 | EXTREME 86/100 | Do nothing |
| 6 | TIA/USD | 0.2397 | 44.31 | +0.33% | 0.94x | MODERATE 52/100 | HIGH 67/100 | Watch |
| 7 | TRX/USD | 0.277574 | 42.18 | -0.06% | 1.51x | WEAK 41/100 | HIGH 66/100 | Watch |
| 8 | HBAR/USD ⭐ | 0.04785 | 41.41 | +0.15% | 1.08x | MODERATE 56/100 | HIGH 67/100 | Watch |
| 9 | XCN/USD | 0.002596 | 37.45 | +0.00% | 2.13x | MODERATE 59/100 | HIGH 66/100 | Watch |
| 10 | CC/USD | 0.07083 | 35.37 | +0.11% | 0.60x | WEAK 38/100 | VERY_HIGH 75/100 | Watch |
| 11 | DOT/USD | 0.5608 | 34.12 | +0.11% | 0.72x | WEAK 37/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XDC/USD ⭐ | 0.02484 | 68.66 | +0.20% | 1.10x | 2531 | MODERATE 69/100 | EXTREME 86/100 | Do nothing |
| 2 | XPL/USD ⭐ | 0.02682 | 53.84 | +0.22% | 2.32x | 4677 | STRONG 87/100 | HIGH 66/100 | Consider small entry |
| 3 | HBAR/USD ⭐ | 0.04785 | 44.69 | +0.15% | 1.08x | 2344 | MODERATE 57/100 | HIGH 67/100 | Watch |

**Same-run overlap:** XPL/USD, XDC/USD, HBAR/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
