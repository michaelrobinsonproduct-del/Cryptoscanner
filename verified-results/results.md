# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-27T16:47:21.142491+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/52139086546
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 6c13973ca28d09c3d7bbfe568a528eb91e095967 (atomic ledger/results publication)
**Ledger generation:** 5589 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 604; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XBT/USD | 49870.5 | 78.961 | 63.118 | +1.16% | +0.17% | 2.85x | 0.0 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | STRONG 84/100 | HIGH 55/100 | Watch | WATCH |
| 2 | NIGHT/USD | 0.03932 | 73.204 | 58.331 | +2.56% | -0.03% | 3.30x | 2.5 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 67/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 42.56 | 64.792 | 50.262 | +0.90% | -0.09% | 9.24x | 4.7 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 4 | DGAI/USD | 0.71045 | 58.417 | 59.270 | +3.10% | +0.00% | 0.91x | 11.1 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 5 | SOL/USD | 60.56 | 58.137 | 61.651 | +1.07% | +0.10% | 0.60x | 1.7 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XMR/USD | 392.64 | 57.740 | 57.653 | +0.91% | +0.22% | 0.90x | 7.4 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 59/100 | HIGH 62/100 | Watch | WATCH |
| 7 | ZEC/USD | 810.86 | 56.267 | 60.364 | +0.90% | +0.42% | 0.38x | 1.9 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1594.18 | 55.001 | 62.092 | +1.02% | +0.09% | 0.24x | 0.1 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | BNB/USD | 469.83 | 51.706 | 35.843 | +0.69% | +0.17% | 3.13x | 3.0 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | STRONG 71/100 | HIGH 60/100 | Watch | WATCH |
| 10 | PUMP/USD | 0.003254 | 48.739 | 59.530 | +3.99% | -0.79% | 0.32x | 6.1 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 11 | UNI/USD | 4.5908 | 44.602 | 48.671 | +1.03% | +0.19% | 0.50x | 6.1 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | SUI/USD | 0.5734 | 37.563 | 45.903 | +0.56% | +0.14% | 0.10x | 1.7 | 2026-12-27T16:47:14.865038+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 63.118 | 49870.5 | +0.17% | 2.85x |
| 2 | ETH/USD | 62.092 | 1594.18 | +0.09% | 0.24x |
| 3 | SOL/USD | 61.651 | 60.56 | +0.10% | 0.60x |
| 4 | ZEC/USD | 60.364 | 810.86 | +0.42% | 0.38x |
| 5 | PUMP/USD | 59.530 | 0.003254 | -0.79% | 0.32x |
| 6 | DGAI/USD | 59.270 | 0.71045 | +0.00% | 0.91x |
| 7 | NIGHT/USD | 58.331 | 0.03932 | -0.03% | 3.30x |
| 8 | XMR/USD | 57.653 | 392.64 | +0.22% | 0.90x |
| 9 | LTC/USD | 50.262 | 42.56 | -0.09% | 9.24x |
| 10 | UNI/USD | 48.671 | 4.5908 | +0.19% | 0.50x |
| 11 | SUI/USD | 45.903 | 0.5734 | +0.14% | 0.10x |
| 12 | BNB/USD | 35.843 | 469.83 | +0.17% | 3.13x |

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

- Persisted scans: 5589; predictions: 53940; observations: 3375051.
- Matured sampled outcomes across 1/6/24/48h: 163592; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1134 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 9; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 52139086546 · **Generation:** 5589 · **Legacy run:** 52139086546
**Main quote time:** 2026-12-27T16:47:21.142491+00:00 · **Legacy report time:** 2026-12-27T16:47:51.186274+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49870.5 | 78.96 | +0.17% | 2.85x | STRONG 94/100 | HIGH 55/100 | Watch |
| 2 | NIGHT/USD | 0.03932 | 73.20 | -0.03% | 3.30x | MODERATE 67/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 42.56 | 64.79 | -0.09% | 9.24x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 4 | DGAI/USD | 0.71045 | 58.42 | +0.00% | 0.91x | WEAK 44/100 | HIGH 68/100 | Watch |
| 5 | SOL/USD | 60.56 | 58.14 | +0.10% | 0.60x | MODERATE 49/100 | VERY_HIGH 70/100 | Watch |
| 6 | XMR/USD | 392.64 | 57.74 | +0.22% | 0.90x | MODERATE 59/100 | HIGH 62/100 | Watch |
| 7 | ZEC/USD | 810.86 | 56.27 | +0.42% | 0.38x | MODERATE 58/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1594.18 | 55.00 | +0.09% | 0.24x | MODERATE 48/100 | VERY_HIGH 70/100 | Watch |
| 9 | BNB/USD | 469.83 | 51.71 | +0.17% | 3.13x | STRONG 71/100 | HIGH 60/100 | Watch |
| 10 | PUMP/USD | 0.003254 | 48.74 | -0.79% | 0.32x | WEAK 29/100 | VERY_HIGH 81/100 | Do nothing |
| 11 | UNI/USD | 4.5908 | 44.60 | +0.19% | 0.50x | WEAK 42/100 | VERY_HIGH 70/100 | Watch |
| 12 | SUI/USD | 0.5734 | 37.56 | +0.14% | 0.10x | WEAK 39/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | XBT/USD ⭐ | 49870.4 | 73.79 | +0.17% | 2.85x | 115336 | STRONG 92/100 | HIGH 55/100 | Watch |

**Same-run overlap:** XBT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
