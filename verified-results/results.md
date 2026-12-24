# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-24T06:38:18.471516+00:00
**GitHub trigger:** scheduled (verified event=schedule; originating cron=2,7,12,17,22,27,32,37,42,47,52,57 * * * *, intended UTC minute=2,7,12,17,22,27,32,37,42,47,52,57; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/51527288016
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 7a04f1533f98df4f0f906bd3e70dc1149744678f (atomic ledger/results publication)
**Ledger generation:** 5246 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 624; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 606; valid market observations: 603; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | ZEC/USD | 721.45 | 75.070 | 61.236 | +1.37% | -0.23% | 5.01x | 6.6 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 68/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XRP/USD | 0.78692 | 60.075 | 66.373 | +1.63% | +0.09% | 0.33x | 0.1 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | XBT/USD | 47733.8 | 57.950 | 65.849 | +1.55% | -0.10% | 0.26x | 0.0 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 4 | ETH/USD | 1544.17 | 57.894 | 63.037 | +1.29% | -0.09% | 0.53x | 1.9 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 5 | PAXG/USD | 3629.52 | 57.698 | 42.537 | +1.01% | +0.03% | 77.98x | 0.0 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | STRONG 74/100 | HIGH 60/100 | Watch | WATCH |
| 6 | HYPE/USD | 69.01 | 56.713 | 63.317 | +1.29% | -0.12% | 0.40x | 1.4 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | CC/USD | 0.08186 | 56.518 | 56.250 | +3.62% | +0.70% | 0.68x | 9.8 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 58/100 | VERY_HIGH 75/100 | Watch | WATCH |
| 8 | TRX/USD | 0.285114 | 55.404 | 41.141 | +0.28% | -0.15% | 5.35x | 1.3 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 58/100 | HIGH 61/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501401 | 52.752 | 59.093 | +0.81% | +0.22% | 0.25x | 3.1 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | SOL/USD | 59.56 | 51.080 | 58.893 | +0.68% | +0.02% | 0.21x | 1.7 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | TAO/USD | 170.4243 | 50.849 | 58.373 | +0.98% | -0.51% | 0.51x | 7.0 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | LTC/USD | 42.46 | 50.249 | 47.432 | +0.45% | +0.26% | 1.15x | 4.7 | 2026-12-24T06:38:09.735572+00:00 | Not calibrated | MODERATE 60/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XRP/USD | 66.373 | 0.78692 | +0.09% | 0.33x |
| 2 | XBT/USD | 65.849 | 47733.8 | -0.10% | 0.26x |
| 3 | HYPE/USD | 63.317 | 69.01 | -0.12% | 0.40x |
| 4 | ETH/USD | 63.037 | 1544.17 | -0.09% | 0.53x |
| 5 | ZEC/USD | 61.236 | 721.45 | -0.23% | 5.01x |
| 6 | XDG/USD | 59.093 | 0.0501401 | +0.22% | 0.25x |
| 7 | SOL/USD | 58.893 | 59.56 | +0.02% | 0.21x |
| 8 | TAO/USD | 58.373 | 170.4243 | -0.51% | 0.51x |
| 9 | CC/USD | 56.250 | 0.08186 | +0.70% | 0.68x |
| 10 | LTC/USD | 47.432 | 42.46 | +0.26% | 1.15x |
| 11 | PAXG/USD | 42.537 | 3629.52 | +0.03% | 77.98x |
| 12 | TRX/USD | 41.141 | 0.285114 | -0.15% | 5.35x |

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

- Persisted scans: 5246; predictions: 50694; observations: 3168151.
- Matured sampled outcomes across 1/6/24/48h: 149660; gap abstentions: 49386. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 1091 (sampled only; not a success-rate estimate).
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

**Writer:** 51527288016 · **Generation:** 5246 · **Legacy run:** 51527288016
**Main quote time:** 2026-12-24T06:38:18.471516+00:00 · **Legacy report time:** 2026-12-24T06:39:03.049897+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | ZEC/USD | 721.45 | 75.07 | -0.23% | 5.01x | MODERATE 68/100 | HIGH 61/100 | Watch |
| 2 | XRP/USD | 0.78692 | 60.07 | +0.09% | 0.33x | MODERATE 50/100 | VERY_HIGH 70/100 | Watch |
| 3 | XBT/USD | 47733.8 | 57.95 | -0.10% | 0.26x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 4 | ETH/USD | 1544.17 | 57.89 | -0.09% | 0.53x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 5 | PAXG/USD | 3629.52 | 57.70 | +0.03% | 77.98x | STRONG 74/100 | HIGH 60/100 | Watch |
| 6 | HYPE/USD | 69.01 | 56.71 | -0.12% | 0.40x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | CC/USD | 0.08186 | 56.52 | +0.70% | 0.68x | MODERATE 58/100 | VERY_HIGH 75/100 | Watch |
| 8 | TRX/USD | 0.285114 | 55.40 | -0.15% | 5.35x | MODERATE 58/100 | HIGH 61/100 | Watch |
| 9 | XDG/USD | 0.0501401 | 52.75 | +0.22% | 0.25x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |
| 10 | SOL/USD | 59.56 | 51.08 | +0.02% | 0.21x | MODERATE 46/100 | VERY_HIGH 70/100 | Watch |
| 11 | TAO/USD | 170.4243 | 50.85 | -0.51% | 0.51x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | LTC/USD | 42.46 | 50.25 | +0.26% | 1.15x | MODERATE 60/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | HBAR/USD | 0.04629 | 58.86 | +0.39% | 3.59x | 3501 | STRONG 84/100 | HIGH 60/100 | Watch |

**Same-run overlap:** None
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
