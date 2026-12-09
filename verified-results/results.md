# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T08:06:42.004228+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48256721047
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 527ee31be5ce2dab21e53a0cf5cd5253763d2c71 (atomic ledger/results publication)
**Ledger generation:** 3519 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 619; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 601; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ICNT/USD | 0.302 | 72.730 | 60.336 | +8.05% | +3.93% | 0.27x | 33.2 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | MODERATE 56/100 | EXTREME 97/100 | Do nothing | WATCH |
| 2 | PONS/USD | 0.1191 | 67.931 | 72.055 | +10.18% | +0.42% | 0.38x | 8.4 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | MODERATE 64/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.48 | 63.709 | 67.034 | +1.96% | -0.79% | 1.06x | 3.3 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SYRUP/USD | 0.07963 | 62.330 | 64.268 | +6.20% | -0.62% | 1.12x | 21.4 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 31/100 | EXTREME 92/100 | Do nothing | WATCH |
| 5 | XBT/USD | 48191.2 | 60.243 | 68.272 | +1.90% | -0.06% | 0.23x | 0.0 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | APE/USD | 0.04242 | 54.344 | 49.831 | +5.34% | +0.07% | 1.42x | 40.1 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79591 | 52.611 | 61.507 | +0.94% | -0.20% | 0.21x | 0.1 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | ETH/USD | 1433.96 | 48.978 | 57.700 | +0.39% | -0.17% | 0.22x | 0.1 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | SOL/USD | 60.07 | 48.517 | 58.742 | +0.65% | -0.23% | 0.09x | 1.7 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | ADA/USD | 0.128017 | 44.688 | 52.953 | +0.39% | -0.20% | 0.28x | 3.7 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | BNB/USD | 449.26 | 31.470 | 40.527 | +0.74% | -0.11% | 0.15x | 2.2 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | INJ/USD | 5.13 | 31.169 | 40.158 | +1.26% | -0.31% | 0.26x | 11.7 | 2026-12-09T08:06:33.714225+00:00 | Not calibrated | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PONS/USD | 72.055 | 0.1191 | +0.42% | 0.38x |
| 2 | XBT/USD | 68.272 | 48191.2 | -0.06% | 0.23x |
| 3 | HYPE/USD | 67.034 | 60.48 | -0.79% | 1.06x |
| 4 | SYRUP/USD | 64.268 | 0.07963 | -0.62% | 1.12x |
| 5 | XRP/USD | 61.507 | 0.79591 | -0.20% | 0.21x |
| 6 | ICNT/USD | 60.336 | 0.302 | +3.93% | 0.27x |
| 7 | SOL/USD | 58.742 | 60.07 | -0.23% | 0.09x |
| 8 | ETH/USD | 57.700 | 1433.96 | -0.17% | 0.22x |
| 9 | ADA/USD | 52.953 | 0.128017 | -0.20% | 0.28x |
| 10 | APE/USD | 49.831 | 0.04242 | +0.07% | 1.42x |
| 11 | BNB/USD | 40.527 | 449.26 | -0.11% | 0.15x |
| 12 | INJ/USD | 40.158 | 5.13 | -0.31% | 0.26x |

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

- Persisted scans: 3519; predictions: 32956; observations: 2133006.
- Matured sampled outcomes across 1/6/24/48h: 93087; gap abstentions: 35677. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 631 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48256721047 · **Generation:** 3519 · **Legacy run:** 48256721047
**Main quote time:** 2026-12-09T08:06:42.004228+00:00 · **Legacy report time:** 2026-12-09T08:07:17.007647+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ICNT/USD | 0.302 | 72.73 | +3.93% | 0.27x | MODERATE 56/100 | EXTREME 97/100 | Do nothing |
| 2 | PONS/USD | 0.1191 | 67.93 | +0.42% | 0.38x | MODERATE 64/100 | VERY_HIGH 82/100 | Watch |
| 3 | HYPE/USD | 60.48 | 63.71 | -0.79% | 1.06x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | SYRUP/USD | 0.07963 | 62.33 | -0.62% | 1.12x | WEAK 31/100 | EXTREME 92/100 | Do nothing |
| 5 | XBT/USD | 48191.2 | 60.24 | -0.06% | 0.23x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 6 | APE/USD ⭐ | 0.04242 | 54.34 | +0.07% | 1.42x | MODERATE 57/100 | VERY_HIGH 82/100 | Watch |
| 7 | XRP/USD | 0.79591 | 52.61 | -0.20% | 0.21x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | ETH/USD | 1433.96 | 48.98 | -0.17% | 0.22x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | SOL/USD | 60.07 | 48.52 | -0.23% | 0.09x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | ADA/USD | 0.128017 | 44.69 | -0.20% | 0.28x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | BNB/USD | 449.26 | 31.47 | -0.11% | 0.15x | WEAK 21/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | INJ/USD | 5.13 | 31.17 | -0.31% | 0.26x | WEAK 16/100 | VERY_HIGH 82/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD ⭐ | 0.04242 | 73.39 | +0.07% | 1.42x | 6783 | STRONG 72/100 | VERY_HIGH 72/100 | Watch |

**Same-run overlap:** APE/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
