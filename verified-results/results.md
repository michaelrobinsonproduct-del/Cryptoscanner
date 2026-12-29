# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T03:22:10.099877+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52440033581
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** fa167c592078fb746f890e3180c998ebd3a49547 (atomic ledger/results publication)
**Ledger generation:** 5747 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11101 | 74.868 | 66.982 | +4.13% | -0.56% | 2.07x | 10.8 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 62/100 | HIGH 67/100 | Watch | WATCH |
| 2 | KMNO/USD | 0.01935 | 74.341 | 70.520 | +10.13% | +1.78% | 0.49x | 10.3 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 62/100 | EXTREME 88/100 | Do nothing | WATCH |
| 3 | ZEC/USD | 824.24 | 67.097 | 58.509 | +0.88% | +0.28% | 1.72x | 5.3 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | STRONG 79/100 | HIGH 55/100 | Watch | WATCH |
| 4 | NIGHT/USD | 0.04216 | 65.982 | 61.270 | +3.23% | +0.33% | 1.30x | 11.9 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | STRONG 73/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.003522 | 65.820 | 53.222 | +0.80% | -0.48% | 9.15x | 8.5 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRAC/USD | 0.2318 | 65.007 | 65.942 | +5.65% | +1.75% | 0.03x | 8.6 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.2311 | 64.128 | 61.019 | +1.13% | +0.76% | 0.93x | 1.8 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 62/100 | HIGH 62/100 | Watch | WATCH |
| 8 | AKE/USD | 0.0004073 | 56.576 | 54.350 | +9.55% | -0.66% | 1.55x | 44.2 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | WEAK 33/100 | EXTREME 95/100 | Do nothing | WATCH |
| 9 | VVV/USD | 37.226 | 52.283 | 60.026 | +1.39% | +0.08% | 0.19x | 9.4 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | ETH/USD | 1577.53 | 51.135 | 56.944 | +0.28% | +0.22% | 0.31x | 0.1 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | QNT/USD | 118.8 | 42.792 | 36.945 | +0.27% | -0.08% | 1.62x | 6.7 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | WEAK 41/100 | HIGH 61/100 | Watch | WATCH |
| 12 | TIA/USD | 0.2392 | 40.201 | 35.947 | +0.89% | +0.80% | 1.03x | 4.2 | 2026-12-29T03:22:02.395079+00:00 | Not calibrated | MODERATE 55/100 | HIGH 67/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KMNO/USD | 70.520 | 0.01935 | +1.78% | 0.49x |
| 2 | ALGO/USD | 66.982 | 0.11101 | -0.56% | 2.07x |
| 3 | TRAC/USD | 65.942 | 0.2318 | +1.75% | 0.03x |
| 4 | NIGHT/USD | 61.270 | 0.04216 | +0.33% | 1.30x |
| 5 | NEAR/USD | 61.019 | 2.2311 | +0.76% | 0.93x |
| 6 | VVV/USD | 60.026 | 37.226 | +0.08% | 0.19x |
| 7 | ZEC/USD | 58.509 | 824.24 | +0.28% | 1.72x |
| 8 | ETH/USD | 56.944 | 1577.53 | +0.22% | 0.31x |
| 9 | AKE/USD | 54.350 | 0.0004073 | -0.66% | 1.55x |
| 10 | PUMP/USD | 53.222 | 0.003522 | -0.48% | 9.15x |
| 11 | QNT/USD | 36.945 | 118.8 | -0.08% | 1.62x |
| 12 | TIA/USD | 35.947 | 0.2392 | +0.80% | 1.03x |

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

- Persisted scans: 5747; predictions: 55073; observations: 3470555.
- Matured sampled outcomes across 1/6/24/48h: 167913; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1137 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52440033581 · **Generation:** 5747 · **Legacy run:** 52440033581
**Main quote time:** 2026-12-29T03:22:10.099877+00:00 · **Legacy report time:** 2026-12-29T03:22:37.410860+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD | 0.11101 | 74.87 | -0.56% | 2.07x | MODERATE 62/100 | HIGH 67/100 | Watch |
| 2 | KMNO/USD | 0.01935 | 74.34 | +1.78% | 0.49x | MODERATE 62/100 | EXTREME 88/100 | Do nothing |
| 3 | ZEC/USD ⭐ | 824.24 | 67.10 | +0.28% | 1.72x | STRONG 89/100 | HIGH 55/100 | Consider small entry |
| 4 | NIGHT/USD ⭐ | 0.04216 | 65.98 | +0.33% | 1.30x | STRONG 83/100 | HIGH 61/100 | Watch |
| 5 | PUMP/USD | 0.003522 | 65.82 | -0.48% | 9.15x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 6 | TRAC/USD | 0.2318 | 65.01 | +1.75% | 0.03x | MODERATE 63/100 | VERY_HIGH 82/100 | Watch |
| 7 | NEAR/USD | 2.2311 | 64.13 | +0.76% | 0.93x | MODERATE 62/100 | HIGH 62/100 | Watch |
| 8 | AKE/USD | 0.0004073 | 56.58 | -0.66% | 1.55x | WEAK 33/100 | EXTREME 95/100 | Do nothing |
| 9 | VVV/USD | 37.226 | 52.28 | +0.08% | 0.19x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 10 | ETH/USD | 1577.53 | 51.14 | +0.22% | 0.31x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 11 | QNT/USD | 118.8 | 42.79 | -0.08% | 1.62x | WEAK 41/100 | HIGH 61/100 | Watch |
| 12 | TIA/USD | 0.2392 | 40.20 | +0.80% | 1.03x | MODERATE 55/100 | HIGH 67/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04218 | 82.59 | +0.33% | 1.30x | 29707 | STRONG 96/100 | HIGH 55/100 | Watch |
| 2 | UNI/USD | 4.7498 | 61.13 | +0.96% | 1.03x | 5310 | MODERATE 66/100 | HIGH 62/100 | Watch |
| 3 | WLD/USD | 0.2537 | 59.87 | +0.83% | 2.13x | 2065 | STRONG 85/100 | HIGH 60/100 | Watch |
| 4 | ZEC/USD ⭐ | 827.18 | 58.29 | +0.28% | 1.72x | 22248 | STRONG 84/100 | HIGH 55/100 | Consider small entry |
| 5 | XDG/USD | 0.0475627 | 55.86 | +0.28% | 1.46x | 6259 | STRONG 73/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ZEC/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
