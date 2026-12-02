# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T21:38:29.630920+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46975801031
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** a975e9b250413ed21c27c9b3f515fcd7846c0f5e (atomic ledger/results publication)
**Ledger generation:** 2780 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | RIVER/USD | 0.8397 | 81.052 | 66.992 | +6.29% | +0.05% | 2.38x | 19.1 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | STRONG 81/100 | HIGH 66/100 | Watch | WATCH |
| 2 | NEAR/USD | 3.2817 | 74.773 | 83.488 | +4.24% | -0.76% | 0.51x | 2.4 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | MON/USD | 0.00908 | 64.731 | 70.752 | +5.34% | -0.66% | 0.73x | 22.0 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 4 | PAXG/USD | 3647.5 | 62.677 | 47.575 | +1.66% | +0.02% | 2.85x | 1.3 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | STRONG 76/100 | HIGH 60/100 | Watch | WATCH |
| 5 | USELESS/USD | 0.10089 | 59.649 | 74.234 | +9.11% | -1.72% | 0.40x | 16.9 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 30/100 | EXTREME 86/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3648.8 | 59.526 | 44.279 | +1.66% | +0.05% | 2.63x | 0.5 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | STRONG 75/100 | HIGH 60/100 | Watch | WATCH |
| 7 | PONS/USD | 0.1234 | 58.712 | 68.011 | +6.66% | -1.05% | 0.60x | 16.2 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 29/100 | EXTREME 98/100 | Do nothing | WATCH |
| 8 | XMR/USD | 391.27 | 53.306 | 50.478 | +0.80% | -0.05% | 1.31x | 19.9 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 42/100 | HIGH 67/100 | Watch | WATCH |
| 9 | TAO/USD | 184.1023 | 52.139 | 54.858 | +1.36% | -0.66% | 1.06x | 8.4 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 10 | AUD/USD | 0.66411 | 51.337 | 36.307 | +0.26% | +0.01% | 4.77x | 0.8 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 11 | SPACE/USD | 0.006425 | 50.458 | 62.248 | +5.02% | -0.50% | 0.07x | 9.3 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | BCH/USD | 213.34 | 45.750 | 34.379 | +0.47% | -0.73% | 14.78x | 4.2 | 2026-12-02T21:38:21.554811+00:00 | Not calibrated | MODERATE 53/100 | HIGH 66/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 83.488 | 3.2817 | -0.76% | 0.51x |
| 2 | USELESS/USD | 74.234 | 0.10089 | -1.72% | 0.40x |
| 3 | MON/USD | 70.752 | 0.00908 | -0.66% | 0.73x |
| 4 | PONS/USD | 68.011 | 0.1234 | -1.05% | 0.60x |
| 5 | RIVER/USD | 66.992 | 0.8397 | +0.05% | 2.38x |
| 6 | SPACE/USD | 62.248 | 0.006425 | -0.50% | 0.07x |
| 7 | TAO/USD | 54.858 | 184.1023 | -0.66% | 1.06x |
| 8 | XMR/USD | 50.478 | 391.27 | -0.05% | 1.31x |
| 9 | PAXG/USD | 47.575 | 3647.5 | +0.02% | 2.85x |
| 10 | XAUT/USD | 44.279 | 3648.8 | +0.05% | 2.63x |
| 11 | AUD/USD | 36.307 | 0.66411 | +0.01% | 4.77x |
| 12 | BCH/USD | 34.379 | 213.34 | -0.73% | 14.78x |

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

- Persisted scans: 2780; predictions: 25426; observations: 1685889.
- Matured sampled outcomes across 1/6/24/48h: 70328; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 349 (sampled only; not a success-rate estimate).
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

**Writer:** 46975801031 · **Generation:** 2780 · **Legacy run:** 46975801031
**Main quote time:** 2026-12-02T21:38:29.630920+00:00 · **Legacy report time:** 2026-12-02T21:39:28.271821+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 0.8397 | 81.05 | +0.05% | 2.38x | STRONG 81/100 | HIGH 66/100 | Watch |
| 2 | NEAR/USD | 3.2817 | 74.77 | -0.76% | 0.51x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 3 | MON/USD | 0.00908 | 64.73 | -0.66% | 0.73x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 4 | PAXG/USD | 3647.5 | 62.68 | +0.02% | 2.85x | STRONG 76/100 | HIGH 60/100 | Watch |
| 5 | USELESS/USD | 0.10089 | 59.65 | -1.72% | 0.40x | WEAK 30/100 | EXTREME 86/100 | Do nothing |
| 6 | XAUT/USD | 3648.8 | 59.53 | +0.05% | 2.63x | STRONG 75/100 | HIGH 60/100 | Watch |
| 7 | PONS/USD | 0.1234 | 58.71 | -1.05% | 0.60x | WEAK 29/100 | EXTREME 98/100 | Do nothing |
| 8 | XMR/USD | 391.27 | 53.31 | -0.05% | 1.31x | WEAK 42/100 | HIGH 67/100 | Watch |
| 9 | TAO/USD | 184.1023 | 52.14 | -0.66% | 1.06x | WEAK 36/100 | HIGH 68/100 | Watch |
| 10 | AUD/USD | 0.66411 | 51.34 | +0.01% | 4.77x | STRONG 71/100 | HIGH 60/100 | Watch |
| 11 | SPACE/USD | 0.006425 | 50.46 | -0.50% | 0.07x | WEAK 30/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | BCH/USD | 213.34 | 45.75 | -0.73% | 14.78x | MODERATE 53/100 | HIGH 66/100 | Watch |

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
