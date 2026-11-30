# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-11-30T02:09:25.021235+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46338608593
**Source SHA:** 858c8bc8ec5d7641ddb39cacd8aca91719f855b1
**Previous ledger commit:** 92d21f442c3555736fd370bfaaa2351c90911452 (atomic ledger/results publication)
**Ledger generation:** 2383 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 764.67 | 57.147 | 65.871 | +1.90% | -0.27% | 0.26x | 4.8 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 2 | XMR/USD | 408.87 | 55.848 | 51.681 | +0.28% | +0.53% | 1.15x | 10.5 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | MODERATE 58/100 | HIGH 68/100 | Watch | WATCH |
| 3 | SENT/USD | 0.024428 | 42.311 | 45.602 | +2.40% | -1.59% | 1.47x | 4.5 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 4 | PEPE/USD | 3.508e-06 | 40.997 | 51.433 | +1.07% | -0.42% | 0.17x | 5.7 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | QNT/USD | 136.57 | 39.830 | 37.439 | +0.39% | -0.30% | 1.39x | 5.9 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 40/100 | HIGH 61/100 | Watch | WATCH |
| 6 | PONS/USD | 0.1207 | 36.031 | 29.960 | +0.92% | -1.07% | 2.14x | 16.6 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | FUN/USD | 0.01141 | 35.249 | 35.639 | +1.06% | +0.44% | 0.74x | 8.8 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | XTZ/USD | 0.22624 | 34.219 | 38.646 | +2.20% | -0.95% | 1.03x | 15.5 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 22/100 | EXTREME 86/100 | Do nothing | WATCH |
| 9 | XCN/USD | 0.00299 | 29.284 | 30.457 | +1.70% | +0.67% | 0.55x | 33.6 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 35/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | BAT/USD | 0.07377 | 28.793 | 29.904 | +0.33% | +0.10% | 0.84x | 6.8 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing | WATCH |
| 11 | WIF/USD | 0.1371 | 23.961 | 24.299 | +0.44% | +0.15% | 0.89x | 21.9 | 2026-11-30T02:09:17.964082+00:00 | Not calibrated | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 65.871 | 764.67 | -0.27% | 0.26x |
| 2 | XMR/USD | 51.681 | 408.87 | +0.53% | 1.15x |
| 3 | PEPE/USD | 51.433 | 3.508e-06 | -0.42% | 0.17x |
| 4 | SENT/USD | 45.602 | 0.024428 | -1.59% | 1.47x |
| 5 | XTZ/USD | 38.646 | 0.22624 | -0.95% | 1.03x |
| 6 | QNT/USD | 37.439 | 136.57 | -0.30% | 1.39x |
| 7 | FUN/USD | 35.639 | 0.01141 | +0.44% | 0.74x |
| 8 | XCN/USD | 30.457 | 0.00299 | +0.67% | 0.55x |
| 9 | PONS/USD | 29.960 | 0.1207 | -1.07% | 2.14x |
| 10 | BAT/USD | 29.904 | 0.07377 | +0.10% | 0.84x |
| 11 | WIF/USD | 24.299 | 0.1371 | +0.15% | 0.89x |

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

- Persisted scans: 2383; predictions: 20948; observations: 1443661.
- Matured sampled outcomes across 1/6/24/48h: 53693; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 177 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 13; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46338608593 · **Generation:** 2383 · **Legacy run:** 46338608593
**Main quote time:** 2026-11-30T02:09:25.021235+00:00 · **Legacy report time:** 2026-11-30T02:10:21.460463+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 764.67 | 57.15 | -0.27% | 0.26x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 2 | XMR/USD | 408.87 | 55.85 | +0.53% | 1.15x | MODERATE 58/100 | HIGH 68/100 | Watch |
| 3 | SENT/USD | 0.024428 | 42.31 | -1.59% | 1.47x | WEAK 41/100 | VERY_HIGH 77/100 | Do nothing |
| 4 | PEPE/USD | 3.508e-06 | 41.00 | -0.42% | 0.17x | WEAK 25/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | QNT/USD | 136.57 | 39.83 | -0.30% | 1.39x | WEAK 40/100 | HIGH 61/100 | Watch |
| 6 | PONS/USD | 0.1207 | 36.03 | -1.07% | 2.14x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 7 | FUN/USD | 0.01141 | 35.25 | +0.44% | 0.74x | MODERATE 48/100 | VERY_HIGH 75/100 | Watch |
| 8 | XTZ/USD | 0.22624 | 34.22 | -0.95% | 1.03x | WEAK 22/100 | EXTREME 86/100 | Do nothing |
| 9 | XCN/USD | 0.00299 | 29.28 | +0.67% | 0.55x | WEAK 35/100 | EXTREME 87/100 | Do nothing |
| 10 | BAT/USD | 0.07377 | 28.79 | +0.10% | 0.84x | WEAK 34/100 | VERY_HIGH 74/100 | Do nothing |
| 11 | WIF/USD | 0.1371 | 23.96 | +0.15% | 0.89x | WEAK 22/100 | VERY_HIGH 79/100 | Do nothing |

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
