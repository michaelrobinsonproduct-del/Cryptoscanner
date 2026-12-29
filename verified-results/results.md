# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T22:53:37.972498+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52630907823
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 575054ba220929a68d0e14622ec29706ad57986a (atomic ledger/results publication)
**Ledger generation:** 5862 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 866 | 93.470 | 94.415 | +5.99% | -0.40% | 1.10x | 5.1 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | MODERATE 57/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ALGO/USD | 0.11254 | 91.150 | 91.270 | +5.56% | -0.25% | 1.11x | 5.3 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | MODERATE 56/100 | HIGH 68/100 | Watch | WATCH |
| 3 | STRK/USD | 0.05847 | 83.091 | 82.359 | +7.28% | -0.36% | 1.25x | 17.1 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | MODERATE 47/100 | HIGH 67/100 | Watch | WATCH |
| 4 | NEAR/USD | 2.2888 | 71.055 | 77.927 | +3.74% | -0.32% | 0.47x | 6.6 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | WIF/USD | 0.1188 | 61.395 | 67.778 | +8.59% | -0.08% | 0.40x | 16.8 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 31/100 | EXTREME 94/100 | Do nothing | WATCH |
| 6 | CAP/USD | 0.10383 | 52.914 | 58.677 | +4.05% | -0.10% | 0.47x | 6.1 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 7 | PONS/USD | 0.1228 | 52.541 | 57.911 | +4.42% | -0.64% | 0.79x | 8.2 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 8 | PEARL/USD | 1.3938 | 43.872 | 53.119 | +2.64% | -0.14% | 0.14x | 5.0 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | TRX/USD | 0.285852 | 40.863 | 41.218 | +0.55% | +0.06% | 0.94x | 0.1 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 40/100 | HIGH 62/100 | Watch | WATCH |
| 10 | AKT/USD | 0.3494 | 20.794 | 25.801 | +0.26% | -0.46% | 0.73x | 14.3 | 2026-12-29T22:53:29.809604+00:00 | Not calibrated | WEAK 10/100 | EXTREME 94/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 94.415 | 866 | -0.40% | 1.10x |
| 2 | ALGO/USD | 91.270 | 0.11254 | -0.25% | 1.11x |
| 3 | STRK/USD | 82.359 | 0.05847 | -0.36% | 1.25x |
| 4 | NEAR/USD | 77.927 | 2.2888 | -0.32% | 0.47x |
| 5 | WIF/USD | 67.778 | 0.1188 | -0.08% | 0.40x |
| 6 | CAP/USD | 58.677 | 0.10383 | -0.10% | 0.47x |
| 7 | PONS/USD | 57.911 | 0.1228 | -0.64% | 0.79x |
| 8 | PEARL/USD | 53.119 | 1.3938 | -0.14% | 0.14x |
| 9 | TRX/USD | 41.218 | 0.285852 | +0.06% | 0.94x |
| 10 | AKT/USD | 25.801 | 0.3494 | -0.46% | 0.73x |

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

- Persisted scans: 5862; predictions: 56391; observations: 3540108.
- Matured sampled outcomes across 1/6/24/48h: 171780; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1153 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 14; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52630907823 · **Generation:** 5862 · **Legacy run:** 52630907823
**Main quote time:** 2026-12-29T22:53:37.972498+00:00 · **Legacy report time:** 2026-12-29T22:54:09.406463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 866 | 93.47 | -0.40% | 1.10x | MODERATE 57/100 | HIGH 68/100 | Watch |
| 2 | ALGO/USD | 0.11254 | 91.15 | -0.25% | 1.11x | MODERATE 56/100 | HIGH 68/100 | Watch |
| 3 | STRK/USD | 0.05847 | 83.09 | -0.36% | 1.25x | MODERATE 47/100 | HIGH 67/100 | Watch |
| 4 | NEAR/USD | 2.2888 | 71.06 | -0.32% | 0.47x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 5 | WIF/USD | 0.1188 | 61.39 | -0.08% | 0.40x | WEAK 31/100 | EXTREME 94/100 | Do nothing |
| 6 | CAP/USD | 0.10383 | 52.91 | -0.10% | 0.47x | WEAK 31/100 | VERY_HIGH 81/100 | Do nothing |
| 7 | PONS/USD | 0.1228 | 52.54 | -0.64% | 0.79x | WEAK 31/100 | VERY_HIGH 80/100 | Do nothing |
| 8 | PEARL/USD | 1.3938 | 43.87 | -0.14% | 0.14x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | TRX/USD | 0.285852 | 40.86 | +0.06% | 0.94x | WEAK 40/100 | HIGH 62/100 | Watch |
| 10 | AKT/USD | 0.3494 | 20.79 | -0.46% | 0.73x | WEAK 10/100 | EXTREME 94/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| — | No confirmed WATCH signals | — | — | — | — | — | — | — | — |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
