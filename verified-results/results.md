# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-12T16:25:31.188123+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/48996809671
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 0c23d4ec066f2eed1ac4638f38abc8cb1f1b60f0 (atomic ledger/results publication)
**Ledger generation:** 3917 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 601; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.78519 | 78.227 | 64.656 | +1.43% | -0.29% | 3.69x | 0.8 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 2 | ZEC/USD | 729.7 | 77.847 | 66.568 | +1.78% | -0.74% | 2.65x | 1.8 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | MODERATE 69/100 | HIGH 61/100 | Watch | WATCH |
| 3 | XBT/USD | 48174.1 | 76.230 | 73.505 | +2.65% | +0.02% | 1.26x | 0.0 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | MODERATE 63/100 | HIGH 55/100 | Watch | WATCH |
| 4 | FLR/USD | 0.004268 | 70.728 | 70.014 | +6.35% | -0.12% | 1.13x | 11.7 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 5 | ETH/USD | 1471.11 | 66.132 | 65.745 | +1.54% | -0.13% | 1.10x | 0.1 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 6 | TRX/USD | 0.272472 | 63.980 | 49.219 | +1.80% | -0.05% | 3.37x | 1.8 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 7 | AVAX/USD | 5.785 | 62.099 | 51.665 | +1.85% | -0.22% | 2.16x | 1.7 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 57.95 | 59.445 | 62.201 | +1.15% | -0.26% | 0.85x | 1.7 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 9 | LTC/USD | 39.27 | 57.642 | 64.771 | +1.58% | -0.71% | 0.64x | 2.5 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HYPE/USD | 60.1 | 55.677 | 57.561 | +0.48% | -0.15% | 0.89x | 1.7 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 33/100 | HIGH 68/100 | Do nothing | WATCH |
| 11 | LIGHTER/USD | 1.966 | 49.616 | 53.702 | +4.69% | -0.05% | 0.62x | 20.4 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 20/100 | EXTREME 100/100 | Do nothing | WATCH |
| 12 | SUI/USD | 0.5868 | 47.346 | 55.529 | +1.66% | -0.49% | 0.43x | 1.7 | 2026-12-12T16:25:24.898113+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 73.505 | 48174.1 | +0.02% | 1.26x |
| 2 | FLR/USD | 70.014 | 0.004268 | -0.12% | 1.13x |
| 3 | ZEC/USD | 66.568 | 729.7 | -0.74% | 2.65x |
| 4 | ETH/USD | 65.745 | 1471.11 | -0.13% | 1.10x |
| 5 | LTC/USD | 64.771 | 39.27 | -0.71% | 0.64x |
| 6 | XRP/USD | 64.656 | 0.78519 | -0.29% | 3.69x |
| 7 | SOL/USD | 62.201 | 57.95 | -0.26% | 0.85x |
| 8 | HYPE/USD | 57.561 | 60.1 | -0.15% | 0.89x |
| 9 | SUI/USD | 55.529 | 0.5868 | -0.49% | 0.43x |
| 10 | LIGHTER/USD | 53.702 | 1.966 | -0.05% | 0.62x |
| 11 | AVAX/USD | 51.665 | 5.785 | -0.22% | 2.16x |
| 12 | TRX/USD | 49.219 | 0.272472 | -0.05% | 3.37x |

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

- Persisted scans: 3917; predictions: 37241; observations: 2370402.
- Matured sampled outcomes across 1/6/24/48h: 108078; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 841 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 5; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 48996809671 · **Generation:** 3917 · **Legacy run:** 48996809671
**Main quote time:** 2026-12-12T16:25:31.188123+00:00 · **Legacy report time:** 2026-12-12T16:26:14.039273+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.78519 | 78.23 | -0.29% | 3.69x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 2 | ZEC/USD | 729.7 | 77.85 | -0.74% | 2.65x | MODERATE 69/100 | HIGH 61/100 | Watch |
| 3 | XBT/USD | 48174.1 | 76.23 | +0.02% | 1.26x | MODERATE 63/100 | HIGH 55/100 | Watch |
| 4 | FLR/USD | 0.004268 | 70.73 | -0.12% | 1.13x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 5 | ETH/USD | 1471.11 | 66.13 | -0.13% | 1.10x | WEAK 43/100 | HIGH 68/100 | Watch |
| 6 | TRX/USD | 0.272472 | 63.98 | -0.05% | 3.37x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 7 | AVAX/USD | 5.785 | 62.10 | -0.22% | 2.16x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 57.95 | 59.45 | -0.26% | 0.85x | WEAK 35/100 | HIGH 68/100 | Watch |
| 9 | LTC/USD | 39.27 | 57.64 | -0.71% | 0.64x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HYPE/USD | 60.1 | 55.68 | -0.15% | 0.89x | WEAK 33/100 | HIGH 68/100 | Do nothing |
| 11 | LIGHTER/USD | 1.966 | 49.62 | -0.05% | 0.62x | WEAK 20/100 | EXTREME 100/100 | Do nothing |
| 12 | SUI/USD | 0.5868 | 47.35 | -0.49% | 0.43x | WEAK 29/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | RIVER/USD | 1.0609 | 76.94 | +1.38% | 1.16x | 4004 | MODERATE 63/100 | VERY_HIGH 79/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
