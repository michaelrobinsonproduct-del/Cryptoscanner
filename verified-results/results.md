# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:03:24.775598+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52460684104
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3833c34fb97afde6a5e0db50e35afbf603b8545f (atomic ledger/results publication)
**Ledger generation:** 5763 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NEAR/USD | 2.237 | 74.712 | 62.094 | +1.40% | -0.48% | 6.30x | 5.4 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | VVV/USD | 37.273 | 73.006 | 61.190 | +1.52% | -0.44% | 2.40x | 8.9 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | GRASS/USD | 0.3078 | 67.200 | 53.810 | +4.59% | -0.32% | 6.43x | 19.5 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 4 | LINK/USD | 7.68085 | 64.168 | 52.089 | +1.32% | -0.58% | 9.30x | 3.5 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 5 | JTO/USD | 0.17283 | 58.799 | 46.332 | +2.39% | -0.51% | 2.94x | 3.5 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | TRUST/USD | 0.10186 | 55.061 | 65.679 | +7.58% | -2.65% | 1.27x | 27.5 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 825.74 | 54.647 | 61.252 | +1.07% | -0.28% | 0.48x | 2.4 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | SUI/USD | 0.5604 | 51.246 | 58.336 | +0.79% | -0.62% | 0.60x | 1.8 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 9 | ALGO/USD | 0.11008 | 50.761 | 63.814 | +3.25% | -0.77% | 0.08x | 7.3 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | TRX/USD | 0.285924 | 50.727 | 45.004 | +0.57% | -0.01% | 1.58x | 0.0 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |
| 11 | UNI/USD | 4.7318 | 45.883 | 53.872 | +2.04% | -0.55% | 0.47x | 5.3 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | PEPE/USD | 3.769e-06 | 35.716 | 38.085 | +0.40% | -0.58% | 1.05x | 2.7 | 2026-12-29T06:03:17.093323+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TRUST/USD | 65.679 | 0.10186 | -2.65% | 1.27x |
| 2 | ALGO/USD | 63.814 | 0.11008 | -0.77% | 0.08x |
| 3 | NEAR/USD | 62.094 | 2.237 | -0.48% | 6.30x |
| 4 | ZEC/USD | 61.252 | 825.74 | -0.28% | 0.48x |
| 5 | VVV/USD | 61.190 | 37.273 | -0.44% | 2.40x |
| 6 | SUI/USD | 58.336 | 0.5604 | -0.62% | 0.60x |
| 7 | UNI/USD | 53.872 | 4.7318 | -0.55% | 0.47x |
| 8 | GRASS/USD | 53.810 | 0.3078 | -0.32% | 6.43x |
| 9 | LINK/USD | 52.089 | 7.68085 | -0.58% | 9.30x |
| 10 | JTO/USD | 46.332 | 0.17283 | -0.51% | 2.94x |
| 11 | TRX/USD | 45.004 | 0.285924 | -0.01% | 1.58x |
| 12 | PEPE/USD | 38.085 | 3.769e-06 | -0.58% | 1.05x |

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

- Persisted scans: 5763; predictions: 55265; observations: 3480235.
- Matured sampled outcomes across 1/6/24/48h: 168349; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52460684104 · **Generation:** 5763 · **Legacy run:** 52460684104
**Main quote time:** 2026-12-29T06:03:24.775598+00:00 · **Legacy report time:** 2026-12-29T06:04:01.845362+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NEAR/USD | 2.237 | 74.71 | -0.48% | 6.30x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | VVV/USD | 37.273 | 73.01 | -0.44% | 2.40x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | GRASS/USD | 0.3078 | 67.20 | -0.32% | 6.43x | MODERATE 59/100 | VERY_HIGH 79/100 | Watch |
| 4 | LINK/USD | 7.68085 | 64.17 | -0.58% | 9.30x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 5 | JTO/USD | 0.17283 | 58.80 | -0.51% | 2.94x | MODERATE 59/100 | VERY_HIGH 73/100 | Watch |
| 6 | TRUST/USD | 0.10186 | 55.06 | -2.65% | 1.27x | WEAK 28/100 | VERY_HIGH 82/100 | Do nothing |
| 7 | ZEC/USD | 825.74 | 54.65 | -0.28% | 0.48x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | SUI/USD | 0.5604 | 51.25 | -0.62% | 0.60x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 9 | ALGO/USD | 0.11008 | 50.76 | -0.77% | 0.08x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | TRX/USD | 0.285924 | 50.73 | -0.01% | 1.58x | MODERATE 45/100 | HIGH 61/100 | Watch |
| 11 | UNI/USD | 4.7318 | 45.88 | -0.55% | 0.47x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | PEPE/USD | 3.769e-06 | 35.72 | -0.58% | 1.05x | WEAK 28/100 | VERY_HIGH 73/100 | Do nothing |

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
