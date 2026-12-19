# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T19:47:00.578033+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50530992985
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6506818c63534b7f6e58f08391fcd7fe6b06b169 (atomic ledger/results publication)
**Ledger generation:** 4711 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 177.0805 | 110.319 | 96.828 | +7.83% | -0.30% | 2.61x | 6.3 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | LTC/USD | 43.61 | 98.028 | 84.514 | +4.38% | -0.30% | 9.77x | 2.3 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | STRONG 79/100 | HIGH 61/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03826 | 89.124 | 89.290 | +6.63% | -0.16% | 1.06x | 2.6 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | MODERATE 55/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.16e-06 | 88.424 | 86.931 | +5.08% | +0.02% | 1.14x | 7.2 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | MODERATE 69/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ENA/USD | 0.1286 | 86.633 | 90.485 | +6.90% | +0.70% | 0.26x | 7.8 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | STRONG 73/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6025 | 82.776 | 68.273 | +2.01% | -0.10% | 5.92x | 1.7 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | STRONG 71/100 | HIGH 61/100 | Watch | WATCH |
| 7 | NEAR/USD | 2.3901 | 75.816 | 59.809 | +1.53% | +0.20% | 6.64x | 2.9 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 8 | WLD/USD | 0.2599 | 75.335 | 83.139 | +10.78% | +0.19% | 0.12x | 7.7 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | XMR/USD | 371.46 | 74.613 | 77.879 | +3.77% | -0.27% | 0.81x | 7.0 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | WEAK 42/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0497462 | 73.547 | 74.863 | +3.88% | +0.06% | 0.84x | 1.6 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | MODERATE 57/100 | HIGH 62/100 | Watch | WATCH |
| 11 | SOL/USD | 59.83 | 72.737 | 80.130 | +3.71% | -0.07% | 0.29x | 1.7 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | PUMP/USD | 0.002883 | 72.353 | 79.027 | +5.10% | -0.69% | 0.68x | 3.5 | 2026-12-19T19:46:54.297705+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.828 | 177.0805 | -0.30% | 2.61x |
| 2 | ENA/USD | 90.485 | 0.1286 | +0.70% | 0.26x |
| 3 | NIGHT/USD | 89.290 | 0.03826 | -0.16% | 1.06x |
| 4 | PEPE/USD | 86.931 | 4.16e-06 | +0.02% | 1.14x |
| 5 | LTC/USD | 84.514 | 43.61 | -0.30% | 9.77x |
| 6 | WLD/USD | 83.139 | 0.2599 | +0.19% | 0.12x |
| 7 | SOL/USD | 80.130 | 59.83 | -0.07% | 0.29x |
| 8 | PUMP/USD | 79.027 | 0.002883 | -0.69% | 0.68x |
| 9 | XMR/USD | 77.879 | 371.46 | -0.27% | 0.81x |
| 10 | XDG/USD | 74.863 | 0.0497462 | +0.06% | 0.84x |
| 11 | SUI/USD | 68.273 | 0.6025 | -0.10% | 5.92x |
| 12 | NEAR/USD | 59.809 | 2.3901 | +0.20% | 6.64x |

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

- Persisted scans: 4711; predictions: 46396; observations: 2846733.
- Matured sampled outcomes across 1/6/24/48h: 136750; gap abstentions: 44870. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50530992985 · **Generation:** 4711 · **Legacy run:** 50530992985
**Main quote time:** 2026-12-19T19:47:00.578033+00:00 · **Legacy report time:** 2026-12-19T19:47:32.070488+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 177.0805 | 110.32 | -0.30% | 2.61x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | LTC/USD | 43.61 | 98.03 | -0.30% | 9.77x | STRONG 79/100 | HIGH 61/100 | Watch |
| 3 | NIGHT/USD | 0.03826 | 89.12 | -0.16% | 1.06x | MODERATE 55/100 | HIGH 68/100 | Watch |
| 4 | PEPE/USD | 4.16e-06 | 88.42 | +0.02% | 1.14x | MODERATE 69/100 | HIGH 62/100 | Watch |
| 5 | ENA/USD | 0.1286 | 86.63 | +0.70% | 0.26x | STRONG 73/100 | VERY_HIGH 70/100 | Watch |
| 6 | SUI/USD | 0.6025 | 82.78 | -0.10% | 5.92x | STRONG 71/100 | HIGH 61/100 | Watch |
| 7 | NEAR/USD | 2.3901 | 75.82 | +0.20% | 6.64x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 8 | WLD/USD | 0.2599 | 75.33 | +0.19% | 0.12x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 9 | XMR/USD | 371.46 | 74.61 | -0.27% | 0.81x | WEAK 42/100 | HIGH 68/100 | Watch |
| 10 | XDG/USD | 0.0497462 | 73.55 | +0.06% | 0.84x | MODERATE 57/100 | HIGH 62/100 | Watch |
| 11 | SOL/USD | 59.83 | 72.74 | -0.07% | 0.29x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |
| 12 | PUMP/USD | 0.002883 | 72.35 | -0.69% | 0.68x | WEAK 41/100 | VERY_HIGH 76/100 | Watch |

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
