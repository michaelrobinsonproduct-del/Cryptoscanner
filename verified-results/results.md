# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-03T16:58:57.193622+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47156194184
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 6a908c5ae4aaf5cc7adc98b4a3b4852468b1710c (atomic ledger/results publication)
**Ledger generation:** 2886 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 627; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 609; valid market observations: 609; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.05126 | 87.262 | 97.481 | +7.51% | -1.43% | 0.69x | 2.0 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 2 | NEAR/USD | 3.4043 | 85.514 | 99.853 | +8.37% | -1.30% | 0.22x | 0.3 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing | WATCH |
| 3 | TRUMP/USD | 0.8364 | 76.312 | 82.791 | +7.84% | -0.49% | 0.60x | 6.0 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 4 | XAUT/USD | 3720.6 | 72.757 | 58.093 | +2.44% | -0.07% | 3.34x | 0.3 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 5 | SHX/USD | 0.003407 | 71.259 | 73.959 | +6.47% | -0.09% | 0.77x | 5.9 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 41/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 6 | INJ/USD | 6.224 | 68.114 | 74.702 | +3.32% | -0.56% | 0.62x | 3.2 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 39/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | PAXG/USD | 3722.55 | 65.989 | 72.638 | +2.57% | -0.09% | 0.38x | 0.7 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 38/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PEARL/USD | 1.5273 | 64.411 | 70.038 | +4.36% | +0.04% | 0.42x | 14.4 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | MORPHO/USD | 1.61481 | 59.702 | 63.735 | +4.59% | -0.62% | 0.91x | 7.4 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 35/100 | VERY_HIGH 73/100 | Watch | WATCH |
| 10 | HYPE/USD | 65.48 | 57.184 | 67.540 | +2.01% | -0.54% | 0.24x | 3.1 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 11 | XPL/USD | 0.04732 | 54.351 | 61.444 | +4.11% | -0.90% | 0.74x | 2.1 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing | WATCH |
| 12 | HBAR/USD | 0.05101 | 51.404 | 58.292 | +2.06% | -0.35% | 0.49x | 3.9 | 2026-12-03T16:58:49.182349+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NEAR/USD | 99.853 | 3.4043 | -1.30% | 0.22x |
| 2 | NIGHT/USD | 97.481 | 0.05126 | -1.43% | 0.69x |
| 3 | TRUMP/USD | 82.791 | 0.8364 | -0.49% | 0.60x |
| 4 | INJ/USD | 74.702 | 6.224 | -0.56% | 0.62x |
| 5 | SHX/USD | 73.959 | 0.003407 | -0.09% | 0.77x |
| 6 | PAXG/USD | 72.638 | 3722.55 | -0.09% | 0.38x |
| 7 | PEARL/USD | 70.038 | 1.5273 | +0.04% | 0.42x |
| 8 | HYPE/USD | 67.540 | 65.48 | -0.54% | 0.24x |
| 9 | MORPHO/USD | 63.735 | 1.61481 | -0.62% | 0.91x |
| 10 | XPL/USD | 61.444 | 0.04732 | -0.90% | 0.74x |
| 11 | HBAR/USD | 58.292 | 0.05101 | -0.35% | 0.49x |
| 12 | XAUT/USD | 58.093 | 3720.6 | -0.07% | 3.34x |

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

- Persisted scans: 2886; predictions: 26335; observations: 1750535.
- Matured sampled outcomes across 1/6/24/48h: 72986; gap abstentions: 27771. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 398 (sampled only; not a success-rate estimate).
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

**Writer:** 47156194184 · **Generation:** 2886 · **Legacy run:** 47156194184
**Main quote time:** 2026-12-03T16:58:57.193622+00:00 · **Legacy report time:** 2026-12-03T16:59:37.256172+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.05126 | 87.26 | -1.43% | 0.69x | MODERATE 49/100 | VERY_HIGH 80/100 | Do nothing |
| 2 | NEAR/USD | 3.4043 | 85.51 | -1.30% | 0.22x | MODERATE 48/100 | VERY_HIGH 80/100 | Do nothing |
| 3 | TRUMP/USD | 0.8364 | 76.31 | -0.49% | 0.60x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 4 | XAUT/USD | 3720.6 | 72.76 | -0.07% | 3.34x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 5 | SHX/USD | 0.003407 | 71.26 | -0.09% | 0.77x | WEAK 41/100 | VERY_HIGH 73/100 | Watch |
| 6 | INJ/USD | 6.224 | 68.11 | -0.56% | 0.62x | WEAK 39/100 | VERY_HIGH 76/100 | Watch |
| 7 | PAXG/USD | 3722.55 | 65.99 | -0.09% | 0.38x | WEAK 38/100 | VERY_HIGH 76/100 | Watch |
| 8 | PEARL/USD | 1.5273 | 64.41 | +0.04% | 0.42x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 9 | MORPHO/USD | 1.61481 | 59.70 | -0.62% | 0.91x | WEAK 35/100 | VERY_HIGH 73/100 | Watch |
| 10 | HYPE/USD | 65.48 | 57.18 | -0.54% | 0.24x | WEAK 34/100 | VERY_HIGH 76/100 | Do nothing |
| 11 | XPL/USD | 0.04732 | 54.35 | -0.90% | 0.74x | WEAK 32/100 | VERY_HIGH 81/100 | Do nothing |
| 12 | HBAR/USD | 0.05101 | 51.40 | -0.35% | 0.49x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |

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
