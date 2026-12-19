# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T08:32:43.278799+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50465014415
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** f6abbd21c399eaab30b586977662c255851e01fb (atomic ledger/results publication)
**Ledger generation:** 4664 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 9s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | NIGHT/USD | 0.04008 | 118.879 | 92.168 | +11.71% | +2.34% | 13.93x | 12.5 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 100/100 | HIGH 61/100 | Consider small entry | WATCH |
| 2 | SUI/USD | 0.622 | 103.454 | 90.608 | +5.32% | +0.70% | 1.94x | 3.2 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 95/100 | HIGH 55/100 | Consider small entry | WATCH |
| 3 | TAO/USD | 177.4545 | 103.002 | 98.306 | +8.06% | +0.71% | 1.12x | 3.4 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 85/100 | HIGH 62/100 | Watch | WATCH |
| 4 | PEPE/USD | 4.268e-06 | 97.850 | 94.562 | +7.80% | +0.73% | 0.96x | 7.0 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 79/100 | HIGH 62/100 | Watch | WATCH |
| 5 | ADA/USD | 0.136 | 93.677 | 77.496 | +3.74% | +0.24% | 4.61x | 0.9 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | NEAR/USD | 2.4474 | 87.575 | 80.525 | +3.97% | +0.34% | 1.54x | 4.5 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | ETH/USD | 1578.01 | 86.724 | 84.274 | +4.19% | -0.40% | 1.44x | 0.1 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | MODERATE 63/100 | HIGH 61/100 | Watch | WATCH |
| 8 | LTC/USD | 43.58 | 85.341 | 84.011 | +4.31% | +0.37% | 0.95x | 2.3 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 73/100 | HIGH 62/100 | Watch | WATCH |
| 9 | XRP/USD | 0.80073 | 83.856 | 82.577 | +3.98% | +0.22% | 1.02x | 0.6 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | STRONG 77/100 | HIGH 62/100 | Watch | WATCH |
| 10 | SOL/USD | 60.4 | 81.882 | 87.055 | +4.70% | +0.03% | 0.47x | 1.7 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | MODERATE 61/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 11 | XBT/USD | 47209.1 | 77.875 | 78.103 | +3.30% | -0.13% | 1.04x | 0.0 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 12 | XDG/USD | 0.0503038 | 77.603 | 82.067 | +5.04% | +0.15% | 0.48x | 0.7 | 2026-12-19T08:32:34.533096+00:00 | Not calibrated | MODERATE 59/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 98.306 | 177.4545 | +0.71% | 1.12x |
| 2 | PEPE/USD | 94.562 | 4.268e-06 | +0.73% | 0.96x |
| 3 | NIGHT/USD | 92.168 | 0.04008 | +2.34% | 13.93x |
| 4 | SUI/USD | 90.608 | 0.622 | +0.70% | 1.94x |
| 5 | SOL/USD | 87.055 | 60.4 | +0.03% | 0.47x |
| 6 | ETH/USD | 84.274 | 1578.01 | -0.40% | 1.44x |
| 7 | LTC/USD | 84.011 | 43.58 | +0.37% | 0.95x |
| 8 | XRP/USD | 82.577 | 0.80073 | +0.22% | 1.02x |
| 9 | XDG/USD | 82.067 | 0.0503038 | +0.15% | 0.48x |
| 10 | NEAR/USD | 80.525 | 2.4474 | +0.34% | 1.54x |
| 11 | XBT/USD | 78.103 | 47209.1 | -0.13% | 1.04x |
| 12 | ADA/USD | 77.496 | 0.136 | +0.24% | 4.61x |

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

- Persisted scans: 4664; predictions: 45832; observations: 2818467.
- Matured sampled outcomes across 1/6/24/48h: 135658; gap abstentions: 43819. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50465014415 · **Generation:** 4664 · **Legacy run:** 50465014415
**Main quote time:** 2026-12-19T08:32:43.278799+00:00 · **Legacy report time:** 2026-12-19T08:33:22.466990+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | NIGHT/USD ⭐ | 0.04008 | 118.88 | +2.34% | 13.93x | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 2 | SUI/USD ⭐ | 0.622 | 103.45 | +0.70% | 1.94x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | TAO/USD ⭐ | 177.4545 | 103.00 | +0.71% | 1.12x | STRONG 95/100 | HIGH 62/100 | Watch |
| 4 | PEPE/USD | 4.268e-06 | 97.85 | +0.73% | 0.96x | STRONG 79/100 | HIGH 62/100 | Watch |
| 5 | ADA/USD ⭐ | 0.136 | 93.68 | +0.24% | 4.61x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | NEAR/USD ⭐ | 2.4474 | 87.57 | +0.34% | 1.54x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | ETH/USD | 1578.01 | 86.72 | -0.40% | 1.44x | MODERATE 63/100 | HIGH 61/100 | Watch |
| 8 | LTC/USD | 43.58 | 85.34 | +0.37% | 0.95x | STRONG 73/100 | HIGH 62/100 | Watch |
| 9 | XRP/USD ⭐ | 0.80073 | 83.86 | +0.22% | 1.02x | STRONG 87/100 | HIGH 62/100 | Watch |
| 10 | SOL/USD | 60.4 | 81.88 | +0.03% | 0.47x | MODERATE 61/100 | VERY_HIGH 70/100 | Watch |
| 11 | XBT/USD | 47209.1 | 77.88 | -0.13% | 1.04x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 12 | XDG/USD | 0.0503038 | 77.60 | +0.15% | 0.48x | MODERATE 59/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SUI/USD ⭐ | 0.6205 | 100.00 | +0.70% | 1.94x | 7227 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD ⭐ | 0.03999 | 99.04 | +2.34% | 13.93x | 21494 | STRONG 100/100 | HIGH 61/100 | Consider small entry |
| 3 | XRP/USD ⭐ | 0.80012 | 97.84 | +0.22% | 1.02x | 45479 | STRONG 94/100 | HIGH 62/100 | Watch |
| 4 | NEAR/USD ⭐ | 2.4454 | 95.21 | +0.34% | 1.54x | 15125 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | ADA/USD ⭐ | 0.13588 | 92.22 | +0.24% | 4.61x | 8878 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | TAO/USD ⭐ | 177.0872 | 87.59 | +0.71% | 1.12x | 11495 | STRONG 89/100 | HIGH 62/100 | Watch |

**Same-run overlap:** NIGHT/USD, SUI/USD, TAO/USD, ADA/USD, NEAR/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
