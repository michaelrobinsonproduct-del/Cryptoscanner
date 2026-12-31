# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-31T02:16:10.406685+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52884098807
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 1cb7e71174ebdf5edc80ce3512a90e8a41ad687c (atomic ledger/results publication)
**Ledger generation:** 6006 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PENGU/USD | 0.003809 | 117.967 | 88.996 | +7.24% | +2.79% | 3.02x | 5.2 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | DASH/USD | 35.508 | 96.047 | 79.343 | +3.78% | +1.64% | 1.85x | 4.2 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | PUMP/USD | 0.003658 | 83.504 | 81.692 | +5.05% | +0.85% | 0.75x | 8.2 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 4 | STRK/USD | 0.07721 | 79.281 | 77.127 | +4.92% | +0.86% | 0.78x | 24.6 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 5 | ETH/USD | 1644.23 | 75.713 | 76.774 | +3.12% | +0.13% | 0.83x | 0.1 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | HYPE/USD | 68.53 | 72.653 | 79.236 | +3.57% | +0.26% | 0.21x | 1.5 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ACU/USD | 0.1119 | 72.273 | 73.618 | +6.47% | -1.50% | 1.62x | 17.9 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 8 | NEAR/USD | 2.6299 | 67.683 | 73.768 | +3.17% | +0.16% | 0.31x | 6.8 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XBT/USD | 50894.6 | 67.540 | 68.263 | +1.90% | +0.03% | 0.91x | 0.0 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 54/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XLM/USD | 0.110341 | 65.418 | 68.292 | +1.91% | +0.01% | 0.71x | 0.1 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 53/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ALGO/USD | 0.12083 | 63.970 | 71.624 | +2.73% | +0.26% | 0.11x | 5.0 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5672 | 63.039 | 68.992 | +2.12% | +0.11% | 0.35x | 1.8 | 2026-12-31T02:16:02.451499+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PENGU/USD | 88.996 | 0.003809 | +2.79% | 3.02x |
| 2 | PUMP/USD | 81.692 | 0.003658 | +0.85% | 0.75x |
| 3 | DASH/USD | 79.343 | 35.508 | +1.64% | 1.85x |
| 4 | HYPE/USD | 79.236 | 68.53 | +0.26% | 0.21x |
| 5 | STRK/USD | 77.127 | 0.07721 | +0.86% | 0.78x |
| 6 | ETH/USD | 76.774 | 1644.23 | +0.13% | 0.83x |
| 7 | NEAR/USD | 73.768 | 2.6299 | +0.16% | 0.31x |
| 8 | ACU/USD | 73.618 | 0.1119 | -1.50% | 1.62x |
| 9 | ALGO/USD | 71.624 | 0.12083 | +0.26% | 0.11x |
| 10 | SUI/USD | 68.992 | 0.5672 | +0.11% | 0.35x |
| 11 | XLM/USD | 68.292 | 0.110341 | +0.01% | 0.71x |
| 12 | XBT/USD | 68.263 | 50894.6 | +0.03% | 0.91x |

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

- Persisted scans: 6006; predictions: 58092; observations: 3627161.
- Matured sampled outcomes across 1/6/24/48h: 177833; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1184 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 2; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52884098807 · **Generation:** 6006 · **Legacy run:** 52884098807
**Main quote time:** 2026-12-31T02:16:10.406685+00:00 · **Legacy report time:** 2026-12-31T02:16:57.169289+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003809 | 117.97 | +2.79% | 3.02x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD ⭐ | 35.508 | 96.05 | +1.64% | 1.85x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PUMP/USD | 0.003658 | 83.50 | +0.85% | 0.75x | STRONG 72/100 | HIGH 62/100 | Watch |
| 4 | STRK/USD | 0.07721 | 79.28 | +0.86% | 0.78x | MODERATE 60/100 | VERY_HIGH 74/100 | Watch |
| 5 | ETH/USD | 1644.23 | 75.71 | +0.13% | 0.83x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | HYPE/USD | 68.53 | 72.65 | +0.26% | 0.21x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | ACU/USD | 0.1119 | 72.27 | -1.50% | 1.62x | MODERATE 51/100 | VERY_HIGH 71/100 | Do nothing |
| 8 | NEAR/USD | 2.6299 | 67.68 | +0.16% | 0.31x | MODERATE 54/100 | VERY_HIGH 70/100 | Watch |
| 9 | XBT/USD | 50894.6 | 67.54 | +0.03% | 0.91x | MODERATE 54/100 | HIGH 62/100 | Watch |
| 10 | XLM/USD | 0.110341 | 65.42 | +0.01% | 0.71x | MODERATE 53/100 | VERY_HIGH 70/100 | Watch |
| 11 | ALGO/USD | 0.12083 | 63.97 | +0.26% | 0.11x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5672 | 63.04 | +0.11% | 0.35x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003812 | 100.00 | +2.79% | 3.02x | 8831 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | DASH/USD ⭐ | 35.567 | 92.74 | +1.64% | 1.85x | 8537 | STRONG 96/100 | HIGH 61/100 | Consider small entry |

**Same-run overlap:** PENGU/USD, DASH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
