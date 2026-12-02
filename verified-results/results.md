# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-02T17:58:42.709025+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/46935010663
**Source SHA:** 0555c102ce5305a705807175b4bc5a0d194b6f54
**Previous ledger commit:** de92fe30412560f2ae27ebd143b772f1baba57d5 (atomic ledger/results publication)
**Ledger generation:** 2760 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 610; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | BILL/USD | 0.004762 | 69.213 | 69.228 | +11.68% | -0.40% | 1.20x | 14.7 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 40/100 | EXTREME 86/100 | Do nothing | WATCH |
| 2 | PONS/USD | 0.1206 | 65.198 | 56.392 | +4.24% | -1.24% | 3.50x | 8.3 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 3 | LINK/USD | 8.95941 | 64.866 | 50.366 | +0.60% | -0.10% | 6.48x | 3.6 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | SPACE/USD | 0.006637 | 61.950 | 65.386 | +8.48% | +0.27% | 0.52x | 22.6 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 51/100 | EXTREME 87/100 | Do nothing | WATCH |
| 5 | SENT/USD | 0.026834 | 60.858 | 60.383 | +4.64% | -0.03% | 1.06x | 7.1 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 6 | MON/USD | 0.00881 | 58.963 | 53.779 | +2.20% | -0.56% | 1.80x | 11.4 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 44/100 | HIGH 67/100 | Watch | WATCH |
| 7 | CC/USD | 0.07748 | 58.680 | 56.077 | +3.29% | -0.14% | 1.33x | 5.2 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 49/100 | HIGH 66/100 | Watch | WATCH |
| 8 | USELESS/USD | 0.09936 | 56.617 | 70.191 | +7.45% | -1.57% | 0.43x | 23.2 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 23/100 | EXTREME 92/100 | Do nothing | WATCH |
| 9 | TAO/USD | 184.43 | 55.344 | 57.261 | +1.54% | +0.39% | 0.61x | 5.2 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | RARE/USD | 0.01097 | 55.290 | 53.474 | +5.68% | -0.18% | 1.27x | 36.5 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing | WATCH |
| 11 | ETH/USD | 1667.58 | 51.543 | 57.468 | +0.36% | -0.05% | 0.43x | 0.1 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | QNT/USD | 147.52 | 49.355 | 56.282 | +2.87% | +0.29% | 0.16x | 6.1 | 2026-12-02T17:58:36.436077+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 70.191 | 0.09936 | -1.57% | 0.43x |
| 2 | BILL/USD | 69.228 | 0.004762 | -0.40% | 1.20x |
| 3 | SPACE/USD | 65.386 | 0.006637 | +0.27% | 0.52x |
| 4 | SENT/USD | 60.383 | 0.026834 | -0.03% | 1.06x |
| 5 | ETH/USD | 57.468 | 1667.58 | -0.05% | 0.43x |
| 6 | TAO/USD | 57.261 | 184.43 | +0.39% | 0.61x |
| 7 | PONS/USD | 56.392 | 0.1206 | -1.24% | 3.50x |
| 8 | QNT/USD | 56.282 | 147.52 | +0.29% | 0.16x |
| 9 | CC/USD | 56.077 | 0.07748 | -0.14% | 1.33x |
| 10 | MON/USD | 53.779 | 0.00881 | -0.56% | 1.80x |
| 11 | RARE/USD | 53.474 | 0.01097 | -0.18% | 1.27x |
| 12 | LINK/USD | 50.366 | 8.95941 | -0.10% | 6.48x |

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

- Persisted scans: 2760; predictions: 25186; observations: 1673689.
- Matured sampled outcomes across 1/6/24/48h: 69338; gap abstentions: 25968. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 328 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 46935010663 · **Generation:** 2760 · **Legacy run:** 46935010663
**Main quote time:** 2026-12-02T17:58:42.709025+00:00 · **Legacy report time:** 2026-12-02T17:59:54.971520+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | BILL/USD | 0.004762 | 69.21 | -0.40% | 1.20x | WEAK 40/100 | EXTREME 86/100 | Do nothing |
| 2 | PONS/USD | 0.1206 | 65.20 | -1.24% | 3.50x | MODERATE 63/100 | VERY_HIGH 77/100 | Do nothing |
| 3 | LINK/USD | 8.95941 | 64.87 | -0.10% | 6.48x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | SPACE/USD | 0.006637 | 61.95 | +0.27% | 0.52x | MODERATE 51/100 | EXTREME 87/100 | Do nothing |
| 5 | SENT/USD | 0.026834 | 60.86 | -0.03% | 1.06x | WEAK 40/100 | VERY_HIGH 80/100 | Watch |
| 6 | MON/USD | 0.00881 | 58.96 | -0.56% | 1.80x | WEAK 44/100 | HIGH 67/100 | Watch |
| 7 | CC/USD | 0.07748 | 58.68 | -0.14% | 1.33x | MODERATE 49/100 | HIGH 66/100 | Watch |
| 8 | USELESS/USD | 0.09936 | 56.62 | -1.57% | 0.43x | WEAK 23/100 | EXTREME 92/100 | Do nothing |
| 9 | TAO/USD | 184.43 | 55.34 | +0.39% | 0.61x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 10 | RARE/USD | 0.01097 | 55.29 | -0.18% | 1.27x | WEAK 23/100 | VERY_HIGH 78/100 | Do nothing |
| 11 | ETH/USD | 1667.58 | 51.54 | -0.05% | 0.43x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | QNT/USD | 147.52 | 49.35 | +0.29% | 0.16x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |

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
