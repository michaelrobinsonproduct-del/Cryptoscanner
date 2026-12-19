# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T08:49:40.338051+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50466387393
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** ded70fe186723ac3227a4f42f3cd7dcc1340115a (atomic ledger/results publication)
**Ledger generation:** 4665 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03998 | 110.943 | 97.063 | +11.43% | -0.22% | 2.78x | 2.5 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 2 | TAO/USD | 177.4264 | 109.754 | 95.723 | +8.04% | -0.19% | 2.60x | 8.6 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 3 | SUI/USD | 0.6211 | 103.814 | 90.344 | +5.16% | -0.31% | 3.99x | 1.6 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 80/100 | HIGH 61/100 | Watch | WATCH |
| 4 | LTC/USD | 43.42 | 98.977 | 81.326 | +3.93% | +0.53% | 10.06x | 2.3 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SOL/USD | 60.44 | 94.969 | 87.541 | +4.77% | +0.12% | 1.68x | 1.7 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Watch | WATCH |
| 6 | PEPE/USD | 4.267e-06 | 88.089 | 94.308 | +7.78% | -0.35% | 0.55x | 7.0 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | MODERATE 49/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 7 | XRP/USD | 0.79783 | 83.762 | 80.002 | +3.61% | -0.47% | 1.61x | 0.5 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | MODERATE 62/100 | HIGH 61/100 | Watch | WATCH |
| 8 | WLD/USD | 0.2611 | 83.122 | 83.001 | +11.30% | +0.50% | 0.76x | 3.8 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 9 | NEAR/USD | 2.4428 | 81.882 | 78.952 | +3.77% | +0.17% | 1.21x | 4.9 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0501972 | 76.054 | 80.472 | +4.82% | -0.12% | 0.62x | 0.8 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | ETH/USD | 1574.3 | 75.554 | 82.560 | +3.94% | -0.05% | 0.33x | 0.1 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | WEAK 43/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 12 | XLM/USD | 0.121641 | 75.080 | 76.295 | +3.05% | -0.40% | 1.08x | 0.1 | 2026-12-19T08:49:32.558368+00:00 | Not calibrated | MODERATE 48/100 | HIGH 68/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 97.063 | 0.03998 | -0.22% | 2.78x |
| 2 | TAO/USD | 95.723 | 177.4264 | -0.19% | 2.60x |
| 3 | PEPE/USD | 94.308 | 4.267e-06 | -0.35% | 0.55x |
| 4 | SUI/USD | 90.344 | 0.6211 | -0.31% | 3.99x |
| 5 | SOL/USD | 87.541 | 60.44 | +0.12% | 1.68x |
| 6 | WLD/USD | 83.001 | 0.2611 | +0.50% | 0.76x |
| 7 | ETH/USD | 82.560 | 1574.3 | -0.05% | 0.33x |
| 8 | LTC/USD | 81.326 | 43.42 | +0.53% | 10.06x |
| 9 | XDG/USD | 80.472 | 0.0501972 | -0.12% | 0.62x |
| 10 | XRP/USD | 80.002 | 0.79783 | -0.47% | 1.61x |
| 11 | NEAR/USD | 78.952 | 2.4428 | +0.17% | 1.21x |
| 12 | XLM/USD | 76.295 | 0.121641 | -0.40% | 1.08x |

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

- Persisted scans: 4665; predictions: 45844; observations: 2819069.
- Matured sampled outcomes across 1/6/24/48h: 135682; gap abstentions: 43843. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50466387393 · **Generation:** 4665 · **Legacy run:** 50466387393
**Main quote time:** 2026-12-19T08:49:40.338051+00:00 · **Legacy report time:** 2026-12-19T08:50:08.948697+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD | 0.03998 | 110.94 | -0.22% | 2.78x | STRONG 80/100 | HIGH 61/100 | Watch |
| 2 | TAO/USD ⭐ | 177.4264 | 109.75 | -0.19% | 2.60x | STRONG 90/100 | HIGH 61/100 | Watch |
| 3 | SUI/USD ⭐ | 0.6211 | 103.81 | -0.31% | 3.99x | STRONG 90/100 | HIGH 61/100 | Watch |
| 4 | LTC/USD | 43.42 | 98.98 | +0.53% | 10.06x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SOL/USD ⭐ | 60.44 | 94.97 | +0.12% | 1.68x | STRONG 92/100 | HIGH 55/100 | Watch |
| 6 | PEPE/USD | 4.267e-06 | 88.09 | -0.35% | 0.55x | MODERATE 49/100 | VERY_HIGH 76/100 | Watch |
| 7 | XRP/USD | 0.79783 | 83.76 | -0.47% | 1.61x | MODERATE 62/100 | HIGH 61/100 | Watch |
| 8 | WLD/USD | 0.2611 | 83.12 | +0.50% | 0.76x | STRONG 72/100 | HIGH 62/100 | Watch |
| 9 | NEAR/USD | 2.4428 | 81.88 | +0.17% | 1.21x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 10 | XDG/USD | 0.0501972 | 76.05 | -0.12% | 0.62x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 11 | ETH/USD | 1574.3 | 75.55 | -0.05% | 0.33x | WEAK 43/100 | VERY_HIGH 76/100 | Watch |
| 12 | XLM/USD | 0.121641 | 75.08 | -0.40% | 1.08x | MODERATE 48/100 | HIGH 68/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6213 | 98.27 | +0.13% | 2.08x | 7314 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 60.48 | 94.08 | +0.07% | 1.13x | 42986 | STRONG 82/100 | HIGH 62/100 | Watch |
| 3 | TAO/USD ⭐ | 177.5579 | 86.10 | +0.25% | 1.09x | 11684 | STRONG 88/100 | HIGH 62/100 | Watch |

**Same-run overlap:** TAO/USD, SUI/USD, SOL/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
