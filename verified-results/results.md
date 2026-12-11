# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-11T11:05:42.205669+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48768790113
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa333e23b6d08a4cf088cf734fb00fb20b97a756 (atomic ledger/results publication)
**Ledger generation:** 3786 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SENT/USD | 0.02489 | 81.706 | 72.908 | +7.24% | +0.02% | 1.87x | 6.4 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | STRONG 76/100 | HIGH 67/100 | Watch | WATCH |
| 2 | TRUST/USD | 0.08303 | 77.487 | 75.701 | +10.96% | +1.34% | 0.51x | 12.0 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SUI/USD | 0.5771 | 76.802 | 61.738 | +1.21% | +0.14% | 2.44x | 3.5 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | STRONG 83/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XLM/USD | 0.121299 | 75.651 | 75.584 | +3.42% | +0.80% | 0.61x | 5.7 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.09911 | 69.702 | 69.448 | +2.64% | +0.22% | 0.91x | 8.1 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 6 | AKE/USD | 0.00057798 | 68.304 | 63.111 | +8.54% | +0.32% | 1.36x | 27.3 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 69/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1161 | 62.052 | 63.981 | +9.94% | +0.69% | 0.46x | 25.9 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 8 | LTC/USD | 36.82 | 61.554 | 67.630 | +2.19% | -0.59% | 0.69x | 5.4 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | CAP/USD | 0.104985 | 61.524 | 59.656 | +4.66% | +0.71% | 0.83x | 25.7 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 10 | ETH/USD | 1461.06 | 54.841 | 61.162 | +0.89% | +0.04% | 0.35x | 0.1 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | GBP/USD | 1.29573 | 52.393 | 57.726 | +0.41% | +0.02% | 0.46x | 0.3 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0474527 | 50.886 | 58.675 | +1.19% | -0.09% | 0.27x | 0.2 | 2026-12-11T11:05:33.715391+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 75.701 | 0.08303 | +1.34% | 0.51x |
| 2 | XLM/USD | 75.584 | 0.121299 | +0.80% | 0.61x |
| 3 | SENT/USD | 72.908 | 0.02489 | +0.02% | 1.87x |
| 4 | ALGO/USD | 69.448 | 0.09911 | +0.22% | 0.91x |
| 5 | LTC/USD | 67.630 | 36.82 | -0.59% | 0.69x |
| 6 | PONS/USD | 63.981 | 0.1161 | +0.69% | 0.46x |
| 7 | AKE/USD | 63.111 | 0.00057798 | +0.32% | 1.36x |
| 8 | SUI/USD | 61.738 | 0.5771 | +0.14% | 2.44x |
| 9 | ETH/USD | 61.162 | 1461.06 | +0.04% | 0.35x |
| 10 | CAP/USD | 59.656 | 0.104985 | +0.71% | 0.83x |
| 11 | XDG/USD | 58.675 | 0.0474527 | -0.09% | 0.27x |
| 12 | GBP/USD | 57.726 | 1.29573 | +0.02% | 0.46x |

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

- Persisted scans: 3786; predictions: 35683; observations: 2291799.
- Matured sampled outcomes across 1/6/24/48h: 101870; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 699 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48768790113 · **Generation:** 3786 · **Legacy run:** 48768790113
**Main quote time:** 2026-12-11T11:05:42.205669+00:00 · **Legacy report time:** 2026-12-11T11:06:25.030164+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SENT/USD | 0.02489 | 81.71 | +0.02% | 1.87x | STRONG 76/100 | HIGH 67/100 | Watch |
| 2 | TRUST/USD | 0.08303 | 77.49 | +1.34% | 0.51x | MODERATE 64/100 | VERY_HIGH 76/100 | Watch |
| 3 | SUI/USD ⭐ | 0.5771 | 76.80 | +0.14% | 2.44x | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | XLM/USD | 0.121299 | 75.65 | +0.80% | 0.61x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 5 | ALGO/USD | 0.09911 | 69.70 | +0.22% | 0.91x | MODERATE 65/100 | HIGH 62/100 | Watch |
| 6 | AKE/USD ⭐ | 0.00057798 | 68.30 | +0.32% | 1.36x | STRONG 79/100 | VERY_HIGH 72/100 | Watch |
| 7 | PONS/USD | 0.1161 | 62.05 | +0.69% | 0.46x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 8 | LTC/USD | 36.82 | 61.55 | -0.59% | 0.69x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |
| 9 | CAP/USD | 0.104985 | 61.52 | +0.71% | 0.83x | MODERATE 51/100 | VERY_HIGH 74/100 | Watch |
| 10 | ETH/USD | 1461.06 | 54.84 | +0.04% | 0.35x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 11 | GBP/USD | 1.29573 | 52.39 | +0.02% | 0.46x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0474527 | 50.89 | -0.09% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD ⭐ | 0.00058045 | 73.46 | +0.32% | 1.36x | 4095 | STRONG 82/100 | VERY_HIGH 72/100 | Watch |
| 2 | SUI/USD ⭐ | 0.577 | 65.54 | +0.14% | 2.44x | 5183 | STRONG 88/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SUI/USD, AKE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
