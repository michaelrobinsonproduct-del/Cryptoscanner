# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T05:58:25.338821+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50450912679
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** e8b72f391bb517e0c44dc6624aa7f27dfe9c1c2a (atomic ledger/results publication)
**Ledger generation:** 4653 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.03867 | 130.083 | 93.809 | +7.78% | +4.25% | 6.39x | 2.6 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 100/100 | HIGH 65/100 | Consider small entry | WATCH |
| 2 | SOL/USD | 60.18 | 100.464 | 84.382 | +4.32% | +0.22% | 5.04x | 1.7 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | ETH/USD | 1567.25 | 92.413 | 79.301 | +3.48% | +0.62% | 2.00x | 0.1 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XBT/USD | 47041.6 | 91.730 | 75.537 | +2.94% | +0.24% | 2.64x | 0.0 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | SUI/USD | 0.6136 | 91.701 | 81.446 | +3.89% | +0.49% | 1.78x | 1.6 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 91/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | TAO/USD | 173.3266 | 89.638 | 91.655 | +5.54% | +0.80% | 0.40x | 4.3 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 75/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 7 | LTC/USD | 42.82 | 84.661 | 71.257 | +2.49% | +0.14% | 2.27x | 2.3 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | ADA/USD | 0.135532 | 83.525 | 72.149 | +3.38% | +0.29% | 1.99x | 6.1 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Consider small entry | WATCH |
| 9 | NEAR/USD | 2.4436 | 78.459 | 79.189 | +3.81% | -0.09% | 0.97x | 4.9 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | WEAK 44/100 | HIGH 68/100 | Watch | WATCH |
| 10 | XRP/USD | 0.7927 | 75.620 | 75.526 | +2.94% | +0.25% | 0.89x | 0.1 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | MODERATE 68/100 | HIGH 62/100 | Watch | WATCH |
| 11 | PEPE/USD | 4.12e-06 | 73.369 | 77.661 | +4.07% | +0.61% | 0.27x | 4.9 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | MODERATE 67/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0496551 | 71.583 | 72.273 | +3.69% | +0.51% | 0.68x | 0.5 | 2026-12-19T05:58:17.286591+00:00 | Not calibrated | MODERATE 66/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 93.809 | 0.03867 | +4.25% | 6.39x |
| 2 | TAO/USD | 91.655 | 173.3266 | +0.80% | 0.40x |
| 3 | SOL/USD | 84.382 | 60.18 | +0.22% | 5.04x |
| 4 | SUI/USD | 81.446 | 0.6136 | +0.49% | 1.78x |
| 5 | ETH/USD | 79.301 | 1567.25 | +0.62% | 2.00x |
| 6 | NEAR/USD | 79.189 | 2.4436 | -0.09% | 0.97x |
| 7 | PEPE/USD | 77.661 | 4.12e-06 | +0.61% | 0.27x |
| 8 | XBT/USD | 75.537 | 47041.6 | +0.24% | 2.64x |
| 9 | XRP/USD | 75.526 | 0.7927 | +0.25% | 0.89x |
| 10 | XDG/USD | 72.273 | 0.0496551 | +0.51% | 0.68x |
| 11 | ADA/USD | 72.149 | 0.135532 | +0.29% | 1.99x |
| 12 | LTC/USD | 71.257 | 42.82 | +0.14% | 2.27x |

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

- Persisted scans: 4653; predictions: 45700; observations: 2811845.
- Matured sampled outcomes across 1/6/24/48h: 135394; gap abstentions: 43544. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 994 (sampled only; not a success-rate estimate).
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

**Writer:** 50450912679 · **Generation:** 4653 · **Legacy run:** 50450912679
**Main quote time:** 2026-12-19T05:58:25.338821+00:00 · **Legacy report time:** 2026-12-19T05:58:55.318603+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03867 | 130.08 | +4.25% | 6.39x | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.18 | 100.46 | +0.22% | 5.04x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | ETH/USD ⭐ | 1567.25 | 92.41 | +0.62% | 2.00x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 47041.6 | 91.73 | +0.24% | 2.64x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | SUI/USD ⭐ | 0.6136 | 91.70 | +0.49% | 1.78x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD | 173.3266 | 89.64 | +0.80% | 0.40x | STRONG 75/100 | VERY_HIGH 70/100 | Watch |
| 7 | LTC/USD ⭐ | 42.82 | 84.66 | +0.14% | 2.27x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | ADA/USD ⭐ | 0.135532 | 83.52 | +0.29% | 1.99x | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 9 | NEAR/USD | 2.4436 | 78.46 | -0.09% | 0.97x | WEAK 44/100 | HIGH 68/100 | Watch |
| 10 | XRP/USD | 0.7927 | 75.62 | +0.25% | 0.89x | MODERATE 68/100 | HIGH 62/100 | Watch |
| 11 | PEPE/USD | 4.12e-06 | 73.37 | +0.61% | 0.27x | MODERATE 67/100 | VERY_HIGH 70/100 | Watch |
| 12 | XDG/USD | 0.0496551 | 71.58 | +0.51% | 0.68x | MODERATE 66/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.03872 | 100.00 | +4.25% | 6.39x | 20031 | STRONG 100/100 | HIGH 65/100 | Consider small entry |
| 2 | SOL/USD ⭐ | 60.21 | 100.00 | +0.22% | 5.04x | 42261 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | SUI/USD ⭐ | 0.6136 | 100.00 | +0.49% | 1.78x | 6952 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | ETH/USD ⭐ | 1567.38 | 99.56 | +0.62% | 2.00x | 58319 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | XBT/USD ⭐ | 47041.7 | 94.46 | +0.24% | 2.64x | 176599 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | ADA/USD ⭐ | 0.13564 | 86.02 | +0.29% | 1.99x | 8712 | STRONG 98/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD ⭐ | 42.82 | 82.70 | +0.14% | 2.27x | 16531 | STRONG 96/100 | HIGH 55/100 | Watch |

**Same-run overlap:** NIGHT/USD, SOL/USD, ETH/USD, XBT/USD, SUI/USD, LTC/USD, ADA/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
