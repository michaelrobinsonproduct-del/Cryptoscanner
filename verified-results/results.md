# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-23T16:10:36.677055+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51376748422
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b419d8ceea0ec1d3497fd0025c24a3c08e248c49 (atomic ledger/results publication)
**Ledger generation:** 5172 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 601; OHLC screened: 18.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00841 | 75.384 | 66.567 | +5.26% | +0.00% | 1.88x | 23.8 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 2 | RIVER/USD | 1.2296 | 66.135 | 65.971 | +10.28% | -0.33% | 1.18x | 22.7 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | WEAK 33/100 | EXTREME 85/100 | Do nothing | WATCH |
| 3 | JTO/USD | 0.15425 | 57.977 | 51.793 | +4.69% | -1.76% | 3.23x | 26.0 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 4 | ENA/USD | 0.1231 | 47.082 | 40.902 | +1.23% | +1.32% | 0.96x | 24.4 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | WLFI/USD | 0.00661 | 43.682 | 45.112 | +2.80% | +0.46% | 0.63x | 15.1 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 6 | WLD/USD | 0.2533 | 38.568 | 43.395 | +1.69% | +0.36% | 0.34x | 7.9 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 7 | XTEN/USD | 0.1679 | 10.906 | 19.902 | +0.54% | +0.18% | 0.01x | 29.9 | 2026-12-23T16:10:30.576995+00:00 | Not calibrated | WEAK 15/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 66.567 | 0.00841 | +0.00% | 1.88x |
| 2 | RIVER/USD | 65.971 | 1.2296 | -0.33% | 1.18x |
| 3 | JTO/USD | 51.793 | 0.15425 | -1.76% | 3.23x |
| 4 | WLFI/USD | 45.112 | 0.00661 | +0.46% | 0.63x |
| 5 | WLD/USD | 43.395 | 0.2533 | +0.36% | 0.34x |
| 6 | ENA/USD | 40.902 | 0.1231 | +1.32% | 0.96x |
| 7 | XTEN/USD | 19.902 | 0.1679 | +0.18% | 0.01x |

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

- Persisted scans: 5172; predictions: 49974; observations: 3123624.
- Matured sampled outcomes across 1/6/24/48h: 147265; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1063 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51376748422 · **Generation:** 5172 · **Legacy run:** 51376748422
**Main quote time:** 2026-12-23T16:10:36.677055+00:00 · **Legacy report time:** 2026-12-23T16:11:27.671618+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00841 | 75.38 | +0.00% | 1.88x | MODERATE 63/100 | HIGH 67/100 | Watch |
| 2 | RIVER/USD | 1.2296 | 66.13 | -0.33% | 1.18x | WEAK 33/100 | EXTREME 85/100 | Do nothing |
| 3 | JTO/USD | 0.15425 | 57.98 | -1.76% | 3.23x | MODERATE 49/100 | VERY_HIGH 82/100 | Do nothing |
| 4 | ENA/USD | 0.1231 | 47.08 | +1.32% | 0.96x | WEAK 44/100 | VERY_HIGH 74/100 | Watch |
| 5 | WLFI/USD | 0.00661 | 43.68 | +0.46% | 0.63x | MODERATE 47/100 | VERY_HIGH 81/100 | Watch |
| 6 | WLD/USD | 0.2533 | 38.57 | +0.36% | 0.34x | MODERATE 49/100 | VERY_HIGH 75/100 | Watch |
| 7 | XTEN/USD | 0.1679 | 10.91 | +0.18% | 0.01x | WEAK 15/100 | EXTREME 94/100 | Do nothing |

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
