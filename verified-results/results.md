# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T06:32:49.656442+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52464759646
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** d66e32debc5d3e614f2eb3e5f3f10b7adb2eec93 (atomic ledger/results publication)
**Ledger generation:** 5766 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 37.79 | 73.133 | 72.035 | +2.93% | +0.45% | 0.89x | 6.9 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 67/100 | HIGH 62/100 | Watch | WATCH |
| 2 | ZEC/USD | 824.97 | 72.904 | 59.863 | +0.97% | -0.39% | 3.08x | 3.9 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ALGO/USD | 0.1102 | 70.181 | 62.519 | +3.37% | -0.04% | 1.78x | 11.8 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04633 | 67.266 | 52.806 | +1.96% | -0.11% | 2.80x | 4.3 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 64/100 | HIGH 61/100 | Watch | WATCH |
| 5 | TAO/USD | 177.9601 | 61.057 | 54.204 | +0.42% | -0.32% | 1.85x | 7.5 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5614 | 59.757 | 59.712 | +0.97% | -0.11% | 1.06x | 1.8 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.0297 | 59.688 | 47.731 | +2.63% | +0.24% | 2.08x | 3.4 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | STRONG 85/100 | HIGH 67/100 | Watch | WATCH |
| 8 | TRX/USD | 0.286035 | 59.630 | 45.285 | +0.61% | -0.13% | 2.87x | 0.8 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | MODERATE 60/100 | HIGH 61/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.232 | 49.845 | 61.394 | +1.17% | -0.84% | 0.26x | 3.6 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | BCH/USD | 185.23 | 46.306 | 43.511 | +0.80% | -0.27% | 1.41x | 2.7 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | WEAK 43/100 | HIGH 61/100 | Watch | WATCH |
| 11 | LINK/USD | 7.66765 | 43.592 | 50.743 | +1.14% | -0.23% | 0.40x | 4.3 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | TRUST/USD | 0.09839 | 42.231 | 54.133 | +3.92% | -1.31% | 0.46x | 13.2 | 2026-12-29T06:32:40.696130+00:00 | Not calibrated | WEAK 21/100 | EXTREME 91/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 72.035 | 37.79 | +0.45% | 0.89x |
| 2 | ALGO/USD | 62.519 | 0.1102 | -0.04% | 1.78x |
| 3 | NEAR/USD | 61.394 | 2.232 | -0.84% | 0.26x |
| 4 | ZEC/USD | 59.863 | 824.97 | -0.39% | 3.08x |
| 5 | SUI/USD | 59.712 | 0.5614 | -0.11% | 1.06x |
| 6 | TAO/USD | 54.204 | 177.9601 | -0.32% | 1.85x |
| 7 | TRUST/USD | 54.133 | 0.09839 | -1.31% | 0.46x |
| 8 | HBAR/USD | 52.806 | 0.04633 | -0.11% | 2.80x |
| 9 | LINK/USD | 50.743 | 7.66765 | -0.23% | 0.40x |
| 10 | ZAMA/USD | 47.731 | 0.0297 | +0.24% | 2.08x |
| 11 | TRX/USD | 45.285 | 0.286035 | -0.13% | 2.87x |
| 12 | BCH/USD | 43.511 | 185.23 | -0.27% | 1.41x |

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

- Persisted scans: 5766; predictions: 55301; observations: 3482050.
- Matured sampled outcomes across 1/6/24/48h: 168430; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1140 (sampled only; not a success-rate estimate).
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

**Writer:** 52464759646 · **Generation:** 5766 · **Legacy run:** 52464759646
**Main quote time:** 2026-12-29T06:32:49.656442+00:00 · **Legacy report time:** 2026-12-29T06:33:22.507087+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 37.79 | 73.13 | +0.45% | 0.89x | MODERATE 67/100 | HIGH 62/100 | Watch |
| 2 | ZEC/USD | 824.97 | 72.90 | -0.39% | 3.08x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ALGO/USD | 0.1102 | 70.18 | -0.04% | 1.78x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 4 | HBAR/USD | 0.04633 | 67.27 | -0.11% | 2.80x | MODERATE 64/100 | HIGH 61/100 | Watch |
| 5 | TAO/USD | 177.9601 | 61.06 | -0.32% | 1.85x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD | 0.5614 | 59.76 | -0.11% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 7 | ZAMA/USD ⭐ | 0.0297 | 59.69 | +0.24% | 2.08x | STRONG 95/100 | HIGH 67/100 | Consider small entry |
| 8 | TRX/USD | 0.286035 | 59.63 | -0.13% | 2.87x | MODERATE 60/100 | HIGH 61/100 | Watch |
| 9 | NEAR/USD | 2.232 | 49.84 | -0.84% | 0.26x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | BCH/USD | 185.23 | 46.31 | -0.27% | 1.41x | WEAK 43/100 | HIGH 61/100 | Watch |
| 11 | LINK/USD | 7.66765 | 43.59 | -0.23% | 0.40x | WEAK 27/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | TRUST/USD | 0.09839 | 42.23 | -1.31% | 0.46x | WEAK 21/100 | EXTREME 91/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ZAMA/USD ⭐ | 0.02974 | 60.37 | +0.24% | 2.08x | 1594 | STRONG 95/100 | HIGH 67/100 | Consider small entry |

**Same-run overlap:** ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
