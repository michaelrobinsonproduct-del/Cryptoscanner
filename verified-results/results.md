# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T21:56:56.126595+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/53043187774
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1aac2225bbdf34bc9b59fb70f178efffb1f9106c (atomic ledger/results publication)
**Ledger generation:** 6089 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | HYPE/USD | 70.55 | 109.734 | 99.292 | +6.62% | -0.91% | 8.95x | 1.4 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | PUMP/USD | 0.003723 | 104.593 | 92.275 | +6.92% | -0.54% | 7.16x | 10.7 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | STRONG 75/100 | HIGH 67/100 | Watch | WATCH |
| 3 | STRK/USD | 0.07641 | 88.347 | 77.905 | +3.83% | -0.91% | 3.45x | 7.8 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | CC/USD | 0.10151 | 86.963 | 83.091 | +4.29% | -0.03% | 1.40x | 3.9 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ZEC/USD | 1029.15 | 78.704 | 90.684 | +5.73% | -2.19% | 0.90x | 8.8 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 6 | ATOM/USD | 0.9568 | 70.599 | 57.113 | +4.48% | -0.30% | 2.73x | 13.6 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | QNT/USD | 114.24 | 57.990 | 46.035 | +0.78% | -0.61% | 3.76x | 6.1 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | DGAI/USD | 0.73884 | 56.638 | 57.397 | +3.09% | -0.08% | 0.96x | 18.1 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 9 | W/USD | 0.006166 | 50.626 | 41.555 | +2.22% | -1.19% | 6.48x | 9.7 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 77/100 | Watch | WATCH |
| 10 | PAXG/USD | 3555.66 | 45.493 | 49.793 | +1.39% | +0.09% | 0.53x | 2.2 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | PENGU/USD | 0.003564 | 39.865 | 38.537 | +0.34% | -0.34% | 1.30x | 2.8 | 2026-12-31T21:56:48.301581+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 99.292 | 70.55 | -0.91% | 8.95x |
| 2 | PUMP/USD | 92.275 | 0.003723 | -0.54% | 7.16x |
| 3 | ZEC/USD | 90.684 | 1029.15 | -2.19% | 0.90x |
| 4 | CC/USD | 83.091 | 0.10151 | -0.03% | 1.40x |
| 5 | STRK/USD | 77.905 | 0.07641 | -0.91% | 3.45x |
| 6 | DGAI/USD | 57.397 | 0.73884 | -0.08% | 0.96x |
| 7 | ATOM/USD | 57.113 | 0.9568 | -0.30% | 2.73x |
| 8 | PAXG/USD | 49.793 | 3555.66 | +0.09% | 0.53x |
| 9 | QNT/USD | 46.035 | 114.24 | -0.61% | 3.76x |
| 10 | W/USD | 41.555 | 0.006166 | -1.19% | 6.48x |
| 11 | PENGU/USD | 38.537 | 0.003564 | -0.34% | 1.30x |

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

- Persisted scans: 6089; predictions: 59036; observations: 3677391.
- Matured sampled outcomes across 1/6/24/48h: 182424; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1320 (sampled only; not a success-rate estimate).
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

**Writer:** 53043187774 · **Generation:** 6089 · **Legacy run:** 53043187774
**Main quote time:** 2026-12-31T21:56:56.126595+00:00 · **Legacy report time:** 2026-12-31T21:57:44.723793+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | HYPE/USD | 70.55 | 109.73 | -0.91% | 8.95x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | PUMP/USD | 0.003723 | 104.59 | -0.54% | 7.16x | STRONG 75/100 | HIGH 67/100 | Watch |
| 3 | STRK/USD | 0.07641 | 88.35 | -0.91% | 3.45x | STRONG 74/100 | HIGH 61/100 | Watch |
| 4 | CC/USD | 0.10151 | 86.96 | -0.03% | 1.40x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 5 | ZEC/USD | 1029.15 | 78.70 | -2.19% | 0.90x | WEAK 44/100 | VERY_HIGH 72/100 | Do nothing |
| 6 | ATOM/USD | 0.9568 | 70.60 | -0.30% | 2.73x | MODERATE 60/100 | VERY_HIGH 72/100 | Watch |
| 7 | QNT/USD | 114.24 | 57.99 | -0.61% | 3.76x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | DGAI/USD | 0.73884 | 56.64 | -0.08% | 0.96x | WEAK 28/100 | VERY_HIGH 74/100 | Do nothing |
| 9 | W/USD | 0.006166 | 50.63 | -1.19% | 6.48x | MODERATE 55/100 | VERY_HIGH 77/100 | Watch |
| 10 | PAXG/USD | 3555.66 | 45.49 | +0.09% | 0.53x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 11 | PENGU/USD | 0.003564 | 39.87 | -0.34% | 1.30x | WEAK 40/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
