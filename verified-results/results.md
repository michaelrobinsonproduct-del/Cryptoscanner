# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T01:08:21.818949+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47008488550
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** 13b50c8c203a4b0844bb59175ff79f962bfbedc9 (atomic ledger/results publication)
**Ledger generation:** 2798 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEARL/USD | 1.5313 | 61.857 | 59.040 | +4.63% | +1.78% | 0.39x | 13.8 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 2 | SOL/USD | 70.95 | 58.491 | 58.963 | +0.67% | +0.21% | 0.85x | 1.4 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 3 | UNI/USD | 4.795 | 56.119 | 44.165 | +1.32% | +0.44% | 1.98x | 4.8 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | STRONG 73/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ETH/USD | 1658.09 | 55.229 | 60.381 | +0.77% | +0.35% | 0.31x | 0.1 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XBT/USD | 59210.5 | 52.703 | 59.089 | +0.59% | +0.28% | 0.22x | 0.0 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.92994 | 51.509 | 57.682 | +0.39% | +0.09% | 0.34x | 0.1 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6616 | 51.421 | 52.069 | +0.52% | +0.26% | 0.81x | 1.5 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 8 | NEAR/USD | 3.1551 | 50.601 | 56.286 | +0.43% | +0.13% | 0.37x | 3.5 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | OP/USD | 0.07252 | 48.931 | 38.310 | +1.19% | +0.22% | 1.95x | 2.8 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 69/100 | HIGH 67/100 | Watch | WATCH |
| 10 | BNB/USD | 561.16 | 47.422 | 41.885 | +0.48% | +0.17% | 1.47x | 2.0 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TAO/USD | 182.8078 | 44.894 | 49.370 | +0.65% | +0.04% | 0.53x | 9.6 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | BILL/USD | 0.005834 | 43.435 | 46.706 | +2.55% | -0.72% | 1.03x | 13.8 | 2026-12-03T01:08:15.148693+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ETH/USD | 60.381 | 1658.09 | +0.35% | 0.31x |
| 2 | XBT/USD | 59.089 | 59210.5 | +0.28% | 0.22x |
| 3 | PEARL/USD | 59.040 | 1.5313 | +1.78% | 0.39x |
| 4 | SOL/USD | 58.963 | 70.95 | +0.21% | 0.85x |
| 5 | XRP/USD | 57.682 | 0.92994 | +0.09% | 0.34x |
| 6 | NEAR/USD | 56.286 | 3.1551 | +0.13% | 0.37x |
| 7 | SUI/USD | 52.069 | 0.6616 | +0.26% | 0.81x |
| 8 | TAO/USD | 49.370 | 182.8078 | +0.04% | 0.53x |
| 9 | BILL/USD | 46.706 | 0.005834 | -0.72% | 1.03x |
| 10 | UNI/USD | 44.165 | 4.795 | +0.44% | 1.98x |
| 11 | BNB/USD | 41.885 | 561.16 | +0.17% | 1.47x |
| 12 | OP/USD | 38.310 | 0.07252 | +0.22% | 1.95x |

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

- Persisted scans: 2798; predictions: 25617; observations: 1696869.
- Matured sampled outcomes across 1/6/24/48h: 71232; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 358 (sampled only; not a success-rate estimate).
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

**Writer:** 47008488550 · **Generation:** 2798 · **Legacy run:** 47008488550
**Main quote time:** 2026-12-03T01:08:21.818949+00:00 · **Legacy report time:** 2026-12-03T01:09:22.037502+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEARL/USD | 1.5313 | 61.86 | +1.78% | 0.39x | MODERATE 56/100 | VERY_HIGH 81/100 | Watch |
| 2 | SOL/USD | 70.95 | 58.49 | +0.21% | 0.85x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 3 | UNI/USD ⭐ | 4.795 | 56.12 | +0.44% | 1.98x | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD | 1658.09 | 55.23 | +0.35% | 0.31x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 5 | XBT/USD | 59210.5 | 52.70 | +0.28% | 0.22x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD | 0.92994 | 51.51 | +0.09% | 0.34x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 7 | SUI/USD | 0.6616 | 51.42 | +0.26% | 0.81x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 8 | NEAR/USD | 3.1551 | 50.60 | +0.13% | 0.37x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | OP/USD | 0.07252 | 48.93 | +0.22% | 1.95x | MODERATE 69/100 | HIGH 67/100 | Watch |
| 10 | BNB/USD ⭐ | 561.16 | 47.42 | +0.17% | 1.47x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 11 | TAO/USD | 182.8078 | 44.89 | +0.04% | 0.53x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | BILL/USD | 0.005834 | 43.44 | -0.72% | 1.03x | WEAK 27/100 | VERY_HIGH 79/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.795 | 55.32 | +0.44% | 1.98x | 4242 | STRONG 83/100 | HIGH 55/100 | Consider small entry |
| 2 | BNB/USD ⭐ | 560.7 | 47.36 | +0.17% | 1.47x | 3522 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** UNI/USD, BNB/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
