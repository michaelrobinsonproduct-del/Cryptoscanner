# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T10:05:39.514592+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51560860338
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d57b674a5540705bc4ba0a66094ff91269fc2939 (atomic ledger/results publication)
**Ledger generation:** 5260 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 758.76 | 122.133 | 98.221 | +6.61% | +1.96% | 2.41x | 3.6 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PUMP/USD | 0.003038 | 100.963 | 83.610 | +8.81% | +1.37% | 2.05x | 9.9 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 34.047 | 81.224 | 82.939 | +5.08% | +0.32% | 0.67x | 15.3 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XRP/USD | 0.78913 | 74.045 | 67.738 | +1.92% | +0.04% | 1.61x | 1.4 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | STRONG 72/100 | HIGH 55/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03798 | 73.995 | 72.089 | +4.23% | +0.29% | 1.05x | 2.6 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5813 | 73.240 | 58.323 | +1.43% | +0.14% | 2.42x | 1.7 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 7 | ETH/USD | 1572.06 | 72.297 | 76.051 | +3.12% | +0.11% | 0.57x | 1.5 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XBT/USD | 48247.2 | 71.856 | 73.495 | +2.64% | +0.05% | 0.81x | 0.0 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1315 | 68.576 | 70.507 | +4.37% | +1.00% | 0.31x | 15.2 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | HYPE/USD | 69.55 | 66.558 | 68.153 | +2.08% | -0.10% | 0.89x | 2.9 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SOL/USD | 60.51 | 66.287 | 70.147 | +2.28% | +0.20% | 0.51x | 1.7 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | STRK/USD | 0.05815 | 64.889 | 68.266 | +5.65% | -0.56% | 0.94x | 20.6 | 2026-12-24T10:05:33.025383+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 98.221 | 758.76 | +1.96% | 2.41x |
| 2 | PUMP/USD | 83.610 | 0.003038 | +1.37% | 2.05x |
| 3 | VVV/USD | 82.939 | 34.047 | +0.32% | 0.67x |
| 4 | ETH/USD | 76.051 | 1572.06 | +0.11% | 0.57x |
| 5 | XBT/USD | 73.495 | 48247.2 | +0.05% | 0.81x |
| 6 | NIGHT/USD | 72.089 | 0.03798 | +0.29% | 1.05x |
| 7 | ENA/USD | 70.507 | 0.1315 | +1.00% | 0.31x |
| 8 | SOL/USD | 70.147 | 60.51 | +0.20% | 0.51x |
| 9 | STRK/USD | 68.266 | 0.05815 | -0.56% | 0.94x |
| 10 | HYPE/USD | 68.153 | 69.55 | -0.10% | 0.89x |
| 11 | XRP/USD | 67.738 | 0.78913 | +0.04% | 1.61x |
| 12 | SUI/USD | 58.323 | 0.5813 | +0.14% | 2.42x |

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

- Persisted scans: 5260; predictions: 50862; observations: 3176593.
- Matured sampled outcomes across 1/6/24/48h: 150302; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1093 (sampled only; not a success-rate estimate).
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

**Writer:** 51560860338 · **Generation:** 5260 · **Legacy run:** 51560860338
**Main quote time:** 2026-12-24T10:05:39.514592+00:00 · **Legacy report time:** 2026-12-24T10:06:40.537564+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 758.76 | 122.13 | +1.96% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PUMP/USD ⭐ | 0.003038 | 100.96 | +1.37% | 2.05x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | VVV/USD | 34.047 | 81.22 | +0.32% | 0.67x | MODERATE 66/100 | VERY_HIGH 76/100 | Watch |
| 4 | XRP/USD | 0.78913 | 74.04 | +0.04% | 1.61x | STRONG 72/100 | HIGH 55/100 | Watch |
| 5 | NIGHT/USD ⭐ | 0.03798 | 73.99 | +0.29% | 1.05x | STRONG 82/100 | HIGH 62/100 | Watch |
| 6 | SUI/USD | 0.5813 | 73.24 | +0.14% | 2.42x | STRONG 82/100 | HIGH 55/100 | Watch |
| 7 | ETH/USD | 1572.06 | 72.30 | +0.11% | 0.57x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 8 | XBT/USD | 48247.2 | 71.86 | +0.05% | 0.81x | MODERATE 56/100 | HIGH 62/100 | Watch |
| 9 | ENA/USD | 0.1315 | 68.58 | +1.00% | 0.31x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 10 | HYPE/USD | 69.55 | 66.56 | -0.10% | 0.89x | WEAK 38/100 | HIGH 68/100 | Watch |
| 11 | SOL/USD | 60.51 | 66.29 | +0.20% | 0.51x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 12 | STRK/USD | 0.05815 | 64.89 | -0.56% | 0.94x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 759.66 | 100.00 | +1.96% | 2.41x | 39248 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03797 | 89.08 | +0.29% | 1.05x | 16614 | STRONG 90/100 | HIGH 62/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.003035 | 86.44 | +1.37% | 2.05x | 6305 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** ZEC/USD, PUMP/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
