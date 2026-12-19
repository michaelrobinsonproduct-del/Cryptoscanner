# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T23:42:49.549457+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50554422325
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** 3c5e04a816f5587c69b791c0f0b0e4e4a193f171 (atomic ledger/results publication)
**Ledger generation:** 4728 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 60.38 | 95.415 | 86.812 | +4.66% | +0.25% | 1.74x | 1.7 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | PEPE/USD | 4.129e-06 | 94.477 | 81.145 | +4.29% | -0.05% | 2.36x | 4.8 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 77/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1563.99 | 94.077 | 77.794 | +3.26% | +0.26% | 4.58x | 0.1 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | TAO/USD | 178.8087 | 90.547 | 97.832 | +8.88% | -0.04% | 0.29x | 4.3 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | MODERATE 50/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03897 | 89.775 | 84.383 | +8.61% | +0.03% | 1.53x | 10.3 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 6 | XMR/USD | 379.38 | 89.090 | 94.230 | +5.98% | +0.34% | 0.32x | 5.3 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 43.84 | 85.179 | 87.233 | +4.93% | +0.09% | 0.75x | 4.6 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | MODERATE 63/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 8 | XRP/USD | 0.79405 | 84.485 | 76.754 | +3.12% | +0.05% | 1.75x | 0.1 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 9 | XDG/USD | 0.0501429 | 83.984 | 79.838 | +4.71% | +0.09% | 1.37x | 2.1 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | STRONG 77/100 | HIGH 55/100 | Watch | WATCH |
| 10 | ENA/USD | 0.1333 | 80.223 | 92.493 | +10.81% | -0.81% | 0.18x | 15.0 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | WEAK 40/100 | VERY_HIGH 82/100 | Watch | WATCH |
| 11 | SUI/USD | 0.6102 | 79.759 | 77.411 | +3.32% | +0.07% | 1.20x | 1.6 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | MODERATE 65/100 | HIGH 62/100 | Watch | WATCH |
| 12 | XBT/USD | 47078.8 | 72.818 | 76.107 | +3.02% | +0.02% | 0.66x | 0.0 | 2026-12-19T23:42:41.481467+00:00 | Not calibrated | MODERATE 56/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 97.832 | 178.8087 | -0.04% | 0.29x |
| 2 | XMR/USD | 94.230 | 379.38 | +0.34% | 0.32x |
| 3 | ENA/USD | 92.493 | 0.1333 | -0.81% | 0.18x |
| 4 | LTC/USD | 87.233 | 43.84 | +0.09% | 0.75x |
| 5 | SOL/USD | 86.812 | 60.38 | +0.25% | 1.74x |
| 6 | NIGHT/USD | 84.383 | 0.03897 | +0.03% | 1.53x |
| 7 | PEPE/USD | 81.145 | 4.129e-06 | -0.05% | 2.36x |
| 8 | XDG/USD | 79.838 | 0.0501429 | +0.09% | 1.37x |
| 9 | ETH/USD | 77.794 | 1563.99 | +0.26% | 4.58x |
| 10 | SUI/USD | 77.411 | 0.6102 | +0.07% | 1.20x |
| 11 | XRP/USD | 76.754 | 0.79405 | +0.05% | 1.75x |
| 12 | XBT/USD | 76.107 | 47078.8 | +0.02% | 0.66x |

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

- Persisted scans: 4728; predictions: 46600; observations: 2856967.
- Matured sampled outcomes across 1/6/24/48h: 137278; gap abstentions: 45098. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50554422325 · **Generation:** 4728 · **Legacy run:** 50554422325
**Main quote time:** 2026-12-19T23:42:49.549457+00:00 · **Legacy report time:** 2026-12-19T23:43:20.725316+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 60.38 | 95.42 | +0.25% | 1.74x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | PEPE/USD | 4.129e-06 | 94.48 | -0.05% | 2.36x | STRONG 77/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD ⭐ | 1563.99 | 94.08 | +0.26% | 4.58x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | TAO/USD | 178.8087 | 90.55 | -0.04% | 0.29x | MODERATE 50/100 | VERY_HIGH 76/100 | Watch |
| 5 | NIGHT/USD | 0.03897 | 89.77 | +0.03% | 1.53x | STRONG 75/100 | HIGH 61/100 | Watch |
| 6 | XMR/USD | 379.38 | 89.09 | +0.34% | 0.32x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD | 43.84 | 85.18 | +0.09% | 0.75x | MODERATE 63/100 | VERY_HIGH 70/100 | Watch |
| 8 | XRP/USD | 0.79405 | 84.48 | +0.05% | 1.75x | STRONG 77/100 | HIGH 55/100 | Watch |
| 9 | XDG/USD ⭐ | 0.0501429 | 83.98 | +0.09% | 1.37x | STRONG 87/100 | HIGH 55/100 | Watch |
| 10 | ENA/USD | 0.1333 | 80.22 | -0.81% | 0.18x | WEAK 40/100 | VERY_HIGH 82/100 | Watch |
| 11 | SUI/USD ⭐ | 0.6102 | 79.76 | +0.07% | 1.20x | STRONG 75/100 | HIGH 62/100 | Watch |
| 12 | XBT/USD | 47078.8 | 72.82 | +0.02% | 0.66x | MODERATE 56/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1563.85 | 99.66 | +0.26% | 4.58x | 45423 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.38 | 97.06 | +0.25% | 1.74x | 34444 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | XDG/USD ⭐ | 0.0501723 | 96.01 | +0.09% | 1.37x | 8405 | STRONG 93/100 | HIGH 55/100 | Watch |
| 4 | SUI/USD ⭐ | 0.6102 | 89.55 | +0.07% | 1.20x | 7733 | STRONG 80/100 | HIGH 62/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, XDG/USD, SUI/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
