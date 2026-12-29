# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T07:42:51.775645+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52474637467
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 99dfe88e4515867819059916e91e4eeade266977 (atomic ledger/results publication)
**Ledger generation:** 5773 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | AKE/USD | 0.00040986 | 72.114 | 59.128 | +10.24% | -0.40% | 2.89x | 35.9 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 78/100 | Watch | WATCH |
| 2 | VVV/USD | 37.996 | 67.932 | 72.161 | +3.49% | +0.49% | 0.33x | 14.5 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | NEAR/USD | 2.2123 | 60.394 | 52.420 | +0.28% | -0.07% | 1.83x | 9.0 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 50/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TRUST/USD | 0.09826 | 48.487 | 53.013 | +3.78% | +0.34% | 0.38x | 13.2 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 5 | ALGO/USD | 0.10762 | 47.691 | 43.647 | +0.95% | -1.23% | 2.02x | 16.7 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing | WATCH |
| 6 | ZAMA/USD | 0.02978 | 44.798 | 49.452 | +2.90% | -0.07% | 0.57x | 3.4 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | WEAK 27/100 | EXTREME 88/100 | Do nothing | WATCH |
| 7 | TRX/USD | 0.285853 | 41.383 | 40.602 | +0.55% | +0.04% | 1.06x | 1.7 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | MODERATE 46/100 | HIGH 62/100 | Watch | WATCH |
| 8 | HBAR/USD | 0.0457 | 32.314 | 40.887 | +0.57% | -0.61% | 0.45x | 6.6 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | PENGU/USD | 0.003212 | 31.446 | 38.883 | +1.29% | +0.03% | 0.24x | 6.2 | 2026-12-29T07:42:43.393101+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 75/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.161 | 37.996 | +0.49% | 0.33x |
| 2 | AKE/USD | 59.128 | 0.00040986 | -0.40% | 2.89x |
| 3 | TRUST/USD | 53.013 | 0.09826 | +0.34% | 0.38x |
| 4 | NEAR/USD | 52.420 | 2.2123 | -0.07% | 1.83x |
| 5 | ZAMA/USD | 49.452 | 0.02978 | -0.07% | 0.57x |
| 6 | ALGO/USD | 43.647 | 0.10762 | -1.23% | 2.02x |
| 7 | HBAR/USD | 40.887 | 0.0457 | -0.61% | 0.45x |
| 8 | TRX/USD | 40.602 | 0.285853 | +0.04% | 1.06x |
| 9 | PENGU/USD | 38.883 | 0.003212 | +0.03% | 0.24x |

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

- Persisted scans: 5773; predictions: 55379; observations: 3486285.
- Matured sampled outcomes across 1/6/24/48h: 168608; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1141 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 15; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52474637467 · **Generation:** 5773 · **Legacy run:** 52474637467
**Main quote time:** 2026-12-29T07:42:51.775645+00:00 · **Legacy report time:** 2026-12-29T07:43:25.613998+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | AKE/USD | 0.00040986 | 72.11 | -0.40% | 2.89x | MODERATE 51/100 | VERY_HIGH 78/100 | Watch |
| 2 | VVV/USD | 37.996 | 67.93 | +0.49% | 0.33x | MODERATE 59/100 | VERY_HIGH 76/100 | Watch |
| 3 | NEAR/USD | 2.2123 | 60.39 | -0.07% | 1.83x | MODERATE 50/100 | HIGH 61/100 | Watch |
| 4 | TRUST/USD | 0.09826 | 48.49 | +0.34% | 0.38x | MODERATE 49/100 | VERY_HIGH 81/100 | Watch |
| 5 | ALGO/USD | 0.10762 | 47.69 | -1.23% | 2.02x | MODERATE 49/100 | VERY_HIGH 71/100 | Do nothing |
| 6 | ZAMA/USD | 0.02978 | 44.80 | -0.07% | 0.57x | WEAK 27/100 | EXTREME 88/100 | Do nothing |
| 7 | TRX/USD | 0.285853 | 41.38 | +0.04% | 1.06x | MODERATE 46/100 | HIGH 62/100 | Watch |
| 8 | HBAR/USD | 0.0457 | 32.31 | -0.61% | 0.45x | WEAK 21/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | PENGU/USD | 0.003212 | 31.45 | +0.03% | 0.24x | WEAK 36/100 | VERY_HIGH 75/100 | Watch |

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
