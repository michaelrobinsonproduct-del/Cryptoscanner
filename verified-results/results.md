# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-20T13:02:12.066426+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50627813963
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** cedf5e4d5d75846cc8047905952d8f173f8b8d71 (atomic ledger/results publication)
**Ledger generation:** 4783 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 603; OHLC screened: 17.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | VVV/USD | 30.349 | 109.323 | 95.071 | +6.21% | +0.36% | 2.24x | 6.6 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PIEVERSE/USD | 3.8009 | 61.755 | 55.362 | +5.71% | +1.36% | 0.96x | 36.7 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 3 | NIGHT/USD | 0.03944 | 57.266 | 44.691 | +1.10% | -0.35% | 2.43x | 2.5 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 4 | BASED/USD | 0.06076 | 56.907 | 62.561 | +5.69% | -0.39% | 0.63x | 16.4 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | WEAK 28/100 | EXTREME 94/100 | Do nothing | WATCH |
| 5 | ALGO/USD | 0.10777 | 50.461 | 59.776 | +3.15% | -0.50% | 0.32x | 9.3 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | LINK/USD | 7.95481 | 48.878 | 43.074 | +0.67% | +0.09% | 1.53x | 4.6 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | MODERATE 59/100 | HIGH 55/100 | Watch | WATCH |
| 7 | AERO/USD | 0.4238 | 47.067 | 42.632 | +2.12% | +0.05% | 1.42x | 9.4 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | MODERATE 59/100 | HIGH 60/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.4832 | 34.230 | 36.331 | +1.42% | -0.11% | 0.85x | 19.6 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing | WATCH |
| 9 | EIGEN/USD | 0.0867 | 27.852 | 34.021 | +2.60% | +0.11% | 0.33x | 34.6 | 2026-12-20T13:02:06.169822+00:00 | Not calibrated | WEAK 24/100 | EXTREME 87/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | VVV/USD | 95.071 | 30.349 | +0.36% | 2.24x |
| 2 | BASED/USD | 62.561 | 0.06076 | -0.39% | 0.63x |
| 3 | ALGO/USD | 59.776 | 0.10777 | -0.50% | 0.32x |
| 4 | PIEVERSE/USD | 55.362 | 3.8009 | +1.36% | 0.96x |
| 5 | NIGHT/USD | 44.691 | 0.03944 | -0.35% | 2.43x |
| 6 | LINK/USD | 43.074 | 7.95481 | +0.09% | 1.53x |
| 7 | AERO/USD | 42.632 | 0.4238 | +0.05% | 1.42x |
| 8 | PEARL/USD | 36.331 | 1.4832 | -0.11% | 0.85x |
| 9 | EIGEN/USD | 34.021 | 0.0867 | +0.11% | 0.33x |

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

- Persisted scans: 4783; predictions: 47039; observations: 2890095.
- Matured sampled outcomes across 1/6/24/48h: 138897; gap abstentions: 45707. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 8; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50627813963 · **Generation:** 4783 · **Legacy run:** 50627813963
**Main quote time:** 2026-12-20T13:02:12.066426+00:00 · **Legacy report time:** 2026-12-20T13:02:48.189208+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.349 | 109.32 | +0.36% | 2.24x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PIEVERSE/USD | 3.8009 | 61.76 | +1.36% | 0.96x | MODERATE 46/100 | VERY_HIGH 79/100 | Watch |
| 3 | NIGHT/USD | 0.03944 | 57.27 | -0.35% | 2.43x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 4 | BASED/USD | 0.06076 | 56.91 | -0.39% | 0.63x | WEAK 28/100 | EXTREME 94/100 | Do nothing |
| 5 | ALGO/USD | 0.10777 | 50.46 | -0.50% | 0.32x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | LINK/USD ⭐ | 7.95481 | 48.88 | +0.09% | 1.53x | MODERATE 69/100 | HIGH 55/100 | Watch |
| 7 | AERO/USD | 0.4238 | 47.07 | +0.05% | 1.42x | MODERATE 59/100 | HIGH 60/100 | Watch |
| 8 | PEARL/USD | 1.4832 | 34.23 | -0.11% | 0.85x | WEAK 17/100 | VERY_HIGH 79/100 | Do nothing |
| 9 | EIGEN/USD | 0.0867 | 27.85 | +0.11% | 0.33x | WEAK 24/100 | EXTREME 87/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 30.39 | 91.03 | +0.36% | 2.24x | 8746 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD | 0.04994 | 87.58 | +0.70% | 3.00x | 5668 | STRONG 94/100 | HIGH 61/100 | Consider small entry |
| 3 | PONS/USD | 0.1591 | 68.46 | +0.13% | 2.03x | 3550 | STRONG 74/100 | VERY_HIGH 73/100 | Watch |
| 4 | LINK/USD ⭐ | 7.95629 | 47.11 | +0.09% | 1.53x | 3700 | MODERATE 69/100 | HIGH 55/100 | Watch |

**Same-run overlap:** VVV/USD, LINK/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
