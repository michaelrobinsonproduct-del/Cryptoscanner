# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T08:20:14.974239+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49085986946
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 21f15dfa4aa269511e0c9194a2d72007f7c4d3d6 (atomic ledger/results publication)
**Ledger generation:** 3986 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | KAS/USD | 0.0247 | 97.083 | 68.783 | +10.86% | +2.66% | 3.82x | 28.4 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | STRONG 94/100 | HIGH 67/100 | Consider small entry | WATCH |
| 2 | XRP/USD | 0.79171 | 81.927 | 67.771 | +1.87% | -0.17% | 3.77x | 0.6 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 40.29 | 77.660 | 61.665 | +1.13% | +0.20% | 3.11x | 2.5 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 4 | ZEC/USD | 731.95 | 74.586 | 70.011 | +2.52% | -0.26% | 1.59x | 5.2 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 5 | HYPE/USD | 61.76 | 72.684 | 82.687 | +4.17% | -0.18% | 0.09x | 1.6 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | VVV/USD | 23.65 | 69.520 | 77.549 | +6.21% | -0.23% | 0.31x | 7.6 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.5358 | 68.548 | 70.550 | +2.53% | -0.03% | 0.82x | 4.3 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9968 | 67.320 | 74.804 | +5.55% | -0.05% | 0.28x | 8.0 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0489543 | 66.251 | 60.117 | +2.93% | -0.11% | 1.67x | 0.2 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | MODERATE 53/100 | HIGH 61/100 | Watch | WATCH |
| 10 | PENGU/USD | 0.003293 | 65.550 | 50.398 | +2.94% | +0.03% | 2.56x | 3.0 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 11 | ETH/USD | 1487.85 | 63.848 | 69.538 | +2.08% | -0.23% | 0.55x | 0.1 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XBT/USD | 48460.6 | 61.317 | 67.605 | +1.80% | -0.23% | 0.49x | 0.0 | 2026-12-13T08:20:05.929200+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | HYPE/USD | 82.687 | 61.76 | -0.18% | 0.09x |
| 2 | VVV/USD | 77.549 | 23.65 | -0.23% | 0.31x |
| 3 | UNI/USD | 74.804 | 3.9968 | -0.05% | 0.28x |
| 4 | NEAR/USD | 70.550 | 2.5358 | -0.03% | 0.82x |
| 5 | ZEC/USD | 70.011 | 731.95 | -0.26% | 1.59x |
| 6 | ETH/USD | 69.538 | 1487.85 | -0.23% | 0.55x |
| 7 | KAS/USD | 68.783 | 0.0247 | +2.66% | 3.82x |
| 8 | XRP/USD | 67.771 | 0.79171 | -0.17% | 3.77x |
| 9 | XBT/USD | 67.605 | 48460.6 | -0.23% | 0.49x |
| 10 | LTC/USD | 61.665 | 40.29 | +0.20% | 3.11x |
| 11 | XDG/USD | 60.117 | 0.0489543 | -0.11% | 1.67x |
| 12 | PENGU/USD | 50.398 | 0.003293 | +0.03% | 2.56x |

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

- Persisted scans: 3986; predictions: 38060; observations: 2411928.
- Matured sampled outcomes across 1/6/24/48h: 111367; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 919 (sampled only; not a success-rate estimate).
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

**Writer:** 49085986946 · **Generation:** 3986 · **Legacy run:** 49085986946
**Main quote time:** 2026-12-13T08:20:14.974239+00:00 · **Legacy report time:** 2026-12-13T08:20:51.373769+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.0247 | 97.08 | +2.66% | 3.82x | STRONG 100/100 | HIGH 67/100 | Consider small entry |
| 2 | XRP/USD | 0.79171 | 81.93 | -0.17% | 3.77x | STRONG 71/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 40.29 | 77.66 | +0.20% | 3.11x | STRONG 84/100 | HIGH 55/100 | Watch |
| 4 | ZEC/USD | 731.95 | 74.59 | -0.26% | 1.59x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 5 | HYPE/USD | 61.76 | 72.68 | -0.18% | 0.09x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 6 | VVV/USD | 23.65 | 69.52 | -0.23% | 0.31x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 7 | NEAR/USD | 2.5358 | 68.55 | -0.03% | 0.82x | WEAK 39/100 | HIGH 68/100 | Watch |
| 8 | UNI/USD | 3.9968 | 67.32 | -0.05% | 0.28x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | XDG/USD | 0.0489543 | 66.25 | -0.11% | 1.67x | MODERATE 53/100 | HIGH 61/100 | Watch |
| 10 | PENGU/USD | 0.003293 | 65.55 | +0.03% | 2.56x | STRONG 78/100 | HIGH 67/100 | Watch |
| 11 | ETH/USD | 1487.85 | 63.85 | -0.23% | 0.55x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 12 | XBT/USD | 48460.6 | 61.32 | -0.23% | 0.49x | WEAK 36/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | KAS/USD ⭐ | 0.02467 | 90.77 | +2.66% | 3.82x | 4098 | STRONG 100/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** KAS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
