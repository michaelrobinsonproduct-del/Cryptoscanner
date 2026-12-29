# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-29T20:09:01.556959+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52602951471
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f46a08f4ee795df7fabe9648f1989e19f602d36d (atomic ledger/results publication)
**Ledger generation:** 5846 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ALGO/USD | 0.1133 | 110.135 | 93.625 | +6.28% | +0.54% | 2.38x | 10.6 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | STRK/USD | 0.05923 | 95.209 | 83.864 | +8.68% | +0.84% | 1.72x | 15.2 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | STRONG 88/100 | HIGH 61/100 | Consider small entry | WATCH |
| 3 | PIEVERSE/USD | 5.0247 | 83.477 | 63.340 | +8.17% | +1.03% | 44.64x | 28.4 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | STRONG 87/100 | VERY_HIGH 72/100 | Watch | WATCH |
| 4 | RIVER/USD | 1.5683 | 68.903 | 60.652 | +11.36% | +1.92% | 0.87x | 35.1 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 79/100 | Watch | WATCH |
| 5 | ZEC/USD | 844.72 | 67.680 | 77.657 | +3.39% | -0.22% | 0.11x | 2.1 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 6 | NEAR/USD | 2.2515 | 64.112 | 67.818 | +2.05% | +0.35% | 0.45x | 3.1 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | MODERATE 62/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | ZAMA/USD | 0.02988 | 64.027 | 52.269 | +3.25% | +0.57% | 1.89x | 3.3 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | STRONG 77/100 | HIGH 67/100 | Watch | WATCH |
| 8 | WIF/USD | 0.1137 | 57.408 | 53.980 | +3.93% | +0.98% | 0.85x | 8.8 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 9 | PEARL/USD | 1.4057 | 52.981 | 60.457 | +3.51% | -1.37% | 0.94x | 1.4 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing | WATCH |
| 10 | ZRX/USD | 0.06544 | 52.635 | 66.978 | +7.90% | -1.42% | 0.28x | 21.4 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | WEAK 21/100 | EXTREME 97/100 | Do nothing | WATCH |
| 11 | PENGU/USD | 0.003225 | 50.759 | 49.168 | +1.70% | +1.16% | 0.58x | 6.2 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | MODERATE 55/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | ANTS/USD | 0.4689 | 47.193 | 50.263 | +3.37% | +0.73% | 0.33x | 8.5 | 2026-12-29T20:08:52.638778+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 82/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | ALGO/USD | 93.625 | 0.1133 | +0.54% | 2.38x |
| 2 | STRK/USD | 83.864 | 0.05923 | +0.84% | 1.72x |
| 3 | ZEC/USD | 77.657 | 844.72 | -0.22% | 0.11x |
| 4 | NEAR/USD | 67.818 | 2.2515 | +0.35% | 0.45x |
| 5 | ZRX/USD | 66.978 | 0.06544 | -1.42% | 0.28x |
| 6 | PIEVERSE/USD | 63.340 | 5.0247 | +1.03% | 44.64x |
| 7 | RIVER/USD | 60.652 | 1.5683 | +1.92% | 0.87x |
| 8 | PEARL/USD | 60.457 | 1.4057 | -1.37% | 0.94x |
| 9 | WIF/USD | 53.980 | 0.1137 | +0.98% | 0.85x |
| 10 | ZAMA/USD | 52.269 | 0.02988 | +0.57% | 1.89x |
| 11 | ANTS/USD | 50.263 | 0.4689 | +0.73% | 0.33x |
| 12 | PENGU/USD | 49.168 | 0.003225 | +1.16% | 0.58x |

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

- Persisted scans: 5846; predictions: 56219; observations: 3530433.
- Matured sampled outcomes across 1/6/24/48h: 171183; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1151 (sampled only; not a success-rate estimate).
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

**Writer:** 52602951471 · **Generation:** 5846 · **Legacy run:** 52602951471
**Main quote time:** 2026-12-29T20:09:01.556959+00:00 · **Legacy report time:** 2026-12-29T20:09:44.766400+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.1133 | 110.13 | +0.54% | 2.38x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05923 | 95.21 | +0.84% | 1.72x | STRONG 98/100 | HIGH 61/100 | Consider small entry |
| 3 | PIEVERSE/USD ⭐ | 5.0247 | 83.48 | +1.03% | 44.64x | STRONG 97/100 | VERY_HIGH 72/100 | Watch |
| 4 | RIVER/USD | 1.5683 | 68.90 | +1.92% | 0.87x | MODERATE 49/100 | VERY_HIGH 79/100 | Watch |
| 5 | ZEC/USD | 844.72 | 67.68 | -0.22% | 0.11x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 6 | NEAR/USD | 2.2515 | 64.11 | +0.35% | 0.45x | MODERATE 62/100 | VERY_HIGH 70/100 | Watch |
| 7 | ZAMA/USD ⭐ | 0.02988 | 64.03 | +0.57% | 1.89x | STRONG 87/100 | HIGH 67/100 | Consider small entry |
| 8 | WIF/USD | 0.1137 | 57.41 | +0.98% | 0.85x | MODERATE 59/100 | VERY_HIGH 74/100 | Watch |
| 9 | PEARL/USD | 1.4057 | 52.98 | -1.37% | 0.94x | WEAK 31/100 | VERY_HIGH 77/100 | Do nothing |
| 10 | ZRX/USD | 0.06544 | 52.63 | -1.42% | 0.28x | WEAK 21/100 | EXTREME 97/100 | Do nothing |
| 11 | PENGU/USD | 0.003225 | 50.76 | +1.16% | 0.58x | MODERATE 55/100 | VERY_HIGH 70/100 | Watch |
| 12 | ANTS/USD | 0.4689 | 47.19 | +0.73% | 0.33x | MODERATE 54/100 | VERY_HIGH 82/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ALGO/USD ⭐ | 0.11316 | 93.01 | +0.54% | 2.38x | 11500 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | STRK/USD ⭐ | 0.05907 | 85.23 | +0.84% | 1.72x | 10165 | STRONG 93/100 | HIGH 61/100 | Consider small entry |
| 3 | GRASS/USD | 0.3375 | 81.79 | +0.24% | 4.09x | 2762 | STRONG 86/100 | VERY_HIGH 72/100 | Watch |
| 4 | ZAMA/USD ⭐ | 0.02984 | 72.84 | +0.57% | 1.89x | 2548 | STRONG 91/100 | HIGH 67/100 | Consider small entry |
| 5 | PIEVERSE/USD ⭐ | 5.0247 | 72.50 | +1.03% | 44.64x | 1429 | STRONG 91/100 | VERY_HIGH 72/100 | Watch |
| 6 | GENIUS/USD | 0.2148 | 67.06 | +0.52% | 4.22x | 1066 | STRONG 84/100 | VERY_HIGH 73/100 | Watch |

**Same-run overlap:** ALGO/USD, STRK/USD, PIEVERSE/USD, ZAMA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
