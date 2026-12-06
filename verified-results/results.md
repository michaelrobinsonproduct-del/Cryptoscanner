# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T22:42:42.979812+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47711427506
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 3136a2020c733aa7c5dfd18df3182387fa099566 (atomic ledger/results publication)
**Ledger generation:** 3306 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 608; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | XDG/USD | 0.0485386 | 109.849 | 99.712 | +9.10% | -0.97% | 2.62x | 0.6 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | XBT/USD | 45885.4 | 106.505 | 98.692 | +6.64% | -1.19% | 2.38x | 2.6 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | STRONG 80/100 | HIGH 65/100 | Watch | WATCH |
| 3 | SOL/USD | 60.58 | 100.365 | 99.174 | +7.13% | -0.80% | 1.52x | 1.7 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 4 | TAO/USD | 154.7236 | 94.614 | 95.334 | +7.35% | -1.17% | 1.51x | 9.3 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 67/100 | HIGH 65/100 | Watch | WATCH |
| 5 | ETH/USD | 1429.25 | 93.515 | 98.985 | +7.63% | -0.81% | 0.86x | 2.0 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 6 | XRP/USD | 0.76704 | 91.805 | 82.801 | +4.06% | -0.74% | 2.27x | 1.3 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | STRONG 76/100 | HIGH 61/100 | Watch | WATCH |
| 7 | SUI/USD | 0.5825 | 90.678 | 80.110 | +3.83% | -0.89% | 7.16x | 3.4 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 8 | UNI/USD | 3.9957 | 87.332 | 93.171 | +6.70% | -1.21% | 1.02x | 4.2 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing | WATCH |
| 9 | INJ/USD | 5.295 | 86.467 | 96.220 | +8.53% | -0.77% | 0.41x | 7.6 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 48/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 10 | LTC/USD | 34.09 | 83.838 | 93.700 | +5.74% | -0.76% | 0.39x | 2.9 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | HYPE/USD | 62.16 | 83.365 | 94.273 | +5.84% | -1.05% | 0.44x | 3.2 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 80/100 | Watch | WATCH |
| 12 | QNT/USD | 119.39 | 81.405 | 94.039 | +6.83% | -1.36% | 0.42x | 7.5 | 2026-12-06T22:42:34.997980+00:00 | Not calibrated | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XDG/USD | 99.712 | 0.0485386 | -0.97% | 2.62x |
| 2 | SOL/USD | 99.174 | 60.58 | -0.80% | 1.52x |
| 3 | ETH/USD | 98.985 | 1429.25 | -0.81% | 0.86x |
| 4 | XBT/USD | 98.692 | 45885.4 | -1.19% | 2.38x |
| 5 | INJ/USD | 96.220 | 5.295 | -0.77% | 0.41x |
| 6 | TAO/USD | 95.334 | 154.7236 | -1.17% | 1.51x |
| 7 | HYPE/USD | 94.273 | 62.16 | -1.05% | 0.44x |
| 8 | QNT/USD | 94.039 | 119.39 | -1.36% | 0.42x |
| 9 | LTC/USD | 93.700 | 34.09 | -0.76% | 0.39x |
| 10 | UNI/USD | 93.171 | 3.9957 | -1.21% | 1.02x |
| 11 | XRP/USD | 82.801 | 0.76704 | -0.74% | 2.27x |
| 12 | SUI/USD | 80.110 | 0.5825 | -0.89% | 7.16x |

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

- Persisted scans: 3306; predictions: 30633; observations: 2005113.
- Matured sampled outcomes across 1/6/24/48h: 86273; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 587 (sampled only; not a success-rate estimate).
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

**Writer:** 47711427506 · **Generation:** 3306 · **Legacy run:** 47711427506
**Main quote time:** 2026-12-06T22:42:42.979812+00:00 · **Legacy report time:** 2026-12-06T22:43:17.381175+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | XDG/USD | 0.0485386 | 109.85 | -0.97% | 2.62x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | XBT/USD | 45885.4 | 106.50 | -1.19% | 2.38x | STRONG 80/100 | HIGH 65/100 | Watch |
| 3 | SOL/USD | 60.58 | 100.36 | -0.80% | 1.52x | STRONG 70/100 | HIGH 61/100 | Watch |
| 4 | TAO/USD | 154.7236 | 94.61 | -1.17% | 1.51x | MODERATE 67/100 | HIGH 65/100 | Watch |
| 5 | ETH/USD | 1429.25 | 93.52 | -0.81% | 0.86x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 6 | XRP/USD | 0.76704 | 91.81 | -0.74% | 2.27x | STRONG 76/100 | HIGH 61/100 | Watch |
| 7 | SUI/USD | 0.5825 | 90.68 | -0.89% | 7.16x | STRONG 75/100 | HIGH 61/100 | Watch |
| 8 | UNI/USD | 3.9957 | 87.33 | -1.21% | 1.02x | MODERATE 54/100 | VERY_HIGH 72/100 | Do nothing |
| 9 | INJ/USD | 5.295 | 86.47 | -0.77% | 0.41x | MODERATE 48/100 | VERY_HIGH 76/100 | Watch |
| 10 | LTC/USD | 34.09 | 83.84 | -0.76% | 0.39x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 11 | HYPE/USD | 62.16 | 83.37 | -1.05% | 0.44x | MODERATE 47/100 | VERY_HIGH 80/100 | Watch |
| 12 | QNT/USD | 119.39 | 81.40 | -1.36% | 0.42x | MODERATE 46/100 | VERY_HIGH 80/100 | Do nothing |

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
