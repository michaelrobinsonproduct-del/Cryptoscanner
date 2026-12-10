# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-10T08:05:24.353051+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48500442517
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0e27c1c6f3a8586f23bbe18aac3ac416b4385bf (atomic ledger/results publication)
**Ledger generation:** 3650 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 620; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 602; valid market observations: 598; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | FET/USD | 0.091 | 81.048 | 67.691 | +4.72% | -0.33% | 41.18x | 22.0 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 2 | TAO/USD | 153.8139 | 69.722 | 69.213 | +2.46% | +0.19% | 0.96x | 6.0 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 55/100 | HIGH 62/100 | Watch | WATCH |
| 3 | VVV/USD | 25.391 | 63.092 | 61.878 | +2.16% | -0.06% | 1.15x | 7.5 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.8311 | 63.046 | 58.289 | +0.77% | +0.00% | 1.48x | 4.2 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 5 | STRN/USD | 0.11559 | 61.444 | 58.784 | +1.48% | +0.50% | 1.02x | 1.8 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ZEC/USD | 802.75 | 57.774 | 57.722 | +1.01% | +1.07% | 0.47x | 8.7 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ADA/USD | 0.131197 | 54.794 | 55.576 | +0.38% | -0.09% | 0.97x | 4.2 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 8 | DOT/USD | 0.5504 | 48.565 | 60.627 | +2.21% | -0.67% | 0.13x | 7.3 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | LTC/USD | 36.16 | 48.429 | 57.305 | +0.72% | -0.28% | 0.25x | 5.5 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | AAVE/USD | 93.62 | 47.605 | 54.765 | +1.04% | -0.07% | 0.32x | 5.3 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | POL/USD | 0.06358 | 39.737 | 42.628 | +1.76% | -0.25% | 0.84x | 6.3 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing | WATCH |
| 12 | UNI/USD | 3.9513 | 33.495 | 40.785 | +0.38% | +0.28% | 0.13x | 5.3 | 2026-12-10T08:05:16.184722+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 69.213 | 153.8139 | +0.19% | 0.96x |
| 2 | FET/USD | 67.691 | 0.091 | -0.33% | 41.18x |
| 3 | VVV/USD | 61.878 | 25.391 | -0.06% | 1.15x |
| 4 | DOT/USD | 60.627 | 0.5504 | -0.67% | 0.13x |
| 5 | STRN/USD | 58.784 | 0.11559 | +0.50% | 1.02x |
| 6 | NEAR/USD | 58.289 | 2.8311 | +0.00% | 1.48x |
| 7 | ZEC/USD | 57.722 | 802.75 | +1.07% | 0.47x |
| 8 | LTC/USD | 57.305 | 36.16 | -0.28% | 0.25x |
| 9 | ADA/USD | 55.576 | 0.131197 | -0.09% | 0.97x |
| 10 | AAVE/USD | 54.765 | 93.62 | -0.07% | 0.32x |
| 11 | POL/USD | 42.628 | 0.06358 | -0.25% | 0.84x |
| 12 | UNI/USD | 40.785 | 3.9513 | +0.28% | 0.13x |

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

- Persisted scans: 3650; predictions: 34349; observations: 2211266.
- Matured sampled outcomes across 1/6/24/48h: 96673; gap abstentions: 36549. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 648 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 12; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48500442517 · **Generation:** 3650 · **Legacy run:** 48500442517
**Main quote time:** 2026-12-10T08:05:24.353051+00:00 · **Legacy report time:** 2026-12-10T08:06:05.112970+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | FET/USD | 0.091 | 81.05 | -0.33% | 41.18x | MODERATE 61/100 | VERY_HIGH 73/100 | Watch |
| 2 | TAO/USD | 153.8139 | 69.72 | +0.19% | 0.96x | MODERATE 55/100 | HIGH 62/100 | Watch |
| 3 | VVV/USD | 25.391 | 63.09 | -0.06% | 1.15x | WEAK 42/100 | HIGH 68/100 | Watch |
| 4 | NEAR/USD | 2.8311 | 63.05 | +0.00% | 1.48x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 5 | STRN/USD ⭐ | 0.11559 | 61.44 | +0.50% | 1.02x | STRONG 76/100 | HIGH 62/100 | Watch |
| 6 | ZEC/USD | 802.75 | 57.77 | +1.07% | 0.47x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |
| 7 | ADA/USD | 0.131197 | 54.79 | -0.09% | 0.97x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 8 | DOT/USD | 0.5504 | 48.56 | -0.67% | 0.13x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | LTC/USD | 36.16 | 48.43 | -0.28% | 0.25x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | AAVE/USD | 93.62 | 47.60 | -0.07% | 0.32x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | POL/USD | 0.06358 | 39.74 | -0.25% | 0.84x | WEAK 25/100 | VERY_HIGH 73/100 | Do nothing |
| 12 | UNI/USD | 3.9513 | 33.50 | +0.28% | 0.13x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | STRN/USD ⭐ | 0.115789 | 55.10 | +0.50% | 1.02x | 25612 | STRONG 73/100 | HIGH 62/100 | Watch |

**Same-run overlap:** STRN/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
