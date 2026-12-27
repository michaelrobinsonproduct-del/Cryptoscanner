# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T13:11:44.074290+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52112774330
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 46379c739f0bc4a6b4589e6b6c1aec13f3058ff6 (atomic ledger/results publication)
**Ledger generation:** 5574 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.649 | 66.407 | 54.667 | +2.31% | -0.65% | 3.91x | 6.9 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 2 | SOL/USD | 60.4 | 63.410 | 59.780 | +0.80% | +0.03% | 1.35x | 1.7 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 67/100 | HIGH 55/100 | Watch | WATCH |
| 3 | LINK/USD | 7.87788 | 57.050 | 41.858 | +0.79% | +0.04% | 2.74x | 1.9 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | STRONG 74/100 | HIGH 55/100 | Watch | WATCH |
| 4 | XBT/USD | 49812.6 | 55.851 | 62.295 | +1.04% | +0.01% | 0.35x | 0.0 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 186.9904 | 55.410 | 56.105 | +0.69% | +0.29% | 0.78x | 7.5 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 58/100 | HIGH 62/100 | Watch | WATCH |
| 6 | ETH/USD | 1593.92 | 54.036 | 61.099 | +1.00% | +0.08% | 0.25x | 1.8 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | TRX/USD | 0.287226 | 51.064 | 36.057 | +0.53% | +0.00% | 3.29x | 2.1 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 8 | ZEC/USD | 806.4 | 50.379 | 55.914 | +0.34% | +0.03% | 0.43x | 3.0 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | ALGO/USD | 0.10746 | 46.534 | 57.372 | +1.22% | -0.40% | 0.12x | 0.9 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | SUI/USD | 0.5759 | 46.000 | 47.546 | +1.00% | +0.10% | 0.79x | 1.7 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | WEAK 43/100 | HIGH 62/100 | Watch | WATCH |
| 11 | LTC/USD | 42.74 | 45.210 | 53.664 | +1.33% | +0.07% | 0.12x | 2.3 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.03883 | 42.241 | 47.088 | +1.28% | +0.15% | 0.44x | 2.6 | 2026-12-27T13:11:35.461351+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 62.295 | 49812.6 | +0.01% | 0.35x |
| 2 | ETH/USD | 61.099 | 1593.92 | +0.08% | 0.25x |
| 3 | SOL/USD | 59.780 | 60.4 | +0.03% | 1.35x |
| 4 | ALGO/USD | 57.372 | 0.10746 | -0.40% | 0.12x |
| 5 | TAO/USD | 56.105 | 186.9904 | +0.29% | 0.78x |
| 6 | ZEC/USD | 55.914 | 806.4 | +0.03% | 0.43x |
| 7 | UNI/USD | 54.667 | 4.649 | -0.65% | 3.91x |
| 8 | LTC/USD | 53.664 | 42.74 | +0.07% | 0.12x |
| 9 | SUI/USD | 47.546 | 0.5759 | +0.10% | 0.79x |
| 10 | NIGHT/USD | 47.088 | 0.03883 | +0.15% | 0.44x |
| 11 | LINK/USD | 41.858 | 7.87788 | +0.04% | 2.74x |
| 12 | TRX/USD | 36.057 | 0.287226 | +0.00% | 3.29x |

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

- Persisted scans: 5574; predictions: 53764; observations: 3365991.
- Matured sampled outcomes across 1/6/24/48h: 162953; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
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

**Writer:** 52112774330 · **Generation:** 5574 · **Legacy run:** 52112774330
**Main quote time:** 2026-12-27T13:11:44.074290+00:00 · **Legacy report time:** 2026-12-27T13:12:17.231638+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD | 4.649 | 66.41 | -0.65% | 3.91x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 2 | SOL/USD | 60.4 | 63.41 | +0.03% | 1.35x | MODERATE 67/100 | HIGH 55/100 | Watch |
| 3 | LINK/USD | 7.87788 | 57.05 | +0.04% | 2.74x | STRONG 74/100 | HIGH 55/100 | Watch |
| 4 | XBT/USD | 49812.6 | 55.85 | +0.01% | 0.35x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 186.9904 | 55.41 | +0.29% | 0.78x | MODERATE 58/100 | HIGH 62/100 | Watch |
| 6 | ETH/USD | 1593.92 | 54.04 | +0.08% | 0.25x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 7 | TRX/USD | 0.287226 | 51.06 | +0.00% | 3.29x | STRONG 71/100 | HIGH 60/100 | Watch |
| 8 | ZEC/USD | 806.4 | 50.38 | +0.03% | 0.43x | MODERATE 45/100 | VERY_HIGH 70/100 | Watch |
| 9 | ALGO/USD | 0.10746 | 46.53 | -0.40% | 0.12x | WEAK 28/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | SUI/USD | 0.5759 | 46.00 | +0.10% | 0.79x | WEAK 43/100 | HIGH 62/100 | Watch |
| 11 | LTC/USD | 42.74 | 45.21 | +0.07% | 0.12x | WEAK 43/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.03883 | 42.24 | +0.15% | 0.44x | WEAK 41/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | DGAI/USD | 0.69872 | 46.90 | +0.08% | 1.03x | 37408 | WEAK 38/100 | VERY_HIGH 74/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
