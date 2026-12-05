# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-05T18:03:41.086399+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47550550436
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** d65f7639c4f905636d3fe34b39819956a4f9d42e (atomic ledger/results publication)
**Ledger generation:** 3152 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PEPE/USD | 3.001e-06 | 91.496 | 95.005 | +7.91% | -0.57% | 0.93x | 10.0 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 2 | XLM/USD | 0.109863 | 87.291 | 92.523 | +5.90% | -0.51% | 0.73x | 7.6 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | ENA/USD | 0.0904 | 86.707 | 93.933 | +6.35% | +0.00% | 0.28x | 11.1 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | HBAR/USD | 0.04633 | 80.244 | 89.576 | +5.25% | -1.07% | 0.60x | 4.3 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 5 | UNI/USD | 3.7829 | 68.608 | 63.647 | +1.73% | -0.20% | 1.59x | 6.9 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 54/100 | HIGH 61/100 | Watch | WATCH |
| 6 | TRUMP/USD | 0.7461 | 65.120 | 68.212 | +8.26% | +0.15% | 0.62x | 26.8 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | WEAK 43/100 | EXTREME 87/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.06659 | 63.781 | 69.118 | +3.16% | +0.24% | 0.35x | 7.5 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | BILL/USD | 0.003391 | 61.575 | 71.516 | +6.64% | -1.31% | 0.66x | 11.8 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | WEAK 31/100 | EXTREME 91/100 | Do nothing | WATCH |
| 9 | SUI/USD | 0.5628 | 60.497 | 63.319 | +1.44% | -0.69% | 1.06x | 3.6 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 10 | USELESS/USD | 0.07492 | 57.548 | 68.350 | +9.47% | -0.97% | 0.40x | 33.5 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | WEAK 24/100 | EXTREME 88/100 | Do nothing | WATCH |
| 11 | DASH/USD | 28.076 | 50.847 | 36.775 | +0.33% | -0.04% | 2.43x | 20.0 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | MODERATE 50/100 | HIGH 67/100 | Watch | WATCH |
| 12 | XRP/USD | 0.74225 | 50.546 | 60.644 | +0.94% | -0.48% | 0.23x | 1.9 | 2026-12-05T18:03:32.815089+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | PEPE/USD | 95.005 | 3.001e-06 | -0.57% | 0.93x |
| 2 | ENA/USD | 93.933 | 0.0904 | +0.00% | 0.28x |
| 3 | XLM/USD | 92.523 | 0.109863 | -0.51% | 0.73x |
| 4 | HBAR/USD | 89.576 | 0.04633 | -1.07% | 0.60x |
| 5 | BILL/USD | 71.516 | 0.003391 | -1.31% | 0.66x |
| 6 | CC/USD | 69.118 | 0.06659 | +0.24% | 0.35x |
| 7 | USELESS/USD | 68.350 | 0.07492 | -0.97% | 0.40x |
| 8 | TRUMP/USD | 68.212 | 0.7461 | +0.15% | 0.62x |
| 9 | UNI/USD | 63.647 | 3.7829 | -0.20% | 1.59x |
| 10 | SUI/USD | 63.319 | 0.5628 | -0.69% | 1.06x |
| 11 | XRP/USD | 60.644 | 0.74225 | -0.48% | 0.23x |
| 12 | DASH/USD | 36.775 | 28.076 | -0.04% | 2.43x |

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

- Persisted scans: 3152; predictions: 28789; observations: 1911610.
- Matured sampled outcomes across 1/6/24/48h: 79902; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 424 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47550550436 · **Generation:** 3152 · **Legacy run:** 47550550436
**Main quote time:** 2026-12-05T18:03:41.086399+00:00 · **Legacy report time:** 2026-12-05T18:04:10.767191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PEPE/USD | 3.001e-06 | 91.50 | -0.57% | 0.93x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 2 | XLM/USD | 0.109863 | 87.29 | -0.51% | 0.73x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 3 | ENA/USD | 0.0904 | 86.71 | +0.00% | 0.28x | MODERATE 58/100 | VERY_HIGH 76/100 | Watch |
| 4 | HBAR/USD | 0.04633 | 80.24 | -1.07% | 0.60x | MODERATE 45/100 | VERY_HIGH 80/100 | Watch |
| 5 | UNI/USD | 3.7829 | 68.61 | -0.20% | 1.59x | MODERATE 54/100 | HIGH 61/100 | Watch |
| 6 | TRUMP/USD | 0.7461 | 65.12 | +0.15% | 0.62x | WEAK 43/100 | EXTREME 87/100 | Do nothing |
| 7 | CC/USD | 0.06659 | 63.78 | +0.24% | 0.35x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 8 | BILL/USD | 0.003391 | 61.58 | -1.31% | 0.66x | WEAK 31/100 | EXTREME 91/100 | Do nothing |
| 9 | SUI/USD | 0.5628 | 60.50 | -0.69% | 1.06x | WEAK 40/100 | HIGH 68/100 | Watch |
| 10 | USELESS/USD | 0.07492 | 57.55 | -0.97% | 0.40x | WEAK 24/100 | EXTREME 88/100 | Do nothing |
| 11 | DASH/USD | 28.076 | 50.85 | -0.04% | 2.43x | MODERATE 50/100 | HIGH 67/100 | Watch |
| 12 | XRP/USD | 0.74225 | 50.55 | -0.48% | 0.23x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD | 24.3 | 87.00 | +0.06% | 1.46x | 20226 | STRONG 79/100 | HIGH 55/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
