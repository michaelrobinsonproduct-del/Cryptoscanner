# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-13T10:41:17.106965+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49098965985
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 55d94fa016be1c69ad60277f79b87af21fca1957 (atomic ledger/results publication)
**Ledger generation:** 3996 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 721.71 | 71.420 | 60.769 | +1.08% | -0.10% | 2.12x | 3.6 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ICNT/USD | 0.3071 | 70.541 | 71.754 | +8.44% | +0.13% | 0.81x | 16.3 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 3 | HYPE/USD | 60.81 | 68.433 | 72.124 | +2.56% | -0.07% | 0.66x | 1.6 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | KAS/USD | 0.02468 | 68.003 | 73.077 | +10.77% | +0.00% | 0.49x | 20.3 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 44/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 5 | UNI/USD | 3.968 | 67.472 | 70.251 | +4.79% | -0.10% | 0.77x | 6.3 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 39/100 | HIGH 68/100 | Watch | WATCH |
| 6 | PIEVERSE/USD | 4.584 | 67.367 | 62.632 | +7.40% | +1.01% | 0.97x | 30.6 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 7 | VVV/USD | 23.428 | 66.173 | 69.146 | +5.21% | -0.11% | 0.76x | 10.2 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 8 | XRP/USD | 0.78138 | 64.283 | 58.591 | +0.54% | -0.24% | 1.69x | 0.4 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | MODERATE 52/100 | HIGH 61/100 | Watch | WATCH |
| 9 | LTC/USD | 40.35 | 63.315 | 61.481 | +1.28% | +0.15% | 1.11x | 5.0 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 10 | NEAR/USD | 2.5131 | 59.757 | 63.908 | +1.61% | -0.19% | 0.68x | 4.8 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XMR/USD | 345.41 | 59.291 | 50.867 | +0.26% | +0.25% | 1.72x | 8.1 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 12 | SOL/USD | 57.62 | 59.208 | 59.762 | +0.93% | -0.35% | 1.12x | 3.5 | 2026-12-13T10:41:10.799089+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | KAS/USD | 73.077 | 0.02468 | +0.00% | 0.49x |
| 2 | HYPE/USD | 72.124 | 60.81 | -0.07% | 0.66x |
| 3 | ICNT/USD | 71.754 | 0.3071 | +0.13% | 0.81x |
| 4 | UNI/USD | 70.251 | 3.968 | -0.10% | 0.77x |
| 5 | VVV/USD | 69.146 | 23.428 | -0.11% | 0.76x |
| 6 | NEAR/USD | 63.908 | 2.5131 | -0.19% | 0.68x |
| 7 | PIEVERSE/USD | 62.632 | 4.584 | +1.01% | 0.97x |
| 8 | LTC/USD | 61.481 | 40.35 | +0.15% | 1.11x |
| 9 | ZEC/USD | 60.769 | 721.71 | -0.10% | 2.12x |
| 10 | SOL/USD | 59.762 | 57.62 | -0.35% | 1.12x |
| 11 | XRP/USD | 58.591 | 0.78138 | -0.24% | 1.69x |
| 12 | XMR/USD | 50.867 | 345.41 | +0.25% | 1.72x |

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

- Persisted scans: 3996; predictions: 38180; observations: 2417948.
- Matured sampled outcomes across 1/6/24/48h: 111859; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 934 (sampled only; not a success-rate estimate).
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

**Writer:** 49098965985 · **Generation:** 3996 · **Legacy run:** 49098965985
**Main quote time:** 2026-12-13T10:41:17.106965+00:00 · **Legacy report time:** 2026-12-13T10:42:06.472375+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 721.71 | 71.42 | -0.10% | 2.12x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 2 | ICNT/USD | 0.3071 | 70.54 | +0.13% | 0.81x | MODERATE 50/100 | VERY_HIGH 73/100 | Watch |
| 3 | HYPE/USD | 60.81 | 68.43 | -0.07% | 0.66x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 4 | KAS/USD | 0.02468 | 68.00 | +0.00% | 0.49x | WEAK 44/100 | VERY_HIGH 82/100 | Watch |
| 5 | UNI/USD | 3.968 | 67.47 | -0.10% | 0.77x | WEAK 39/100 | HIGH 68/100 | Watch |
| 6 | PIEVERSE/USD | 4.584 | 67.37 | +1.01% | 0.97x | MODERATE 54/100 | VERY_HIGH 79/100 | Watch |
| 7 | VVV/USD | 23.428 | 66.17 | -0.11% | 0.76x | WEAK 33/100 | VERY_HIGH 74/100 | Do nothing |
| 8 | XRP/USD | 0.78138 | 64.28 | -0.24% | 1.69x | MODERATE 52/100 | HIGH 61/100 | Watch |
| 9 | LTC/USD | 40.35 | 63.31 | +0.15% | 1.11x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 10 | NEAR/USD | 2.5131 | 59.76 | -0.19% | 0.68x | WEAK 35/100 | VERY_HIGH 76/100 | Watch |
| 11 | XMR/USD | 345.41 | 59.29 | +0.25% | 1.72x | STRONG 75/100 | HIGH 55/100 | Watch |
| 12 | SOL/USD | 57.62 | 59.21 | -0.35% | 1.12x | WEAK 40/100 | HIGH 68/100 | Watch |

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
