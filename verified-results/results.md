# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T19:06:18.510677+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47556932740
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 80520793e4410c9267c34835782231fe035772d6 (atomic ledger/results publication)
**Ledger generation:** 3157 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 23.769 | 96.238 | 94.531 | +9.95% | +0.32% | 1.01x | 10.9 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PEPE/USD | 2.954e-06 | 94.328 | 93.466 | +6.22% | -0.17% | 1.17x | 10.2 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | TRUMP/USD | 0.7478 | 85.144 | 74.807 | +8.50% | +1.43% | 1.32x | 13.4 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | STRONG 83/100 | HIGH 66/100 | Watch | WATCH |
| 4 | ASTER/USD | 0.37783 | 81.276 | 79.680 | +10.98% | -0.25% | 1.28x | 13.0 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 46/100 | HIGH 67/100 | Watch | WATCH |
| 5 | SKY/USD | 0.04246 | 78.764 | 73.893 | +6.15% | +0.52% | 1.23x | 9.4 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | STRONG 74/100 | HIGH 67/100 | Watch | WATCH |
| 6 | TON/USD | 0.768 | 76.756 | 72.359 | +11.79% | -0.13% | 1.50x | 26.0 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | XLM/USD | 0.108235 | 75.425 | 81.942 | +4.33% | +0.10% | 0.30x | 6.7 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.04583 | 73.632 | 79.416 | +4.11% | +0.44% | 0.20x | 8.7 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | CT/USD | 0.137 | 62.784 | 62.398 | +10.39% | +0.22% | 0.93x | 29.3 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 10 | PIEVERSE/USD | 2.9306 | 59.426 | 60.995 | +5.79% | -0.78% | 1.23x | 24.5 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | WEAK 30/100 | EXTREME 85/100 | Do nothing | WATCH |
| 11 | ENA/USD | 0.0875 | 54.704 | 64.133 | +2.94% | -0.34% | 0.23x | 22.9 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | WEAK 22/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | CC/USD | 0.06534 | 50.463 | 54.172 | +1.22% | +0.46% | 0.40x | 9.2 | 2026-12-05T19:06:10.135156+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 94.531 | 23.769 | +0.32% | 1.01x |
| 2 | PEPE/USD | 93.466 | 2.954e-06 | -0.17% | 1.17x |
| 3 | XLM/USD | 81.942 | 0.108235 | +0.10% | 0.30x |
| 4 | ASTER/USD | 79.680 | 0.37783 | -0.25% | 1.28x |
| 5 | HBAR/USD | 79.416 | 0.04583 | +0.44% | 0.20x |
| 6 | TRUMP/USD | 74.807 | 0.7478 | +1.43% | 1.32x |
| 7 | SKY/USD | 73.893 | 0.04246 | +0.52% | 1.23x |
| 8 | TON/USD | 72.359 | 0.768 | -0.13% | 1.50x |
| 9 | ENA/USD | 64.133 | 0.0875 | -0.34% | 0.23x |
| 10 | CT/USD | 62.398 | 0.137 | +0.22% | 0.93x |
| 11 | PIEVERSE/USD | 60.995 | 2.9306 | -0.78% | 1.23x |
| 12 | CC/USD | 54.172 | 0.06534 | +0.46% | 0.40x |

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

- Persisted scans: 3157; predictions: 28849; observations: 1914645.
- Matured sampled outcomes across 1/6/24/48h: 80123; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 428 (sampled only; not a success-rate estimate).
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

**Writer:** 47556932740 · **Generation:** 3157 · **Legacy run:** 47556932740
**Main quote time:** 2026-12-05T19:06:18.510677+00:00 · **Legacy report time:** 2026-12-05T19:06:45.864550+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.769 | 96.24 | +0.32% | 1.01x | STRONG 88/100 | HIGH 68/100 | Watch |
| 2 | PEPE/USD | 2.954e-06 | 94.33 | -0.17% | 1.17x | MODERATE 52/100 | VERY_HIGH 74/100 | Watch |
| 3 | TRUMP/USD ⭐ | 0.7478 | 85.14 | +1.43% | 1.32x | STRONG 93/100 | HIGH 66/100 | Watch |
| 4 | ASTER/USD | 0.37783 | 81.28 | -0.25% | 1.28x | MODERATE 46/100 | HIGH 67/100 | Watch |
| 5 | SKY/USD ⭐ | 0.04246 | 78.76 | +0.52% | 1.23x | STRONG 84/100 | HIGH 67/100 | Watch |
| 6 | TON/USD | 0.768 | 76.76 | -0.13% | 1.50x | MODERATE 48/100 | VERY_HIGH 73/100 | Watch |
| 7 | XLM/USD | 0.108235 | 75.42 | +0.10% | 0.30x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | HBAR/USD | 0.04583 | 73.63 | +0.44% | 0.20x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 9 | CT/USD | 0.137 | 62.78 | +0.22% | 0.93x | MODERATE 51/100 | VERY_HIGH 79/100 | Watch |
| 10 | PIEVERSE/USD | 2.9306 | 59.43 | -0.78% | 1.23x | WEAK 30/100 | EXTREME 85/100 | Do nothing |
| 11 | ENA/USD | 0.0875 | 54.70 | -0.34% | 0.23x | WEAK 22/100 | EXTREME 88/100 | Do nothing |
| 12 | CC/USD | 0.06534 | 50.46 | +0.46% | 0.40x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 23.772 | 86.00 | +0.32% | 1.01x | 20902 | STRONG 88/100 | HIGH 62/100 | Watch |
| 2 | TRUMP/USD ⭐ | 0.7453 | 79.44 | +1.43% | 1.32x | 5013 | STRONG 95/100 | HIGH 60/100 | Watch |
| 3 | SKY/USD ⭐ | 0.04243 | 75.80 | +0.52% | 1.23x | 6418 | STRONG 78/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** VVV/USD, TRUMP/USD, SKY/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
