# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T02:08:52.643725+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52659756090
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 32254b9bac481850141078d50abce3a88064aa38 (atomic ledger/results publication)
**Ledger generation:** 5881 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09347 | 78.352 | 79.954 | +4.34% | -0.24% | 0.96x | 3.2 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 2 | ZAMA/USD | 0.03261 | 76.095 | 72.103 | +6.08% | +1.34% | 0.73x | 6.1 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 3 | STRK/USD | 0.06127 | 70.275 | 68.359 | +4.41% | +1.07% | 0.65x | 16.3 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | MODERATE 60/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | VVV/USD | 36.521 | 66.817 | 68.044 | +2.43% | +1.01% | 0.37x | 8.0 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.0414 | 56.681 | 55.265 | +1.45% | -0.02% | 1.15x | 2.4 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 38/100 | HIGH 68/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.3062 | 53.716 | 61.247 | +1.17% | -0.39% | 0.44x | 3.9 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 870.25 | 52.006 | 57.941 | +0.63% | -0.08% | 0.44x | 2.9 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PENGU/USD | 0.003329 | 50.520 | 49.533 | +1.59% | -0.18% | 1.19x | 9.0 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XMR/USD | 397.37 | 45.897 | 43.761 | +0.31% | -0.11% | 1.27x | 4.3 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 33/100 | HIGH 61/100 | Do nothing | WATCH |
| 10 | TAO/USD | 178.5638 | 44.641 | 56.753 | +0.81% | -1.24% | 0.41x | 7.8 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 11 | AAVE/USD | 90.92 | 34.431 | 37.788 | +0.38% | -0.12% | 0.72x | 5.5 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PONS/USD | 0.1225 | 31.594 | 26.247 | +0.49% | +0.00% | 1.53x | 16.4 | 2026-12-30T02:08:44.910885+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 73/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 79.954 | 0.09347 | -0.24% | 0.96x |
| 2 | ZAMA/USD | 72.103 | 0.03261 | +1.34% | 0.73x |
| 3 | STRK/USD | 68.359 | 0.06127 | +1.07% | 0.65x |
| 4 | VVV/USD | 68.044 | 36.521 | +1.01% | 0.37x |
| 5 | NEAR/USD | 61.247 | 2.3062 | -0.39% | 0.44x |
| 6 | ZEC/USD | 57.941 | 870.25 | -0.08% | 0.44x |
| 7 | TAO/USD | 56.753 | 178.5638 | -1.24% | 0.41x |
| 8 | NIGHT/USD | 55.265 | 0.0414 | -0.02% | 1.15x |
| 9 | PENGU/USD | 49.533 | 0.003329 | -0.18% | 1.19x |
| 10 | XMR/USD | 43.761 | 397.37 | -0.11% | 1.27x |
| 11 | AAVE/USD | 37.788 | 90.92 | -0.12% | 0.72x |
| 12 | PONS/USD | 26.247 | 0.1225 | +0.00% | 1.53x |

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

- Persisted scans: 5881; predictions: 56606; observations: 3551587.
- Matured sampled outcomes across 1/6/24/48h: 172466; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1155 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 11; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52659756090 · **Generation:** 5881 · **Legacy run:** 52659756090
**Main quote time:** 2026-12-30T02:08:52.643725+00:00 · **Legacy report time:** 2026-12-30T02:09:30.537328+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09347 | 78.35 | -0.24% | 0.96x | WEAK 44/100 | HIGH 68/100 | Watch |
| 2 | ZAMA/USD | 0.03261 | 76.09 | +1.34% | 0.73x | MODERATE 68/100 | VERY_HIGH 75/100 | Watch |
| 3 | STRK/USD | 0.06127 | 70.28 | +1.07% | 0.65x | MODERATE 60/100 | VERY_HIGH 76/100 | Watch |
| 4 | VVV/USD | 36.521 | 66.82 | +1.01% | 0.37x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 5 | NIGHT/USD | 0.0414 | 56.68 | -0.02% | 1.15x | WEAK 38/100 | HIGH 68/100 | Watch |
| 6 | NEAR/USD | 2.3062 | 53.72 | -0.39% | 0.44x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | ZEC/USD | 870.25 | 52.01 | -0.08% | 0.44x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PENGU/USD | 0.003329 | 50.52 | -0.18% | 1.19x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | XMR/USD | 397.37 | 45.90 | -0.11% | 1.27x | WEAK 33/100 | HIGH 61/100 | Do nothing |
| 10 | TAO/USD | 178.5638 | 44.64 | -1.24% | 0.41x | WEAK 27/100 | VERY_HIGH 80/100 | Do nothing |
| 11 | AAVE/USD | 90.92 | 34.43 | -0.12% | 0.72x | WEAK 22/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PONS/USD | 0.1225 | 31.59 | +0.00% | 1.53x | MODERATE 46/100 | VERY_HIGH 73/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.71752 | 37.28 | +0.16% | 1.03x | 40810 | WEAK 44/100 | HIGH 62/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
