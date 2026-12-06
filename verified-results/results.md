# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T13:17:05.206102+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47653821736
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 233ed15a4b56a9422281ad3d40a1b7f0bf27e486 (atomic ledger/results publication)
**Ledger generation:** 3248 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | UNI/USD | 4.0165 | 103.920 | 96.757 | +7.26% | +0.14% | 1.65x | 6.5 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 85/100 | HIGH 55/100 | Watch | WATCH |
| 2 | INJ/USD | 5.39 | 101.343 | 97.214 | +10.47% | -0.22% | 1.52x | 5.6 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 70/100 | HIGH 61/100 | Watch | WATCH |
| 3 | AAVE/USD | 83.76 | 99.740 | 87.309 | +9.82% | -0.44% | 2.46x | 6.0 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | HYPE/USD | 62.9 | 98.530 | 97.615 | +7.10% | +1.17% | 0.51x | 4.8 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 5 | TAO/USD | 155.0001 | 97.740 | 98.676 | +7.54% | +0.32% | 0.75x | 2.6 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XBT/USD | 46577.1 | 97.378 | 99.989 | +8.25% | +0.38% | 0.55x | 0.0 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 79/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | SOL/USD | 61.24 | 95.841 | 99.183 | +8.29% | +0.05% | 0.64x | 1.6 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | MODERATE 68/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | ETH/USD | 1428.8 | 94.826 | 99.510 | +7.60% | -0.12% | 0.59x | 1.0 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | MODERATE 52/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 9 | XRP/USD | 0.77814 | 94.670 | 93.930 | +5.57% | +0.73% | 0.71x | 0.1 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 77/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0484925 | 94.447 | 98.316 | +8.99% | -0.50% | 0.86x | 3.4 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | MODERATE 52/100 | HIGH 68/100 | Watch | WATCH |
| 11 | SUI/USD | 0.5944 | 89.241 | 94.147 | +5.95% | +0.27% | 0.37x | 5.1 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | NIGHT/USD | 0.04547 | 89.139 | 85.849 | +5.40% | +0.37% | 1.14x | 2.2 | 2026-12-06T13:16:58.771579+00:00 | Not calibrated | STRONG 80/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XBT/USD | 99.989 | 46577.1 | +0.38% | 0.55x |
| 2 | ETH/USD | 99.510 | 1428.8 | -0.12% | 0.59x |
| 3 | SOL/USD | 99.183 | 61.24 | +0.05% | 0.64x |
| 4 | TAO/USD | 98.676 | 155.0001 | +0.32% | 0.75x |
| 5 | XDG/USD | 98.316 | 0.0484925 | -0.50% | 0.86x |
| 6 | HYPE/USD | 97.615 | 62.9 | +1.17% | 0.51x |
| 7 | INJ/USD | 97.214 | 5.39 | -0.22% | 1.52x |
| 8 | UNI/USD | 96.757 | 4.0165 | +0.14% | 1.65x |
| 9 | SUI/USD | 94.147 | 0.5944 | +0.27% | 0.37x |
| 10 | XRP/USD | 93.930 | 0.77814 | +0.73% | 0.71x |
| 11 | AAVE/USD | 87.309 | 83.76 | -0.44% | 2.46x |
| 12 | NIGHT/USD | 85.849 | 0.04547 | +0.37% | 1.14x |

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

- Persisted scans: 3248; predictions: 29937; observations: 1969882.
- Matured sampled outcomes across 1/6/24/48h: 83993; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 528 (sampled only; not a success-rate estimate).
- False positives / missed movers: NOT VERIFIED without eligible continuous outcome coverage.
- Baseline vs challenger: recorded as-of; unbiased held-out lift NOT MEASURED.
- Online Kraken /USD stablecoin-base pairs excluded: 18 (counted from this scan's online AssetPairs metadata, not inferred from price).
- Stablecoin base exclusions: BRL1, BUSD, DAI, EUR, EURC, EUROP, EURQ, EURR, EURT, FDUSD, FRAX, GUSD, PYUSD, QCAD, RLUSD, TGBP, TUSD, USD, USD1, USDC, USDD, USDE, USDG, USDQ, USDR, USDS, USDT, ZUSD.
- DEX: NOT USED; no DEX freshness gate.
- OHLC screening abstentions: 4; details in immutable scan JSON artifact.
- Storage: ledger and results published in one non-force Git commit and read back. Independent artifact recovery is NOT VERIFIED by this scan alone.
- Errors: none in successful committed scan; a failed workflow must not publish a SUCCESS report.

# Cryptoscanner — challenger and independent legacy-inspired WATCH

Paper only · risk is high or higher · 30%+ in 48h probability NOT CALIBRATED
Signal confidence 0–100 means setup strength only, NOT a win probability. Actions are research guidance; no trade authorization.

**Writer:** 47653821736 · **Generation:** 3248 · **Legacy run:** 47653821736
**Main quote time:** 2026-12-06T13:17:05.206102+00:00 · **Legacy report time:** 2026-12-06T13:17:41.002921+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.0165 | 103.92 | +0.14% | 1.65x | STRONG 95/100 | HIGH 55/100 | Watch |
| 2 | INJ/USD | 5.39 | 101.34 | -0.22% | 1.52x | STRONG 70/100 | HIGH 61/100 | Watch |
| 3 | AAVE/USD | 83.76 | 99.74 | -0.44% | 2.46x | STRONG 80/100 | HIGH 61/100 | Watch |
| 4 | HYPE/USD | 62.9 | 98.53 | +1.17% | 0.51x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 5 | TAO/USD | 155.0001 | 97.74 | +0.32% | 0.75x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 6 | XBT/USD | 46577.1 | 97.38 | +0.38% | 0.55x | STRONG 79/100 | VERY_HIGH 70/100 | Watch |
| 7 | SOL/USD | 61.24 | 95.84 | +0.05% | 0.64x | MODERATE 68/100 | VERY_HIGH 70/100 | Watch |
| 8 | ETH/USD | 1428.8 | 94.83 | -0.12% | 0.59x | MODERATE 52/100 | VERY_HIGH 76/100 | Watch |
| 9 | XRP/USD | 0.77814 | 94.67 | +0.73% | 0.71x | STRONG 77/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0484925 | 94.45 | -0.50% | 0.86x | MODERATE 52/100 | HIGH 68/100 | Watch |
| 11 | SUI/USD | 0.5944 | 89.24 | +0.27% | 0.37x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 12 | NIGHT/USD | 0.04547 | 89.14 | +0.37% | 1.14x | STRONG 80/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | UNI/USD ⭐ | 4.011 | 90.02 | +0.14% | 1.65x | 16438 | STRONG 90/100 | HIGH 55/100 | Watch |
| 2 | NEAR/USD | 2.9384 | 88.90 | +0.23% | 1.11x | 32987 | STRONG 79/100 | HIGH 62/100 | Watch |

**Same-run overlap:** UNI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
