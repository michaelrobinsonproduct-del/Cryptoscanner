# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-16T02:23:50.756546+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/49700498926
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** efc9f86fefcf51ba36fff60d20fad3e206f527b9 (atomic ledger/results publication)
**Ledger generation:** 4324 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 596; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | PONS/USD | 0.143 | 66.522 | 56.830 | +4.15% | +1.14% | 1.40x | 7.0 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | STRONG 78/100 | HIGH 67/100 | Watch | WATCH |
| 2 | NEAR/USD | 2.3581 | 62.828 | 60.382 | +1.16% | -0.53% | 1.51x | 5.5 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | MODERATE 51/100 | HIGH 61/100 | Watch | WATCH |
| 3 | LTC/USD | 41.54 | 62.300 | 66.214 | +2.29% | -0.60% | 0.91x | 9.6 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 36/100 | HIGH 68/100 | Watch | WATCH |
| 4 | SUI/USD | 0.5359 | 59.985 | 62.796 | +1.25% | -0.39% | 0.91x | 1.9 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 35/100 | HIGH 68/100 | Watch | WATCH |
| 5 | TAO/USD | 145.9242 | 59.497 | 59.752 | +1.05% | -0.15% | 1.05x | 5.2 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 40/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XBT/USD | 44659.2 | 55.964 | 61.642 | +0.95% | -0.15% | 0.51x | 0.0 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 7 | SOL/USD | 55.23 | 54.419 | 59.330 | +0.75% | -0.24% | 0.63x | 1.8 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 8 | XLM/USD | 0.117225 | 53.299 | 52.434 | +0.53% | -0.17% | 1.17x | 1.5 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 37/100 | HIGH 68/100 | Watch | WATCH |
| 9 | ETH/USD | 1388.45 | 52.389 | 59.355 | +0.67% | -0.33% | 0.47x | 0.7 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 10 | HBAR/USD | 0.04559 | 52.125 | 48.132 | +1.56% | -0.04% | 1.42x | 2.2 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | MODERATE 46/100 | HIGH 61/100 | Watch | WATCH |
| 11 | ZEC/USD | 623.07 | 50.489 | 59.322 | +0.98% | -0.30% | 0.27x | 5.1 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing | WATCH |
| 12 | AVAX/USD | 5.545 | 50.459 | 44.984 | +1.00% | -0.14% | 1.62x | 3.6 | 2026-12-16T02:23:41.896611+00:00 | Not calibrated | MODERATE 45/100 | HIGH 61/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | LTC/USD | 66.214 | 41.54 | -0.60% | 0.91x |
| 2 | SUI/USD | 62.796 | 0.5359 | -0.39% | 0.91x |
| 3 | XBT/USD | 61.642 | 44659.2 | -0.15% | 0.51x |
| 4 | NEAR/USD | 60.382 | 2.3581 | -0.53% | 1.51x |
| 5 | TAO/USD | 59.752 | 145.9242 | -0.15% | 1.05x |
| 6 | ETH/USD | 59.355 | 1388.45 | -0.33% | 0.47x |
| 7 | SOL/USD | 59.330 | 55.23 | -0.24% | 0.63x |
| 8 | ZEC/USD | 59.322 | 623.07 | -0.30% | 0.27x |
| 9 | PONS/USD | 56.830 | 0.143 | +1.14% | 1.40x |
| 10 | XLM/USD | 52.434 | 0.117225 | -0.17% | 1.17x |
| 11 | HBAR/USD | 48.132 | 0.04559 | -0.04% | 1.42x |
| 12 | AVAX/USD | 44.984 | 5.545 | -0.14% | 1.62x |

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

- Persisted scans: 4324; predictions: 41782; observations: 2614531.
- Matured sampled outcomes across 1/6/24/48h: 123275; gap abstentions: 38847. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 982 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 6; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 49700498926 · **Generation:** 4324 · **Legacy run:** 49700498926
**Main quote time:** 2026-12-16T02:23:50.756546+00:00 · **Legacy report time:** 2026-12-16T02:24:17.670810+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.143 | 66.52 | +1.14% | 1.40x | STRONG 88/100 | HIGH 67/100 | Watch |
| 2 | NEAR/USD | 2.3581 | 62.83 | -0.53% | 1.51x | MODERATE 51/100 | HIGH 61/100 | Watch |
| 3 | LTC/USD | 41.54 | 62.30 | -0.60% | 0.91x | WEAK 36/100 | HIGH 68/100 | Watch |
| 4 | SUI/USD | 0.5359 | 59.99 | -0.39% | 0.91x | WEAK 35/100 | HIGH 68/100 | Watch |
| 5 | TAO/USD | 145.9242 | 59.50 | -0.15% | 1.05x | WEAK 40/100 | HIGH 68/100 | Watch |
| 6 | XBT/USD | 44659.2 | 55.96 | -0.15% | 0.51x | WEAK 33/100 | VERY_HIGH 76/100 | Do nothing |
| 7 | SOL/USD | 55.23 | 54.42 | -0.24% | 0.63x | WEAK 32/100 | VERY_HIGH 76/100 | Do nothing |
| 8 | XLM/USD | 0.117225 | 53.30 | -0.17% | 1.17x | WEAK 37/100 | HIGH 68/100 | Watch |
| 9 | ETH/USD | 1388.45 | 52.39 | -0.33% | 0.47x | WEAK 31/100 | VERY_HIGH 76/100 | Do nothing |
| 10 | HBAR/USD | 0.04559 | 52.13 | -0.04% | 1.42x | MODERATE 46/100 | HIGH 61/100 | Watch |
| 11 | ZEC/USD | 623.07 | 50.49 | -0.30% | 0.27x | WEAK 30/100 | VERY_HIGH 76/100 | Do nothing |
| 12 | AVAX/USD | 5.545 | 50.46 | -0.14% | 1.62x | MODERATE 45/100 | HIGH 61/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | PONS/USD ⭐ | 0.1424 | 72.35 | +1.14% | 1.40x | 4448 | STRONG 81/100 | VERY_HIGH 79/100 | Watch |
| 2 | DRV/USD | 0.31778 | 63.31 | +0.34% | 2.55x | 2090 | STRONG 77/100 | VERY_HIGH 72/100 | Watch |
| 3 | INJ/USD | 4.785 | 62.74 | +0.17% | 5.89x | 4313 | STRONG 76/100 | HIGH 55/100 | Watch |

**Same-run overlap:** PONS/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
