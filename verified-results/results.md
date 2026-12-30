# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T10:35:08.640861+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52731115949
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 4ee44995005994b475140af9864398f838ad20df (atomic ledger/results publication)
**Ledger generation:** 5929 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | STRK/USD | 0.06553 | 105.014 | 91.354 | +11.67% | +2.18% | 1.27x | 12.2 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 943.61 | 101.781 | 98.304 | +9.11% | +0.61% | 1.04x | 3.4 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.04424 | 100.212 | 98.870 | +8.40% | -0.02% | 1.15x | 2.3 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | MODERATE 60/100 | HIGH 68/100 | Watch | WATCH |
| 4 | ALGO/USD | 0.12092 | 94.687 | 94.452 | +6.41% | +0.92% | 0.56x | 10.8 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | CC/USD | 0.09786 | 93.983 | 94.888 | +9.24% | +0.54% | 0.64x | 8.2 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | PENGU/USD | 0.003564 | 92.251 | 94.275 | +8.76% | +0.11% | 0.74x | 5.6 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3723 | 79.677 | 81.390 | +4.07% | +0.56% | 0.55x | 4.2 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | STRONG 70/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ENA/USD | 0.1249 | 75.295 | 74.569 | +6.93% | +0.56% | 0.79x | 16.0 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | MODERATE 63/100 | HIGH 68/100 | Watch | WATCH |
| 9 | DASH/USD | 31.155 | 74.549 | 83.939 | +6.68% | -1.60% | 0.86x | 10.9 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 10 | VVV/USD | 36.712 | 70.454 | 71.407 | +2.97% | +0.78% | 0.51x | 8.7 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | MODERATE 65/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | ETH/USD | 1570.87 | 63.118 | 70.771 | +2.26% | -0.18% | 0.32x | 0.1 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 48531.3 | 62.125 | 62.399 | +1.06% | -0.14% | 1.04x | 0.0 | 2026-12-30T10:35:00.649156+00:00 | Not calibrated | WEAK 41/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 98.870 | 0.04424 | -0.02% | 1.15x |
| 2 | ZEC/USD | 98.304 | 943.61 | +0.61% | 1.04x |
| 3 | CC/USD | 94.888 | 0.09786 | +0.54% | 0.64x |
| 4 | ALGO/USD | 94.452 | 0.12092 | +0.92% | 0.56x |
| 5 | PENGU/USD | 94.275 | 0.003564 | +0.11% | 0.74x |
| 6 | STRK/USD | 91.354 | 0.06553 | +2.18% | 1.27x |
| 7 | DASH/USD | 83.939 | 31.155 | -1.60% | 0.86x |
| 8 | NEAR/USD | 81.390 | 2.3723 | +0.56% | 0.55x |
| 9 | ENA/USD | 74.569 | 0.1249 | +0.56% | 0.79x |
| 10 | VVV/USD | 71.407 | 36.712 | +0.78% | 0.51x |
| 11 | ETH/USD | 70.771 | 1570.87 | -0.18% | 0.32x |
| 12 | XBT/USD | 62.399 | 48531.3 | -0.14% | 1.04x |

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

- Persisted scans: 5929; predictions: 57178; observations: 3580595.
- Matured sampled outcomes across 1/6/24/48h: 174313; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52731115949 · **Generation:** 5929 · **Legacy run:** 52731115949
**Main quote time:** 2026-12-30T10:35:08.640861+00:00 · **Legacy report time:** 2026-12-30T10:35:49.334523+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | STRK/USD ⭐ | 0.06553 | 105.01 | +2.18% | 1.27x | STRONG 90/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD ⭐ | 943.61 | 101.78 | +0.61% | 1.04x | STRONG 95/100 | HIGH 62/100 | Watch |
| 3 | NIGHT/USD | 0.04424 | 100.21 | -0.02% | 1.15x | MODERATE 60/100 | HIGH 68/100 | Watch |
| 4 | ALGO/USD | 0.12092 | 94.69 | +0.92% | 0.56x | STRONG 72/100 | VERY_HIGH 76/100 | Watch |
| 5 | CC/USD | 0.09786 | 93.98 | +0.54% | 0.64x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 6 | PENGU/USD | 0.003564 | 92.25 | +0.11% | 0.74x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |
| 7 | NEAR/USD | 2.3723 | 79.68 | +0.56% | 0.55x | STRONG 70/100 | VERY_HIGH 70/100 | Watch |
| 8 | ENA/USD | 0.1249 | 75.30 | +0.56% | 0.79x | MODERATE 63/100 | HIGH 68/100 | Watch |
| 9 | DASH/USD | 31.155 | 74.55 | -1.60% | 0.86x | WEAK 37/100 | VERY_HIGH 78/100 | Do nothing |
| 10 | VVV/USD | 36.712 | 70.45 | +0.78% | 0.51x | MODERATE 65/100 | VERY_HIGH 70/100 | Watch |
| 11 | ETH/USD | 1570.87 | 63.12 | -0.18% | 0.32x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 48531.3 | 62.13 | -0.14% | 1.04x | WEAK 41/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD ⭐ | 943.61 | 97.55 | +0.61% | 1.04x | 59629 | STRONG 94/100 | HIGH 62/100 | Watch |
| 2 | STRK/USD ⭐ | 0.06552 | 91.12 | +2.18% | 1.27x | 13839 | STRONG 86/100 | HIGH 61/100 | Watch |
| 3 | INJ/USD | 5.125 | 89.66 | +0.22% | 12.55x | 3630 | STRONG 100/100 | HIGH 60/100 | Consider small entry |

**Same-run overlap:** STRK/USD, ZEC/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
