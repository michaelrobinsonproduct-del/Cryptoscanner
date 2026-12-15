# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-15T01:09:45.263658+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49434960833
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 61782e33175fd1945cf5670a702e92458a0df825 (atomic ledger/results publication)
**Ledger generation:** 4183 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 5s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 621; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 603; valid market observations: 602; OHLC screened: 13.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XRP/USD | 0.74815 | 54.866 | 57.334 | +0.37% | -0.08% | 0.79x | 0.5 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | WEAK 32/100 | HIGH 68/100 | Do nothing | WATCH |
| 2 | LTC/USD | 39.87 | 53.465 | 58.341 | +0.66% | +0.08% | 0.47x | 2.5 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | USELESS/USD | 0.07856 | 53.378 | 58.976 | +4.33% | +0.67% | 0.11x | 12.7 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 81/100 | Watch | WATCH |
| 4 | CAP/USD | 0.129204 | 50.644 | 33.135 | +0.60% | +0.50% | 3.81x | 17.4 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 5 | ETH/USD | 1387.97 | 50.562 | 57.195 | +0.32% | -0.03% | 0.35x | 0.1 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 6 | XAUT/USD | 3659.6 | 48.613 | 34.350 | +0.35% | -0.15% | 3.01x | 0.3 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | MODERATE 54/100 | HIGH 66/100 | Watch | WATCH |
| 7 | MON/USD | 0.0074 | 48.517 | 46.800 | +1.79% | +1.10% | 0.62x | 13.5 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | ALGO/USD | 0.09156 | 44.145 | 45.366 | +0.62% | +0.79% | 0.48x | 7.7 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | FIGHT/USD | 0.04154 | 27.042 | 31.093 | +0.97% | -0.12% | 0.66x | 19.4 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | WEAK 14/100 | EXTREME 87/100 | Do nothing | WATCH |
| 10 | ICNT/USD | 0.4385 | 26.453 | 30.459 | +0.53% | -0.53% | 0.86x | 20.6 | 2026-12-15T01:09:40.688670+00:00 | Not calibrated | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | USELESS/USD | 58.976 | 0.07856 | +0.67% | 0.11x |
| 2 | LTC/USD | 58.341 | 39.87 | +0.08% | 0.47x |
| 3 | XRP/USD | 57.334 | 0.74815 | -0.08% | 0.79x |
| 4 | ETH/USD | 57.195 | 1387.97 | -0.03% | 0.35x |
| 5 | MON/USD | 46.800 | 0.0074 | +1.10% | 0.62x |
| 6 | ALGO/USD | 45.366 | 0.09156 | +0.79% | 0.48x |
| 7 | XAUT/USD | 34.350 | 3659.6 | -0.15% | 3.01x |
| 8 | CAP/USD | 33.135 | 0.129204 | +0.50% | 3.81x |
| 9 | FIGHT/USD | 31.093 | 0.04154 | -0.12% | 0.66x |
| 10 | ICNT/USD | 30.459 | 0.4385 | -0.53% | 0.86x |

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

- Persisted scans: 4183; predictions: 40182; observations: 2530512.
- Matured sampled outcomes across 1/6/24/48h: 119905; gap abstentions: 36561. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 977 (sampled only; not a success-rate estimate).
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

**Writer:** 49434960833 · **Generation:** 4183 · **Legacy run:** 49434960833
**Main quote time:** 2026-12-15T01:09:45.263658+00:00 · **Legacy report time:** 2026-12-15T01:10:07.499433+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XRP/USD | 0.74815 | 54.87 | -0.08% | 0.79x | WEAK 32/100 | HIGH 68/100 | Do nothing |
| 2 | LTC/USD | 39.87 | 53.46 | +0.08% | 0.47x | MODERATE 47/100 | VERY_HIGH 70/100 | Watch |
| 3 | USELESS/USD | 0.07856 | 53.38 | +0.67% | 0.11x | MODERATE 52/100 | VERY_HIGH 81/100 | Watch |
| 4 | CAP/USD ⭐ | 0.129204 | 50.64 | +0.50% | 3.81x | STRONG 85/100 | HIGH 61/100 | Consider small entry |
| 5 | ETH/USD | 1387.97 | 50.56 | -0.03% | 0.35x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 6 | XAUT/USD | 3659.6 | 48.61 | -0.15% | 3.01x | MODERATE 54/100 | HIGH 66/100 | Watch |
| 7 | MON/USD | 0.0074 | 48.52 | +1.10% | 0.62x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 8 | ALGO/USD | 0.09156 | 44.15 | +0.79% | 0.48x | MODERATE 52/100 | VERY_HIGH 70/100 | Watch |
| 9 | FIGHT/USD | 0.04154 | 27.04 | -0.12% | 0.66x | WEAK 14/100 | EXTREME 87/100 | Do nothing |
| 10 | ICNT/USD | 0.4385 | 26.45 | -0.53% | 0.86x | WEAK 8/100 | VERY_HIGH 80/100 | Do nothing |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | CAP/USD ⭐ | 0.129204 | 56.63 | +0.67% | 7.94x | 9992 | STRONG 93/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** CAP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
