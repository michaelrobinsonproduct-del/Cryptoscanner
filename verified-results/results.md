# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-14T12:43:43.564740+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49288248596
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 8e580f1161630abfb7d2d05abde89a65d092197b (atomic ledger/results publication)
**Ledger generation:** 4109 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | MON/USD | 0.00723 | 75.595 | 77.050 | +6.95% | +0.70% | 0.51x | 13.9 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 2 | TRUMP/USD | 0.8129 | 69.964 | 68.005 | +10.95% | -1.76% | 2.08x | 21.0 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 3 | ALGO/USD | 0.09518 | 69.370 | 53.106 | +2.40% | +0.25% | 6.53x | 8.4 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | STRONG 90/100 | HIGH 55/100 | Watch | WATCH |
| 4 | HYPE/USD | 61.88 | 63.834 | 57.474 | +0.70% | -0.47% | 1.87x | 4.8 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 152.0638 | 55.572 | 61.296 | +2.56% | +0.34% | 0.26x | 8.1 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | CC/USD | 0.07156 | 46.699 | 44.691 | +2.04% | -0.22% | 1.31x | 5.6 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | WEAK 43/100 | HIGH 66/100 | Watch | WATCH |
| 7 | TRX/USD | 0.278148 | 44.928 | 39.788 | +0.71% | +0.01% | 1.51x | 0.7 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 57/100 | HIGH 60/100 | Watch | WATCH |
| 8 | TIA/USD | 0.2429 | 44.442 | 50.854 | +3.23% | +0.29% | 0.21x | 8.2 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 9 | UNI/USD | 4.0077 | 40.323 | 46.813 | +1.31% | +0.17% | 0.27x | 2.5 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | HBAR/USD | 0.04737 | 32.297 | 33.816 | +0.34% | +0.06% | 0.82x | 2.1 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | WEAK 36/100 | HIGH 67/100 | Watch | WATCH |
| 11 | USELESS/USD | 0.08085 | 30.954 | 43.297 | +2.73% | -0.60% | 0.07x | 17.3 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | WEAK 15/100 | EXTREME 87/100 | Do nothing | WATCH |
| 12 | LIGHTER/USD | 2.117 | 26.756 | 28.776 | +1.05% | +0.33% | 0.63x | 18.9 | 2026-12-14T12:43:34.956122+00:00 | Not calibrated | WEAK 38/100 | EXTREME 88/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | MON/USD | 77.050 | 0.00723 | +0.70% | 0.51x |
| 2 | TRUMP/USD | 68.005 | 0.8129 | -1.76% | 2.08x |
| 3 | TAO/USD | 61.296 | 152.0638 | +0.34% | 0.26x |
| 4 | HYPE/USD | 57.474 | 61.88 | -0.47% | 1.87x |
| 5 | ALGO/USD | 53.106 | 0.09518 | +0.25% | 6.53x |
| 6 | TIA/USD | 50.854 | 0.2429 | +0.29% | 0.21x |
| 7 | UNI/USD | 46.813 | 4.0077 | +0.17% | 0.27x |
| 8 | CC/USD | 44.691 | 0.07156 | -0.22% | 1.31x |
| 9 | USELESS/USD | 43.297 | 0.08085 | -0.60% | 0.07x |
| 10 | TRX/USD | 39.788 | 0.278148 | +0.01% | 1.51x |
| 11 | HBAR/USD | 33.816 | 0.04737 | +0.06% | 0.82x |
| 12 | LIGHTER/USD | 28.776 | 2.117 | +0.33% | 0.63x |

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

- Persisted scans: 4109; predictions: 39481; observations: 2485974.
- Matured sampled outcomes across 1/6/24/48h: 117130; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 975 (sampled only; not a success-rate estimate).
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

**Writer:** 49288248596 · **Generation:** 4109 · **Legacy run:** 49288248596
**Main quote time:** 2026-12-14T12:43:43.564740+00:00 · **Legacy report time:** 2026-12-14T12:44:40.091476+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | MON/USD | 0.00723 | 75.59 | +0.70% | 0.51x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 2 | TRUMP/USD | 0.8129 | 69.96 | -1.76% | 2.08x | MODERATE 55/100 | VERY_HIGH 82/100 | Do nothing |
| 3 | ALGO/USD ⭐ | 0.09518 | 69.37 | +0.25% | 6.53x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | HYPE/USD | 61.88 | 63.83 | -0.47% | 1.87x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 152.0638 | 55.57 | +0.34% | 0.26x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 6 | CC/USD | 0.07156 | 46.70 | -0.22% | 1.31x | WEAK 43/100 | HIGH 66/100 | Watch |
| 7 | TRX/USD | 0.278148 | 44.93 | +0.01% | 1.51x | MODERATE 57/100 | HIGH 60/100 | Watch |
| 8 | TIA/USD | 0.2429 | 44.44 | +0.29% | 0.21x | MODERATE 52/100 | VERY_HIGH 75/100 | Watch |
| 9 | UNI/USD | 4.0077 | 40.32 | +0.17% | 0.27x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 10 | HBAR/USD | 0.04737 | 32.30 | +0.06% | 0.82x | WEAK 36/100 | HIGH 67/100 | Watch |
| 11 | USELESS/USD | 0.08085 | 30.95 | -0.60% | 0.07x | WEAK 15/100 | EXTREME 87/100 | Do nothing |
| 12 | LIGHTER/USD | 2.117 | 26.76 | +0.33% | 0.63x | WEAK 38/100 | EXTREME 88/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.09535 | 68.04 | +0.25% | 6.53x | 4687 | STRONG 99/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
