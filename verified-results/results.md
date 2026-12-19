# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T11:19:50.181312+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50480072506
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6f3a5dc58f381098cec2f02b8fa9f459db3fcdc1 (atomic ledger/results publication)
**Ledger generation:** 4675 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 622; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 604; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 180.0015 | 98.318 | 96.697 | +9.61% | +0.24% | 1.04x | 6.6 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | STRONG 84/100 | HIGH 62/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03947 | 95.674 | 93.456 | +10.01% | -0.38% | 1.41x | 5.1 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 47137.3 | 88.963 | 77.003 | +3.14% | -0.02% | 2.20x | 0.0 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | STRONG 74/100 | HIGH 61/100 | Watch | WATCH |
| 4 | WLD/USD | 0.2568 | 87.445 | 81.656 | +9.46% | +0.16% | 1.50x | 7.8 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 5 | SOL/USD | 59.92 | 85.022 | 81.224 | +3.87% | -0.23% | 1.50x | 1.7 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XDG/USD | 0.050391 | 83.575 | 84.524 | +5.22% | -0.08% | 0.94x | 0.6 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | MODERATE 47/100 | HIGH 68/100 | Watch | WATCH |
| 7 | PEPE/USD | 4.191e-06 | 82.180 | 90.916 | +5.86% | -1.00% | 0.62x | 4.8 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | UNI/USD | 4.4846 | 80.898 | 65.451 | +3.10% | +0.09% | 2.75x | 0.9 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XRP/USD | 0.79763 | 74.932 | 80.008 | +3.58% | +0.03% | 0.48x | 0.1 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SUI/USD | 0.6164 | 74.931 | 83.957 | +4.37% | -0.13% | 0.16x | 3.2 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | LTC/USD | 43.31 | 74.603 | 79.480 | +3.66% | -0.30% | 0.66x | 2.3 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | ETH/USD | 1566.43 | 73.310 | 78.922 | +3.42% | -0.15% | 0.52x | 0.1 | 2026-12-19T11:19:41.799455+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.697 | 180.0015 | +0.24% | 1.04x |
| 2 | NIGHT/USD | 93.456 | 0.03947 | -0.38% | 1.41x |
| 3 | PEPE/USD | 90.916 | 4.191e-06 | -1.00% | 0.62x |
| 4 | XDG/USD | 84.524 | 0.050391 | -0.08% | 0.94x |
| 5 | SUI/USD | 83.957 | 0.6164 | -0.13% | 0.16x |
| 6 | WLD/USD | 81.656 | 0.2568 | +0.16% | 1.50x |
| 7 | SOL/USD | 81.224 | 59.92 | -0.23% | 1.50x |
| 8 | XRP/USD | 80.008 | 0.79763 | +0.03% | 0.48x |
| 9 | LTC/USD | 79.480 | 43.31 | -0.30% | 0.66x |
| 10 | ETH/USD | 78.922 | 1566.43 | -0.15% | 0.52x |
| 11 | XBT/USD | 77.003 | 47137.3 | -0.02% | 2.20x |
| 12 | UNI/USD | 65.451 | 4.4846 | +0.09% | 2.75x |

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

- Persisted scans: 4675; predictions: 45964; observations: 2825088.
- Matured sampled outcomes across 1/6/24/48h: 135910; gap abstentions: 44095. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50480072506 · **Generation:** 4675 · **Legacy run:** 50480072506
**Main quote time:** 2026-12-19T11:19:50.181312+00:00 · **Legacy report time:** 2026-12-19T11:20:27.986894+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD ⭐ | 180.0015 | 98.32 | +0.24% | 1.04x | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | NIGHT/USD | 0.03947 | 95.67 | -0.38% | 1.41x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD ⭐ | 47137.3 | 88.96 | -0.02% | 2.20x | STRONG 84/100 | HIGH 61/100 | Watch |
| 4 | WLD/USD | 0.2568 | 87.45 | +0.16% | 1.50x | STRONG 79/100 | HIGH 55/100 | Watch |
| 5 | SOL/USD | 59.92 | 85.02 | -0.23% | 1.50x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | XDG/USD | 0.050391 | 83.57 | -0.08% | 0.94x | MODERATE 47/100 | HIGH 68/100 | Watch |
| 7 | PEPE/USD | 4.191e-06 | 82.18 | -1.00% | 0.62x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | UNI/USD | 4.4846 | 80.90 | +0.09% | 2.75x | STRONG 85/100 | HIGH 55/100 | Watch |
| 9 | XRP/USD | 0.79763 | 74.93 | +0.03% | 0.48x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |
| 10 | SUI/USD | 0.6164 | 74.93 | -0.13% | 0.16x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | LTC/USD | 43.31 | 74.60 | -0.30% | 0.66x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 12 | ETH/USD | 1566.43 | 73.31 | -0.15% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 47127 | 95.38 | +0.09% | 2.42x | 172763 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | TAO/USD ⭐ | 180.0714 | 94.09 | +0.69% | 2.48x | 13360 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** TAO/USD, XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
