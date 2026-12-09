# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-09T19:29:59.658028+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48385533425
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** da30b1f9fc35799123cd3e961c987a4bdb065b2a (atomic ledger/results publication)
**Ledger generation:** 3580 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49556.9 | 99.101 | 87.911 | +4.79% | -0.76% | 6.68x | 1.2 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | HYPE/USD | 61.72 | 90.875 | 81.702 | +4.05% | -1.17% | 3.07x | 3.2 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 75/100 | HIGH 65/100 | Watch | WATCH |
| 3 | ETH/USD | 1474.2 | 86.872 | 76.030 | +3.21% | -0.83% | 4.94x | 2.8 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.0784 | 83.791 | 77.597 | +11.44% | +0.83% | 1.20x | 26.9 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | CAP/USD | 0.092794 | 81.336 | 78.627 | +11.29% | +1.06% | 0.74x | 6.1 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SOL/USD | 61.04 | 79.199 | 69.314 | +2.28% | -1.02% | 5.99x | 3.3 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 70/100 | HIGH 65/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79723 | 75.091 | 62.678 | +1.11% | -0.52% | 8.33x | 0.1 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ADA/USD | 0.128964 | 73.140 | 60.004 | +1.13% | -0.37% | 2.91x | 5.8 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.398 | 71.517 | 49.339 | +2.85% | +1.44% | 11.46x | 5.0 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 91/100 | HIGH 60/100 | Consider small entry | WATCH |
| 10 | XMR/USD | 348.73 | 68.459 | 57.655 | +0.55% | +0.38% | 1.89x | 0.3 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 11 | VVV/USD | 23.491 | 65.237 | 55.840 | +2.15% | -1.12% | 6.51x | 8.5 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | MODERATE 63/100 | HIGH 65/100 | Watch | WATCH |
| 12 | LINK/USD | 7.29211 | 65.159 | 53.712 | +0.36% | -0.71% | 3.05x | 7.6 | 2026-12-09T19:29:51.422250+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 87.911 | 49556.9 | -0.76% | 6.68x |
| 2 | HYPE/USD | 81.702 | 61.72 | -1.17% | 3.07x |
| 3 | CAP/USD | 78.627 | 0.092794 | +1.06% | 0.74x |
| 4 | TRUST/USD | 77.597 | 0.0784 | +0.83% | 1.20x |
| 5 | ETH/USD | 76.030 | 1474.2 | -0.83% | 4.94x |
| 6 | SOL/USD | 69.314 | 61.04 | -1.02% | 5.99x |
| 7 | XRP/USD | 62.678 | 0.79723 | -0.52% | 8.33x |
| 8 | ADA/USD | 60.004 | 0.128964 | -0.37% | 2.91x |
| 9 | XMR/USD | 57.655 | 348.73 | +0.38% | 1.89x |
| 10 | VVV/USD | 55.840 | 23.491 | -1.12% | 6.51x |
| 11 | LINK/USD | 53.712 | 7.29211 | -0.71% | 3.05x |
| 12 | PEARL/USD | 49.339 | 1.398 | +1.44% | 11.46x |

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

- Persisted scans: 3580; predictions: 33688; observations: 2169406.
- Matured sampled outcomes across 1/6/24/48h: 94555; gap abstentions: 36505. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 634 (sampled only; not a success-rate estimate).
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

**Writer:** 48385533425 · **Generation:** 3580 · **Legacy run:** 48385533425
**Main quote time:** 2026-12-09T19:29:59.658028+00:00 · **Legacy report time:** 2026-12-09T19:30:37.706959+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD | 49556.9 | 99.10 | -0.76% | 6.68x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | HYPE/USD | 61.72 | 90.88 | -1.17% | 3.07x | STRONG 75/100 | HIGH 65/100 | Watch |
| 3 | ETH/USD | 1474.2 | 86.87 | -0.83% | 4.94x | STRONG 73/100 | HIGH 61/100 | Watch |
| 4 | TRUST/USD | 0.0784 | 83.79 | +0.83% | 1.20x | MODERATE 67/100 | VERY_HIGH 74/100 | Watch |
| 5 | CAP/USD | 0.092794 | 81.34 | +1.06% | 0.74x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 6 | SOL/USD | 61.04 | 79.20 | -1.02% | 5.99x | STRONG 70/100 | HIGH 65/100 | Watch |
| 7 | XRP/USD | 0.79723 | 75.09 | -0.52% | 8.33x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 8 | ADA/USD | 0.128964 | 73.14 | -0.37% | 2.91x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 9 | PEARL/USD ⭐ | 1.398 | 71.52 | +1.44% | 11.46x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 10 | XMR/USD | 348.73 | 68.46 | +0.38% | 1.89x | STRONG 79/100 | HIGH 55/100 | Watch |
| 11 | VVV/USD | 23.491 | 65.24 | -1.12% | 6.51x | MODERATE 63/100 | HIGH 65/100 | Watch |
| 12 | LINK/USD | 7.29211 | 65.16 | -0.71% | 3.05x | MODERATE 63/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | APE/USD | 0.04526 | 81.72 | +0.85% | 12.54x | 5212 | STRONG 91/100 | HIGH 66/100 | Consider small entry |
| 2 | KAT/USD | 0.002567 | 79.04 | +1.26% | 1.90x | 4945 | STRONG 75/100 | VERY_HIGH 72/100 | Watch |
| 3 | PEARL/USD ⭐ | 1.398 | 72.84 | +1.31% | 11.48x | 2967 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** PEARL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
