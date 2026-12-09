# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T04:14:20.509108+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48226331873
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f8a57dda5758820ce6d5bcd6e133b63bbd42a5e2 (atomic ledger/results publication)
**Ledger generation:** 3495 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FIGHT/USD | 0.02594 | 82.071 | 69.638 | +9.59% | +4.15% | 0.17x | 15.5 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 66/100 | EXTREME 91/100 | Do nothing | WATCH |
| 2 | APE/USD | 0.04329 | 77.589 | 67.837 | +7.50% | +2.22% | 0.87x | 20.8 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | PAXG/USD | 3761.3 | 57.922 | 42.130 | +0.86% | +0.16% | 3.00x | 1.8 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 47441.5 | 54.351 | 57.176 | +0.31% | +0.34% | 0.55x | 0.0 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XLM/USD | 0.121706 | 51.326 | 47.585 | +0.36% | -0.37% | 1.56x | 3.0 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 6 | AZTEC/USD | 0.008826 | 50.395 | 48.830 | +3.20% | +0.73% | 0.79x | 9.1 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 7 | MON/USD | 0.00758 | 43.944 | 29.608 | +0.26% | -0.13% | 2.66x | 13.2 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 8 | PONS/USD | 0.1104 | 40.884 | 41.517 | +2.13% | -0.09% | 0.98x | 9.1 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 9 | CAP/USD | 0.084897 | 37.147 | 40.561 | +1.82% | +0.21% | 0.55x | 6.1 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 10 | XAUT/USD | 3763.1 | 30.363 | 37.727 | +0.86% | +0.11% | 0.21x | 0.3 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 11 | W/USD | 0.0071 | 24.057 | 27.314 | +0.80% | -0.59% | 0.97x | 18.3 | 2026-12-09T04:14:13.809314+00:00 | Not calibrated | WEAK 12/100 | EXTREME 86/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | FIGHT/USD | 69.638 | 0.02594 | +4.15% | 0.17x |
| 2 | APE/USD | 67.837 | 0.04329 | +2.22% | 0.87x |
| 3 | XBT/USD | 57.176 | 47441.5 | +0.34% | 0.55x |
| 4 | AZTEC/USD | 48.830 | 0.008826 | +0.73% | 0.79x |
| 5 | XLM/USD | 47.585 | 0.121706 | -0.37% | 1.56x |
| 6 | PAXG/USD | 42.130 | 3761.3 | +0.16% | 3.00x |
| 7 | PONS/USD | 41.517 | 0.1104 | -0.09% | 0.98x |
| 8 | CAP/USD | 40.561 | 0.084897 | +0.21% | 0.55x |
| 9 | XAUT/USD | 37.727 | 3763.1 | +0.11% | 0.21x |
| 10 | MON/USD | 29.608 | 0.00758 | -0.13% | 2.66x |
| 11 | W/USD | 27.314 | 0.0071 | -0.59% | 0.97x |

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

- Persisted scans: 3495; predictions: 32762; observations: 2118707.
- Matured sampled outcomes across 1/6/24/48h: 92661; gap abstentions: 35401. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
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

**Writer:** 48226331873 · **Generation:** 3495 · **Legacy run:** 48226331873
**Main quote time:** 2026-12-09T04:14:20.509108+00:00 · **Legacy report time:** 2026-12-09T04:14:55.674848+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FIGHT/USD | 0.02594 | 82.07 | +4.15% | 0.17x | MODERATE 66/100 | EXTREME 91/100 | Do nothing |
| 2 | APE/USD | 0.04329 | 77.59 | +2.22% | 0.87x | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 3 | PAXG/USD ⭐ | 3761.3 | 57.92 | +0.16% | 3.00x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 47441.5 | 54.35 | +0.34% | 0.55x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 5 | XLM/USD | 0.121706 | 51.33 | -0.37% | 1.56x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 6 | AZTEC/USD | 0.008826 | 50.40 | +0.73% | 0.79x | MODERATE 55/100 | VERY_HIGH 74/100 | Watch |
| 7 | MON/USD | 0.00758 | 43.94 | -0.13% | 2.66x | MODERATE 47/100 | VERY_HIGH 72/100 | Watch |
| 8 | PONS/USD | 0.1104 | 40.88 | -0.09% | 0.98x | WEAK 25/100 | VERY_HIGH 80/100 | Do nothing |
| 9 | CAP/USD | 0.084897 | 37.15 | +0.21% | 0.55x | MODERATE 49/100 | VERY_HIGH 82/100 | Watch |
| 10 | XAUT/USD | 3763.1 | 30.36 | +0.11% | 0.21x | WEAK 35/100 | VERY_HIGH 75/100 | Watch |
| 11 | W/USD | 0.0071 | 24.06 | -0.59% | 0.97x | WEAK 12/100 | EXTREME 86/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PAXG/USD ⭐ | 3761.3 | 57.66 | +0.16% | 3.00x | 4069 | STRONG 84/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PAXG/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
