# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T13:35:30.557781+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48792529575
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1a8d08f1e0a5c3bbb82f061e622af55ae2cf6805 (atomic ledger/results publication)
**Ledger generation:** 3797 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 11s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.024943 | 82.148 | 71.848 | +7.47% | +0.12% | 1.97x | 8.0 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 2 | CAP/USD | 0.108921 | 78.348 | 67.159 | +8.59% | +1.46% | 1.39x | 33.9 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 3 | LTC/USD | 37.18 | 73.682 | 75.999 | +3.19% | -0.24% | 0.89x | 2.7 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | GBP/USD | 1.29496 | 67.714 | 57.193 | +0.35% | -0.02% | 2.06x | 0.5 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | XLM/USD | 0.119231 | 66.335 | 59.816 | +1.65% | -0.40% | 1.85x | 3.9 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 6 | GRASS/USD | 0.3242 | 66.017 | 77.530 | +6.68% | -1.82% | 0.76x | 15.5 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 7 | AKE/USD | 0.0005951 | 64.697 | 58.184 | +11.75% | +0.29% | 1.51x | 37.5 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | SUI/USD | 0.5729 | 62.081 | 56.493 | +0.47% | -0.64% | 1.88x | 3.5 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 9 | ADA/USD | 0.124725 | 53.549 | 40.149 | +0.36% | -0.32% | 7.92x | 7.8 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 10 | TRUST/USD | 0.08033 | 53.549 | 71.928 | +7.35% | -1.74% | 0.03x | 23.6 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | WEAK 22/100 | EXTREME 92/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0962 | 51.340 | 60.844 | +3.55% | -0.21% | 0.15x | 10.4 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 12 | AUD/USD | 0.65288 | 44.780 | 39.649 | +0.59% | -0.02% | 1.52x | 2.3 | 2026-12-11T13:35:19.379330+00:00 | Not calibrated | WEAK 42/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | GRASS/USD | 77.530 | 0.3242 | -1.82% | 0.76x |
| 2 | LTC/USD | 75.999 | 37.18 | -0.24% | 0.89x |
| 3 | TRUST/USD | 71.928 | 0.08033 | -1.74% | 0.03x |
| 4 | SENT/USD | 71.848 | 0.024943 | +0.12% | 1.97x |
| 5 | CAP/USD | 67.159 | 0.108921 | +1.46% | 1.39x |
| 6 | ENA/USD | 60.844 | 0.0962 | -0.21% | 0.15x |
| 7 | XLM/USD | 59.816 | 0.119231 | -0.40% | 1.85x |
| 8 | AKE/USD | 58.184 | 0.0005951 | +0.29% | 1.51x |
| 9 | GBP/USD | 57.193 | 1.29496 | -0.02% | 2.06x |
| 10 | SUI/USD | 56.493 | 0.5729 | -0.64% | 1.88x |
| 11 | ADA/USD | 40.149 | 0.124725 | -0.32% | 7.92x |
| 12 | AUD/USD | 39.649 | 0.65288 | -0.02% | 1.52x |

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

- Persisted scans: 3797; predictions: 35815; observations: 2298356.
- Matured sampled outcomes across 1/6/24/48h: 102417; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 703 (sampled only; not a success-rate estimate).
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

**Writer:** 48792529575 · **Generation:** 3797 · **Legacy run:** 48792529575
**Main quote time:** 2026-12-11T13:35:30.557781+00:00 · **Legacy report time:** 2026-12-11T13:36:21.053189+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD ⭐ | 0.024943 | 82.15 | +0.12% | 1.97x | STRONG 86/100 | HIGH 67/100 | Watch |
| 2 | CAP/USD ⭐ | 0.108921 | 78.35 | +1.46% | 1.39x | STRONG 84/100 | HIGH 67/100 | Watch |
| 3 | LTC/USD | 37.18 | 73.68 | -0.24% | 0.89x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | GBP/USD | 1.29496 | 67.71 | -0.02% | 2.06x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | XLM/USD | 0.119231 | 66.34 | -0.40% | 1.85x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 6 | GRASS/USD | 0.3242 | 66.02 | -1.82% | 0.76x | WEAK 33/100 | VERY_HIGH 78/100 | Do nothing |
| 7 | AKE/USD ⭐ | 0.0005951 | 64.70 | +0.29% | 1.51x | STRONG 72/100 | VERY_HIGH 72/100 | Watch |
| 8 | SUI/USD | 0.5729 | 62.08 | -0.64% | 1.88x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 9 | ADA/USD | 0.124725 | 53.55 | -0.32% | 7.92x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 10 | TRUST/USD | 0.08033 | 53.55 | -1.74% | 0.03x | WEAK 22/100 | EXTREME 92/100 | Do nothing |
| 11 | ENA/USD | 0.0962 | 51.34 | -0.21% | 0.15x | WEAK 26/100 | VERY_HIGH 82/100 | Do nothing |
| 12 | AUD/USD | 0.65288 | 44.78 | -0.02% | 1.52x | WEAK 42/100 | HIGH 66/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.108467 | 84.30 | +1.46% | 1.39x | 8153 | STRONG 97/100 | HIGH 55/100 | Watch |
| 2 | SENT/USD ⭐ | 0.025008 | 77.77 | +0.12% | 1.97x | 4163 | STRONG 84/100 | HIGH 67/100 | Watch |
| 3 | AKE/USD ⭐ | 0.00059585 | 74.05 | +0.29% | 1.51x | 4400 | STRONG 77/100 | VERY_HIGH 82/100 | Watch |

**Same-run overlap:** SENT/USD, CAP/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
