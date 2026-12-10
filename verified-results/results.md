# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T08:14:47.699286+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48501983228
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 047953657c2d75d5846abd6cbd12baeb9037df1e (atomic ledger/results publication)
**Ledger generation:** 3651 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 25.403 | 69.677 | 51.812 | +2.20% | +0.57% | 2.68x | 29.6 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | STRONG 80/100 | HIGH 67/100 | Watch | WATCH |
| 2 | STRN/USD | 0.117122 | 68.793 | 59.653 | +2.83% | +2.09% | 0.87x | 20.0 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.8246 | 66.871 | 55.415 | +0.54% | -0.06% | 2.17x | 6.7 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 4 | FET/USD | 0.0897 | 63.452 | 56.622 | +3.22% | -1.63% | 86.84x | 22.3 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 5 | FARTCOIN/USD | 0.05945 | 58.222 | 44.148 | +2.43% | -0.19% | 2.54x | 13.5 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 6 | TAO/USD | 152.1834 | 54.959 | 58.631 | +1.37% | -0.23% | 0.75x | 11.9 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | TRUST/USD | 0.08006 | 53.642 | 53.001 | +4.11% | +0.89% | 0.62x | 32.5 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 8 | DOT/USD | 0.5476 | 46.653 | 56.872 | +1.69% | -0.38% | 0.17x | 7.3 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | POL/USD | 0.06311 | 31.859 | 35.743 | +1.01% | +0.11% | 0.56x | 9.5 | 2026-12-10T08:14:40.510794+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | STRN/USD | 59.653 | 0.117122 | +2.09% | 0.87x |
| 2 | TAO/USD | 58.631 | 152.1834 | -0.23% | 0.75x |
| 3 | DOT/USD | 56.872 | 0.5476 | -0.38% | 0.17x |
| 4 | FET/USD | 56.622 | 0.0897 | -1.63% | 86.84x |
| 5 | NEAR/USD | 55.415 | 2.8246 | -0.06% | 2.17x |
| 6 | TRUST/USD | 53.001 | 0.08006 | +0.89% | 0.62x |
| 7 | VVV/USD | 51.812 | 25.403 | +0.57% | 2.68x |
| 8 | FARTCOIN/USD | 44.148 | 0.05945 | -0.19% | 2.54x |
| 9 | POL/USD | 35.743 | 0.06311 | +0.11% | 0.56x |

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

- Persisted scans: 3651; predictions: 34358; observations: 2211864.
- Matured sampled outcomes across 1/6/24/48h: 96693; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48501983228 · **Generation:** 3651 · **Legacy run:** 48501983228
**Main quote time:** 2026-12-10T08:14:47.699286+00:00 · **Legacy report time:** 2026-12-10T08:15:32.419404+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 25.403 | 69.68 | +0.57% | 2.68x | STRONG 80/100 | HIGH 67/100 | Watch |
| 2 | STRN/USD | 0.117122 | 68.79 | +2.09% | 0.87x | MODERATE 54/100 | VERY_HIGH 74/100 | Watch |
| 3 | NEAR/USD | 2.8246 | 66.87 | -0.06% | 2.17x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 4 | FET/USD | 0.0897 | 63.45 | -1.63% | 86.84x | MODERATE 52/100 | VERY_HIGH 77/100 | Do nothing |
| 5 | FARTCOIN/USD ⭐ | 0.05945 | 58.22 | -0.19% | 2.54x | MODERATE 64/100 | VERY_HIGH 72/100 | Watch |
| 6 | TAO/USD | 152.1834 | 54.96 | -0.23% | 0.75x | WEAK 27/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | TRUST/USD | 0.08006 | 53.64 | +0.89% | 0.62x | MODERATE 47/100 | VERY_HIGH 82/100 | Watch |
| 8 | DOT/USD | 0.5476 | 46.65 | -0.38% | 0.17x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | POL/USD | 0.06311 | 31.86 | +0.11% | 0.56x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | FARTCOIN/USD ⭐ | 0.05945 | 57.28 | +0.20% | 3.50x | 2061 | STRONG 89/100 | HIGH 66/100 | Consider small entry |

**Same-run overlap:** FARTCOIN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
