# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-30T15:20:01.898251+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52778369298
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 93ca38be83527e97d69733658ad55c16f95a1806 (atomic ledger/results publication)
**Ledger generation:** 5956 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 605; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.11922 | 95.881 | 84.333 | +4.91% | -0.40% | 2.36x | 10.1 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | STRONG 73/100 | HIGH 67/100 | Watch | WATCH |
| 2 | PENGU/USD | 0.003518 | 95.410 | 91.036 | +7.35% | -0.23% | 1.55x | 5.7 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 3 | CC/USD | 0.09582 | 92.724 | 97.293 | +6.97% | -1.12% | 1.10x | 4.2 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | ZEC/USD | 959.51 | 90.018 | 97.342 | +10.95% | +0.22% | 0.16x | 5.3 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | NEAR/USD | 2.4317 | 88.412 | 96.501 | +6.68% | -0.90% | 0.64x | 7.0 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NIGHT/USD | 0.04276 | 85.204 | 82.586 | +4.78% | -0.44% | 1.48x | 11.7 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 58/100 | HIGH 67/100 | Watch | WATCH |
| 7 | UNI/USD | 4.7774 | 82.352 | 89.986 | +5.86% | -0.38% | 0.43x | 7.3 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | OP/USD | 0.0657 | 75.903 | 74.497 | +7.42% | -0.36% | 1.32x | 6.1 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 58/100 | HIGH 66/100 | Watch | WATCH |
| 9 | ENA/USD | 0.1248 | 69.427 | 79.816 | +6.85% | -0.40% | 0.16x | 8.0 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | ETH/USD | 1581.92 | 67.280 | 75.237 | +2.98% | -0.19% | 0.30x | 1.2 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | DOT/USD | 0.5337 | 66.798 | 55.614 | +2.97% | -0.76% | 5.40x | 1.9 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | MODERATE 63/100 | HIGH 66/100 | Watch | WATCH |
| 12 | XPL/USD | 0.02559 | 63.794 | 72.535 | +8.16% | -1.12% | 0.69x | 7.8 | 2026-12-30T15:19:54.091215+00:00 | Not calibrated | WEAK 37/100 | EXTREME 92/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ZEC/USD | 97.342 | 959.51 | +0.22% | 0.16x |
| 2 | CC/USD | 97.293 | 0.09582 | -1.12% | 1.10x |
| 3 | NEAR/USD | 96.501 | 2.4317 | -0.90% | 0.64x |
| 4 | PENGU/USD | 91.036 | 0.003518 | -0.23% | 1.55x |
| 5 | UNI/USD | 89.986 | 4.7774 | -0.38% | 0.43x |
| 6 | ALGO/USD | 84.333 | 0.11922 | -0.40% | 2.36x |
| 7 | NIGHT/USD | 82.586 | 0.04276 | -0.44% | 1.48x |
| 8 | ENA/USD | 79.816 | 0.1248 | -0.40% | 0.16x |
| 9 | ETH/USD | 75.237 | 1581.92 | -0.19% | 0.30x |
| 10 | OP/USD | 74.497 | 0.0657 | -0.36% | 1.32x |
| 11 | XPL/USD | 72.535 | 0.02559 | -1.12% | 0.69x |
| 12 | DOT/USD | 55.614 | 0.5337 | -0.76% | 5.40x |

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

- Persisted scans: 5956; predictions: 57502; observations: 3596913.
- Matured sampled outcomes across 1/6/24/48h: 175352; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1171 (sampled only; not a success-rate estimate).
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

**Writer:** 52778369298 · **Generation:** 5956 · **Legacy run:** 52778369298
**Main quote time:** 2026-12-30T15:20:01.898251+00:00 · **Legacy report time:** 2026-12-30T15:20:41.403614+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11922 | 95.88 | -0.40% | 2.36x | STRONG 83/100 | HIGH 67/100 | Watch |
| 2 | PENGU/USD ⭐ | 0.003518 | 95.41 | -0.23% | 1.55x | STRONG 78/100 | HIGH 61/100 | Watch |
| 3 | CC/USD | 0.09582 | 92.72 | -1.12% | 1.10x | MODERATE 56/100 | VERY_HIGH 72/100 | Watch |
| 4 | ZEC/USD | 959.51 | 90.02 | +0.22% | 0.16x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 5 | NEAR/USD | 2.4317 | 88.41 | -0.90% | 0.64x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 6 | NIGHT/USD ⭐ | 0.04276 | 85.20 | -0.44% | 1.48x | MODERATE 68/100 | HIGH 67/100 | Watch |
| 7 | UNI/USD | 4.7774 | 82.35 | -0.38% | 0.43x | MODERATE 46/100 | VERY_HIGH 76/100 | Watch |
| 8 | OP/USD | 0.0657 | 75.90 | -0.36% | 1.32x | MODERATE 58/100 | HIGH 66/100 | Watch |
| 9 | ENA/USD | 0.1248 | 69.43 | -0.40% | 0.16x | WEAK 40/100 | VERY_HIGH 76/100 | Watch |
| 10 | ETH/USD | 1581.92 | 67.28 | -0.19% | 0.30x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 11 | DOT/USD | 0.5337 | 66.80 | -0.76% | 5.40x | MODERATE 63/100 | HIGH 66/100 | Watch |
| 12 | XPL/USD | 0.02559 | 63.79 | -1.12% | 0.69x | WEAK 37/100 | EXTREME 92/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04266 | 98.51 | +0.21% | 1.64x | 33962 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ALGO/USD ⭐ | 0.11922 | 85.31 | +0.08% | 1.02x | 15068 | STRONG 73/100 | HIGH 68/100 | Watch |
| 3 | PENGU/USD ⭐ | 0.00352 | 84.90 | +0.20% | 1.75x | 10676 | STRONG 87/100 | HIGH 55/100 | Watch |

**Same-run overlap:** ALGO/USD, PENGU/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
