# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T11:47:54.010624+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52513486242
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 91ee04c0a7012b3555ef3a788b6b01ddb18155f5 (atomic ledger/results publication)
**Ledger generation:** 5797 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09526 | 88.602 | 90.686 | +7.64% | -0.21% | 0.90x | 1.0 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003374 | 86.347 | 73.335 | +6.40% | +0.36% | 2.12x | 8.9 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | STRONG 98/100 | HIGH 60/100 | Consider small entry | WATCH |
| 3 | VVV/USD | 38.358 | 80.679 | 82.006 | +4.47% | +0.49% | 0.62x | 8.6 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 4 | ZEREBRO/USD | 0.02221 | 61.827 | 63.804 | +6.32% | +0.50% | 0.55x | 22.5 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | AKE/USD | 0.00039967 | 60.593 | 62.244 | +7.50% | -1.25% | 1.46x | 29.8 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 6 | ZAMA/USD | 0.02974 | 60.501 | 47.180 | +2.76% | -0.34% | 3.27x | 6.7 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 7 | PROS/USD | 0.5824 | 56.242 | 51.757 | +3.37% | +0.14% | 1.38x | 5.2 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | MODERATE 63/100 | HIGH 67/100 | Watch | WATCH |
| 8 | NEAR/USD | 2.2348 | 55.738 | 62.060 | +1.30% | +0.36% | 0.19x | 4.0 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | PUMP/USD | 0.003503 | 50.189 | 49.074 | +0.26% | -0.37% | 1.30x | 5.7 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | WEAK 35/100 | HIGH 61/100 | Watch | WATCH |
| 10 | DGAI/USD | 0.72188 | 49.466 | 42.843 | +0.52% | +0.22% | 1.55x | 8.3 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 11 | TRX/USD | 0.286305 | 40.815 | 42.500 | +0.71% | +0.17% | 0.75x | 1.2 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | KMNO/USD | 0.01828 | 38.999 | 54.220 | +4.04% | -1.35% | 0.15x | 10.9 | 2026-12-29T11:47:46.105399+00:00 | Not calibrated | WEAK 19/100 | EXTREME 98/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 90.686 | 0.09526 | -0.21% | 0.90x |
| 2 | VVV/USD | 82.006 | 38.358 | +0.49% | 0.62x |
| 3 | PENGU/USD | 73.335 | 0.003374 | +0.36% | 2.12x |
| 4 | ZEREBRO/USD | 63.804 | 0.02221 | +0.50% | 0.55x |
| 5 | AKE/USD | 62.244 | 0.00039967 | -1.25% | 1.46x |
| 6 | NEAR/USD | 62.060 | 2.2348 | +0.36% | 0.19x |
| 7 | KMNO/USD | 54.220 | 0.01828 | -1.35% | 0.15x |
| 8 | PROS/USD | 51.757 | 0.5824 | +0.14% | 1.38x |
| 9 | PUMP/USD | 49.074 | 0.003503 | -0.37% | 1.30x |
| 10 | ZAMA/USD | 47.180 | 0.02974 | -0.34% | 3.27x |
| 11 | DGAI/USD | 42.843 | 0.72188 | +0.22% | 1.55x |
| 12 | TRX/USD | 42.500 | 0.286305 | +0.17% | 0.75x |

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

- Persisted scans: 5797; predictions: 55656; observations: 3500804.
- Matured sampled outcomes across 1/6/24/48h: 169407; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52513486242 · **Generation:** 5797 · **Legacy run:** 52513486242
**Main quote time:** 2026-12-29T11:47:54.010624+00:00 · **Legacy report time:** 2026-12-29T11:48:26.184631+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09526 | 88.60 | -0.21% | 0.90x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003374 | 86.35 | +0.36% | 2.12x | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 3 | VVV/USD | 38.358 | 80.68 | +0.49% | 0.62x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 4 | ZEREBRO/USD | 0.02221 | 61.83 | +0.50% | 0.55x | MODERATE 51/100 | EXTREME 94/100 | Do nothing |
| 5 | AKE/USD | 0.00039967 | 60.59 | -1.25% | 1.46x | WEAK 40/100 | VERY_HIGH 82/100 | Do nothing |
| 6 | ZAMA/USD | 0.02974 | 60.50 | -0.34% | 3.27x | MODERATE 60/100 | VERY_HIGH 73/100 | Watch |
| 7 | PROS/USD ⭐ | 0.5824 | 56.24 | +0.14% | 1.38x | STRONG 73/100 | HIGH 67/100 | Watch |
| 8 | NEAR/USD | 2.2348 | 55.74 | +0.36% | 0.19x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | PUMP/USD | 0.003503 | 50.19 | -0.37% | 1.30x | WEAK 35/100 | HIGH 61/100 | Watch |
| 10 | DGAI/USD | 0.72188 | 49.47 | +0.22% | 1.55x | STRONG 70/100 | HIGH 55/100 | Watch |
| 11 | TRX/USD | 0.286305 | 40.82 | +0.17% | 0.75x | WEAK 40/100 | VERY_HIGH 70/100 | Watch |
| 12 | KMNO/USD | 0.01828 | 39.00 | -1.35% | 0.15x | WEAK 19/100 | EXTREME 98/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PENGU/USD ⭐ | 0.003378 | 74.59 | +0.36% | 2.12x | 2309 | STRONG 100/100 | HIGH 60/100 | Consider small entry |
| 2 | PROS/USD ⭐ | 0.5824 | 66.86 | +0.14% | 1.38x | 2319 | STRONG 78/100 | HIGH 67/100 | Watch |
| 3 | GBP/USD | 1.28029 | 62.21 | +0.08% | 9.35x | 19940 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PENGU/USD, PROS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
