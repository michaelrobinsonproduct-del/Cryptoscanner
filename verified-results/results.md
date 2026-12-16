# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T03:55:58.364497+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49713195241
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 88667e3590d5e5780c789566e7fb99fa67f045dc (atomic ledger/results publication)
**Ledger generation:** 4333 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 597; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | TAO/USD | 151.27 | 93.216 | 83.793 | +4.75% | -0.10% | 1.99x | 8.9 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 2 | FARTCOIN/USD | 0.06188 | 75.065 | 78.975 | +6.40% | +0.60% | 0.31x | 12.9 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 3 | SOL/USD | 55.78 | 73.249 | 66.362 | +1.75% | -0.09% | 1.73x | 1.8 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 57/100 | HIGH 61/100 | Watch | WATCH |
| 4 | PONS/USD | 0.1466 | 72.815 | 69.568 | +6.77% | +0.07% | 1.29x | 13.7 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 5 | XRP/USD | 0.74379 | 72.694 | 58.138 | +0.46% | -0.09% | 3.35x | 0.1 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 6 | SUI/USD | 0.5354 | 71.789 | 62.133 | +1.15% | -0.37% | 2.15x | 1.9 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 7 | ETH/USD | 1400.58 | 69.421 | 65.836 | +1.55% | +0.06% | 1.33x | 0.1 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | STRONG 70/100 | HIGH 55/100 | Watch | WATCH |
| 8 | VVV/USD | 24.055 | 67.476 | 75.721 | +4.51% | -0.76% | 0.55x | 9.2 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.09947 | 66.613 | 53.815 | +0.26% | -0.44% | 6.63x | 6.0 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 10 | HYPE/USD | 63.24 | 63.072 | 67.073 | +1.95% | -0.30% | 0.75x | 3.2 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | WEAK 37/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ZRX/USD | 0.0663 | 62.506 | 66.934 | +6.39% | +0.17% | 0.47x | 18.1 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | MODERATE 46/100 | EXTREME 88/100 | Do nothing | WATCH |
| 12 | LTC/USD | 41.65 | 60.407 | 71.726 | +2.56% | -1.30% | 0.52x | 2.4 | 2026-12-16T03:55:50.205939+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 83.793 | 151.27 | -0.10% | 1.99x |
| 2 | FARTCOIN/USD | 78.975 | 0.06188 | +0.60% | 0.31x |
| 3 | VVV/USD | 75.721 | 24.055 | -0.76% | 0.55x |
| 4 | LTC/USD | 71.726 | 41.65 | -1.30% | 0.52x |
| 5 | PONS/USD | 69.568 | 0.1466 | +0.07% | 1.29x |
| 6 | HYPE/USD | 67.073 | 63.24 | -0.30% | 0.75x |
| 7 | ZRX/USD | 66.934 | 0.0663 | +0.17% | 0.47x |
| 8 | SOL/USD | 66.362 | 55.78 | -0.09% | 1.73x |
| 9 | ETH/USD | 65.836 | 1400.58 | +0.06% | 1.33x |
| 10 | SUI/USD | 62.133 | 0.5354 | -0.37% | 2.15x |
| 11 | XRP/USD | 58.138 | 0.74379 | -0.09% | 3.35x |
| 12 | ALGO/USD | 53.815 | 0.09947 | -0.44% | 6.63x |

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

- Persisted scans: 4333; predictions: 41890; observations: 2619900.
- Matured sampled outcomes across 1/6/24/48h: 123467; gap abstentions: 38998. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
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

**Writer:** 49713195241 · **Generation:** 4333 · **Legacy run:** 49713195241
**Main quote time:** 2026-12-16T03:55:58.364497+00:00 · **Legacy report time:** 2026-12-16T03:56:24.990191+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | TAO/USD | 151.27 | 93.22 | -0.10% | 1.99x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 2 | FARTCOIN/USD | 0.06188 | 75.07 | +0.60% | 0.31x | MODERATE 63/100 | VERY_HIGH 76/100 | Watch |
| 3 | SOL/USD | 55.78 | 73.25 | -0.09% | 1.73x | MODERATE 57/100 | HIGH 61/100 | Watch |
| 4 | PONS/USD ⭐ | 0.1466 | 72.81 | +0.07% | 1.29x | MODERATE 66/100 | VERY_HIGH 73/100 | Watch |
| 5 | XRP/USD | 0.74379 | 72.69 | -0.09% | 3.35x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 6 | SUI/USD | 0.5354 | 71.79 | -0.37% | 2.15x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 7 | ETH/USD ⭐ | 1400.58 | 69.42 | +0.06% | 1.33x | STRONG 80/100 | HIGH 55/100 | Watch |
| 8 | VVV/USD | 24.055 | 67.48 | -0.76% | 0.55x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 9 | ALGO/USD | 0.09947 | 66.61 | -0.44% | 6.63x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 10 | HYPE/USD | 63.24 | 63.07 | -0.30% | 0.75x | WEAK 37/100 | VERY_HIGH 76/100 | Watch |
| 11 | ZRX/USD | 0.0663 | 62.51 | +0.17% | 0.47x | MODERATE 46/100 | EXTREME 88/100 | Do nothing |
| 12 | LTC/USD | 41.65 | 60.41 | -1.30% | 0.52x | WEAK 35/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1465 | 72.21 | +0.07% | 1.29x | 4876 | MODERATE 61/100 | VERY_HIGH 79/100 | Watch |
| 2 | ETH/USD ⭐ | 1400.76 | 72.15 | +0.06% | 1.33x | 45197 | STRONG 81/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PONS/USD, ETH/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
