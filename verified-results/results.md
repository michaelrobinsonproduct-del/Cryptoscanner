# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T10:17:30.358453+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50474577141
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3dcdcc8e440158bd7aaeb7881f1313279b23f6ac (atomic ledger/results publication)
**Ledger generation:** 4671 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | LTC/USD | 43.77 | 105.187 | 87.199 | +4.76% | +0.60% | 4.26x | 2.3 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03974 | 95.237 | 92.889 | +10.76% | +0.25% | 1.11x | 10.1 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | STRONG 78/100 | HIGH 68/100 | Watch | WATCH |
| 3 | TAO/USD | 179.1243 | 93.086 | 96.322 | +9.07% | -0.57% | 0.96x | 7.4 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.205e-06 | 90.725 | 93.796 | +6.21% | +0.36% | 0.51x | 4.8 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | XRP/USD | 0.79628 | 84.272 | 78.718 | +3.41% | +0.15% | 1.48x | 0.3 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 6 | SUI/USD | 0.6164 | 84.135 | 84.768 | +4.37% | -0.44% | 1.15x | 1.6 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 7 | XBT/USD | 46978.7 | 81.471 | 74.574 | +2.80% | -0.17% | 1.77x | 0.0 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | MODERATE 61/100 | HIGH 61/100 | Watch | WATCH |
| 8 | SOL/USD | 60.06 | 80.862 | 82.924 | +4.11% | -0.32% | 0.95x | 1.7 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501086 | 76.787 | 78.790 | +4.63% | -0.02% | 0.81x | 0.8 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 10 | ETH/USD | 1565.9 | 76.451 | 78.677 | +3.39% | -0.13% | 0.84x | 0.1 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | WEAK 43/100 | HIGH 68/100 | Watch | WATCH |
| 11 | BNB/USD | 455.08 | 74.394 | 59.976 | +2.88% | -0.12% | 4.15x | 1.3 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 12 | WLD/USD | 0.2591 | 72.108 | 79.597 | +10.44% | -0.08% | 0.29x | 11.6 | 2026-12-19T10:17:23.881016+00:00 | Not calibrated | WEAK 36/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 96.322 | 179.1243 | -0.57% | 0.96x |
| 2 | PEPE/USD | 93.796 | 4.205e-06 | +0.36% | 0.51x |
| 3 | NIGHT/USD | 92.889 | 0.03974 | +0.25% | 1.11x |
| 4 | LTC/USD | 87.199 | 43.77 | +0.60% | 4.26x |
| 5 | SUI/USD | 84.768 | 0.6164 | -0.44% | 1.15x |
| 6 | SOL/USD | 82.924 | 60.06 | -0.32% | 0.95x |
| 7 | WLD/USD | 79.597 | 0.2591 | -0.08% | 0.29x |
| 8 | XDG/USD | 78.790 | 0.0501086 | -0.02% | 0.81x |
| 9 | XRP/USD | 78.718 | 0.79628 | +0.15% | 1.48x |
| 10 | ETH/USD | 78.677 | 1565.9 | -0.13% | 0.84x |
| 11 | XBT/USD | 74.574 | 46978.7 | -0.17% | 1.77x |
| 12 | BNB/USD | 59.976 | 455.08 | -0.12% | 4.15x |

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

- Persisted scans: 4671; predictions: 45916; observations: 2822681.
- Matured sampled outcomes across 1/6/24/48h: 135802; gap abstentions: 43999. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 7; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 50474577141 · **Generation:** 4671 · **Legacy run:** 50474577141
**Main quote time:** 2026-12-19T10:17:30.358453+00:00 · **Legacy report time:** 2026-12-19T10:18:08.128802+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 43.77 | 105.19 | +0.60% | 4.26x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03974 | 95.24 | +0.25% | 1.11x | STRONG 88/100 | HIGH 68/100 | Watch |
| 3 | TAO/USD | 179.1243 | 93.09 | -0.57% | 0.96x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 4 | PEPE/USD | 4.205e-06 | 90.73 | +0.36% | 0.51x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | XRP/USD ⭐ | 0.79628 | 84.27 | +0.15% | 1.48x | STRONG 87/100 | HIGH 55/100 | Watch |
| 6 | SUI/USD | 0.6164 | 84.14 | -0.44% | 1.15x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 7 | XBT/USD | 46978.7 | 81.47 | -0.17% | 1.77x | MODERATE 61/100 | HIGH 61/100 | Watch |
| 8 | SOL/USD | 60.06 | 80.86 | -0.32% | 0.95x | MODERATE 45/100 | HIGH 68/100 | Watch |
| 9 | XDG/USD | 0.0501086 | 76.79 | -0.02% | 0.81x | WEAK 43/100 | HIGH 68/100 | Watch |
| 10 | ETH/USD | 1565.9 | 76.45 | -0.13% | 0.84x | WEAK 43/100 | HIGH 68/100 | Watch |
| 11 | BNB/USD | 455.08 | 74.39 | -0.12% | 4.15x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 12 | WLD/USD | 0.2591 | 72.11 | -0.08% | 0.29x | WEAK 36/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | LTC/USD ⭐ | 43.77 | 100.00 | +0.60% | 4.26x | 17767 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79564 | 94.00 | +0.15% | 1.48x | 44894 | STRONG 92/100 | HIGH 55/100 | Watch |
| 3 | NIGHT/USD ⭐ | 0.03969 | 89.85 | +0.25% | 1.11x | 21748 | STRONG 90/100 | HIGH 62/100 | Watch |

**Same-run overlap:** LTC/USD, NIGHT/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
