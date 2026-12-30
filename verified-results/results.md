# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:44:42.285400+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52782927331
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 27417af57b7868fb8284b0c09760064d0997030c (atomic ledger/results publication)
**Ledger generation:** 5958 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.4189 | 109.659 | 96.361 | +6.12% | -0.34% | 2.99x | 2.9 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 936.43 | 101.735 | 97.436 | +8.28% | -0.87% | 1.86x | 5.1 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | UNI/USD | 4.7686 | 85.645 | 89.713 | +5.66% | -0.69% | 0.94x | 5.7 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ETH/USD | 1569.54 | 82.575 | 69.496 | +2.17% | -0.38% | 2.83x | 1.4 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 5 | PENGU/USD | 0.00351 | 82.017 | 90.597 | +7.11% | -0.48% | 0.38x | 5.7 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | CC/USD | 0.0946 | 80.736 | 90.808 | +5.60% | -1.10% | 0.54x | 5.3 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 7 | ENA/USD | 0.1244 | 80.656 | 75.809 | +6.51% | +0.08% | 1.44x | 16.1 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.11854 | 80.379 | 81.805 | +4.31% | -0.46% | 1.09x | 6.8 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | MODERATE 50/100 | HIGH 68/100 | Watch | WATCH |
| 9 | NIGHT/USD | 0.04234 | 71.864 | 80.064 | +3.75% | -0.26% | 0.31x | 2.4 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | OP/USD | 0.06486 | 67.665 | 71.046 | +6.05% | -0.29% | 0.81x | 7.7 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5307 | 64.609 | 50.546 | +2.39% | -0.19% | 11.93x | 3.8 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | MODERATE 62/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XBT/USD | 48649.5 | 63.815 | 64.122 | +1.30% | -0.08% | 1.01x | 0.0 | 2026-12-30T15:44:35.960024+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.436 | 936.43 | -0.87% | 1.86x |
| 2 | NEAR/USD | 96.361 | 2.4189 | -0.34% | 2.99x |
| 3 | CC/USD | 90.808 | 0.0946 | -1.10% | 0.54x |
| 4 | PENGU/USD | 90.597 | 0.00351 | -0.48% | 0.38x |
| 5 | UNI/USD | 89.713 | 4.7686 | -0.69% | 0.94x |
| 6 | ALGO/USD | 81.805 | 0.11854 | -0.46% | 1.09x |
| 7 | NIGHT/USD | 80.064 | 0.04234 | -0.26% | 0.31x |
| 8 | ENA/USD | 75.809 | 0.1244 | +0.08% | 1.44x |
| 9 | OP/USD | 71.046 | 0.06486 | -0.29% | 0.81x |
| 10 | ETH/USD | 69.496 | 1569.54 | -0.38% | 2.83x |
| 11 | XBT/USD | 64.122 | 48649.5 | -0.08% | 1.01x |
| 12 | DOT/USD | 50.546 | 0.5307 | -0.19% | 11.93x |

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

- Persisted scans: 5958; predictions: 57526; observations: 3598121.
- Matured sampled outcomes across 1/6/24/48h: 175447; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 3; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52782927331 · **Generation:** 5958 · **Legacy run:** 52782927331
**Main quote time:** 2026-12-30T15:44:42.285400+00:00 · **Legacy report time:** 2026-12-30T15:45:17.334837+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.4189 | 109.66 | -0.34% | 2.99x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 936.43 | 101.73 | -0.87% | 1.86x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | UNI/USD | 4.7686 | 85.64 | -0.69% | 0.94x | MODERATE 48/100 | HIGH 68/100 | Watch |
| 4 | ETH/USD | 1569.54 | 82.57 | -0.38% | 2.83x | STRONG 71/100 | HIGH 61/100 | Watch |
| 5 | PENGU/USD | 0.00351 | 82.02 | -0.48% | 0.38x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 6 | CC/USD | 0.0946 | 80.74 | -1.10% | 0.54x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 7 | ENA/USD | 0.1244 | 80.66 | +0.08% | 1.44x | STRONG 70/100 | HIGH 61/100 | Watch |
| 8 | ALGO/USD ⭐ | 0.11854 | 80.38 | -0.46% | 1.09x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 9 | NIGHT/USD | 0.04234 | 71.86 | -0.26% | 0.31x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 10 | OP/USD | 0.06486 | 67.67 | -0.29% | 0.81x | WEAK 39/100 | VERY_HIGH 73/100 | Watch |
| 11 | DOT/USD | 0.5307 | 64.61 | -0.19% | 11.93x | MODERATE 62/100 | HIGH 66/100 | Watch |
| 12 | XBT/USD | 48649.5 | 63.81 | -0.08% | 1.01x | WEAK 42/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11864 | 87.46 | +0.19% | 1.47x | 15290 | STRONG 84/100 | HIGH 61/100 | Watch |

**Same-run overlap:** ALGO/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
