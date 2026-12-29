# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T15:08:26.049568+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52548068863
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** c2b585a238da594338959fbe26669fe0957dca81 (atomic ledger/results publication)
**Ledger generation:** 5817 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 7s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | CC/USD | 0.09321 | 92.315 | 83.142 | +5.32% | -1.17% | 3.57x | 1.1 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | STRONG 76/100 | HIGH 65/100 | Watch | WATCH |
| 2 | VVV/USD | 37.488 | 80.159 | 62.513 | +2.10% | +0.53% | 3.02x | 14.4 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | STRONG 90/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | STRK/USD | 0.05793 | 75.152 | 74.496 | +6.29% | +0.97% | 0.58x | 22.5 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 4 | PENGU/USD | 0.003462 | 67.403 | 74.676 | +9.18% | -0.74% | 0.64x | 14.5 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing | WATCH |
| 5 | XMR/USD | 397.07 | 66.572 | 51.358 | +0.98% | +0.04% | 5.82x | 4.3 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | STRONG 78/100 | HIGH 55/100 | Watch | WATCH |
| 6 | GENIUS/USD | 0.1991 | 57.785 | 54.377 | +5.18% | +0.95% | 0.87x | 25.1 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | MODERATE 49/100 | EXTREME 86/100 | Do nothing | WATCH |
| 7 | ZEC/USD | 834.75 | 55.442 | 65.445 | +2.17% | -0.54% | 0.27x | 9.5 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | PIEVERSE/USD | 4.7252 | 46.975 | 41.014 | +1.72% | +0.56% | 1.31x | 6.8 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | MODERATE 68/100 | HIGH 60/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.2177 | 45.891 | 55.719 | +0.52% | -0.64% | 0.34x | 5.9 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | CAP/USD | 0.103185 | 44.178 | 51.930 | +3.40% | -0.73% | 0.59x | 12.3 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | WEAK 22/100 | EXTREME 87/100 | Do nothing | WATCH |
| 11 | ALGO/USD | 0.10809 | 41.433 | 50.846 | +1.39% | -0.56% | 0.34x | 9.3 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | DGAI/USD | 0.72 | 40.258 | 38.881 | +0.26% | +0.39% | 0.94x | 12.2 | 2026-12-29T15:08:19.547425+00:00 | Not calibrated | MODERATE 45/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | CC/USD | 83.142 | 0.09321 | -1.17% | 3.57x |
| 2 | PENGU/USD | 74.676 | 0.003462 | -0.74% | 0.64x |
| 3 | STRK/USD | 74.496 | 0.05793 | +0.97% | 0.58x |
| 4 | ZEC/USD | 65.445 | 834.75 | -0.54% | 0.27x |
| 5 | VVV/USD | 62.513 | 37.488 | +0.53% | 3.02x |
| 6 | NEAR/USD | 55.719 | 2.2177 | -0.64% | 0.34x |
| 7 | GENIUS/USD | 54.377 | 0.1991 | +0.95% | 0.87x |
| 8 | CAP/USD | 51.930 | 0.103185 | -0.73% | 0.59x |
| 9 | XMR/USD | 51.358 | 397.07 | +0.04% | 5.82x |
| 10 | ALGO/USD | 50.846 | 0.10809 | -0.56% | 0.34x |
| 11 | PIEVERSE/USD | 41.014 | 4.7252 | +0.56% | 1.31x |
| 12 | DGAI/USD | 38.881 | 0.72 | +0.39% | 0.94x |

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

- Persisted scans: 5817; predictions: 55875; observations: 3512899.
- Matured sampled outcomes across 1/6/24/48h: 170063; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1146 (sampled only; not a success-rate estimate).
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

**Writer:** 52548068863 · **Generation:** 5817 · **Legacy run:** 52548068863
**Main quote time:** 2026-12-29T15:08:26.049568+00:00 · **Legacy report time:** 2026-12-29T15:09:11.108740+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | CC/USD | 0.09321 | 92.31 | -1.17% | 3.57x | STRONG 76/100 | HIGH 65/100 | Watch |
| 2 | VVV/USD ⭐ | 37.488 | 80.16 | +0.53% | 3.02x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | STRK/USD | 0.05793 | 75.15 | +0.97% | 0.58x | MODERATE 58/100 | VERY_HIGH 82/100 | Watch |
| 4 | PENGU/USD | 0.003462 | 67.40 | -0.74% | 0.64x | WEAK 34/100 | VERY_HIGH 82/100 | Do nothing |
| 5 | XMR/USD | 397.07 | 66.57 | +0.04% | 5.82x | STRONG 78/100 | HIGH 55/100 | Watch |
| 6 | GENIUS/USD | 0.1991 | 57.78 | +0.95% | 0.87x | MODERATE 49/100 | EXTREME 86/100 | Do nothing |
| 7 | ZEC/USD | 834.75 | 55.44 | -0.54% | 0.27x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | PIEVERSE/USD | 4.7252 | 46.97 | +0.56% | 1.31x | MODERATE 68/100 | HIGH 60/100 | Watch |
| 9 | NEAR/USD | 2.2177 | 45.89 | -0.64% | 0.34x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | CAP/USD | 0.103185 | 44.18 | -0.73% | 0.59x | WEAK 22/100 | EXTREME 87/100 | Do nothing |
| 11 | ALGO/USD | 0.10809 | 41.43 | -0.56% | 0.34x | WEAK 26/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | DGAI/USD | 0.72 | 40.26 | +0.39% | 0.94x | MODERATE 45/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | VVV/USD ⭐ | 37.54 | 78.91 | +0.53% | 3.02x | 18315 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** VVV/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
