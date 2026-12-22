# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-22T14:23:49.683558+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51080436740
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 5d75231ed9bb45f91dbd3412d264725261463b0c (atomic ledger/results publication)
**Ledger generation:** 5028 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 588; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.10244 | 83.781 | 92.097 | +6.28% | -0.59% | 0.46x | 13.7 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 2 | LTC/USD | 42.17 | 72.001 | 56.171 | +1.22% | +0.17% | 2.61x | 2.4 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | STRONG 81/100 | HIGH 55/100 | Watch | WATCH |
| 3 | ONDO/USD | 0.15265 | 69.692 | 73.314 | +3.37% | -0.28% | 0.78x | 10.5 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | XBT/USD | 45283.6 | 66.575 | 59.435 | +0.64% | +0.09% | 1.67x | 0.0 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | MODERATE 68/100 | HIGH 55/100 | Watch | WATCH |
| 5 | TRX/USD | 0.278598 | 65.151 | 49.797 | +0.41% | +0.07% | 6.08x | 0.0 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | DGAI/USD | 0.73034 | 62.808 | 62.662 | +3.67% | -0.07% | 1.05x | 12.7 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | HYPE/USD | 65.54 | 59.737 | 58.214 | +0.57% | +0.64% | 0.83x | 1.5 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |
| 8 | DCR/USD | 7.447 | 57.419 | 42.351 | +2.01% | +0.01% | 4.26x | 5.4 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 9 | CC/USD | 0.08151 | 53.217 | 47.005 | +1.56% | -0.40% | 1.82x | 4.9 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | MODERATE 47/100 | HIGH 61/100 | Watch | WATCH |
| 10 | BCH/USD | 177.39 | 52.127 | 37.127 | +0.53% | +0.00% | 3.39x | 5.6 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | WLD/USD | 0.2442 | 42.387 | 50.365 | +2.13% | -1.26% | 0.83x | 8.2 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 12 | VVV/USD | 29.237 | 40.540 | 50.459 | +0.44% | -0.08% | 0.05x | 5.8 | 2026-12-22T14:23:42.344506+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 92.097 | 0.10244 | -0.59% | 0.46x |
| 2 | ONDO/USD | 73.314 | 0.15265 | -0.28% | 0.78x |
| 3 | DGAI/USD | 62.662 | 0.73034 | -0.07% | 1.05x |
| 4 | XBT/USD | 59.435 | 45283.6 | +0.09% | 1.67x |
| 5 | HYPE/USD | 58.214 | 65.54 | +0.64% | 0.83x |
| 6 | LTC/USD | 56.171 | 42.17 | +0.17% | 2.61x |
| 7 | VVV/USD | 50.459 | 29.237 | -0.08% | 0.05x |
| 8 | WLD/USD | 50.365 | 0.2442 | -1.26% | 0.83x |
| 9 | TRX/USD | 49.797 | 0.278598 | +0.07% | 6.08x |
| 10 | CC/USD | 47.005 | 0.08151 | -0.40% | 1.82x |
| 11 | DCR/USD | 42.351 | 7.447 | +0.01% | 4.26x |
| 12 | BCH/USD | 37.127 | 177.39 | +0.00% | 3.39x |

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

- Persisted scans: 5028; predictions: 48981; observations: 3037494.
- Matured sampled outcomes across 1/6/24/48h: 143322; gap abstentions: 48974. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1000 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 10; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 51080436740 · **Generation:** 5028 · **Legacy run:** 51080436740
**Main quote time:** 2026-12-22T14:23:49.683558+00:00 · **Legacy report time:** 2026-12-22T14:24:38.729983+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.10244 | 83.78 | -0.59% | 0.46x | WEAK 42/100 | VERY_HIGH 82/100 | Watch |
| 2 | LTC/USD ⭐ | 42.17 | 72.00 | +0.17% | 2.61x | STRONG 91/100 | HIGH 55/100 | Watch |
| 3 | ONDO/USD | 0.15265 | 69.69 | -0.28% | 0.78x | WEAK 35/100 | VERY_HIGH 74/100 | Watch |
| 4 | XBT/USD ⭐ | 45283.6 | 66.57 | +0.09% | 1.67x | STRONG 78/100 | HIGH 55/100 | Watch |
| 5 | TRX/USD | 0.278598 | 65.15 | +0.07% | 6.08x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | DGAI/USD | 0.73034 | 62.81 | -0.07% | 1.05x | WEAK 36/100 | VERY_HIGH 74/100 | Watch |
| 7 | HYPE/USD | 65.54 | 59.74 | +0.64% | 0.83x | MODERATE 60/100 | HIGH 62/100 | Watch |
| 8 | DCR/USD | 7.447 | 57.42 | +0.01% | 4.26x | STRONG 74/100 | HIGH 67/100 | Watch |
| 9 | CC/USD | 0.08151 | 53.22 | -0.40% | 1.82x | MODERATE 47/100 | HIGH 61/100 | Watch |
| 10 | BCH/USD | 177.39 | 52.13 | +0.00% | 3.39x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | WLD/USD | 0.2442 | 42.39 | -1.26% | 0.83x | WEAK 26/100 | VERY_HIGH 72/100 | Do nothing |
| 12 | VVV/USD | 29.237 | 40.54 | -0.08% | 0.05x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | GEN/USD | 0.03164 | 76.24 | +5.29% | 1.15x | 9901 | MODERATE 58/100 | EXTREME 94/100 | Do nothing |
| 2 | LTC/USD ⭐ | 42.16 | 64.86 | +0.17% | 2.61x | 12032 | STRONG 87/100 | HIGH 55/100 | Watch |
| 3 | XBT/USD ⭐ | 45276.3 | 62.33 | +0.09% | 1.67x | 158238 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** LTC/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
