# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T21:52:00.278062+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50543553703
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** a581d5e563728757522bc4862206129fbffea859 (atomic ledger/results publication)
**Ledger generation:** 4720 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 6s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | INJ/USD | 5.194 | 100.549 | 83.131 | +6.52% | +0.48% | 3.44x | 3.9 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | TAO/USD | 178.6719 | 96.057 | 99.997 | +8.80% | +0.48% | 0.37x | 0.0 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 78/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 3 | PEPE/USD | 4.16e-06 | 95.973 | 88.135 | +5.08% | +0.56% | 1.51x | 4.8 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 4 | XMR/USD | 378.86 | 91.635 | 94.133 | +5.84% | -0.06% | 0.78x | 3.4 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | MODERATE 51/100 | HIGH 68/100 | Watch | WATCH |
| 5 | NIGHT/USD | 0.03894 | 88.068 | 89.596 | +8.53% | +0.33% | 0.68x | 2.6 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 74/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 6 | XRP/USD | 0.79484 | 87.384 | 77.472 | +3.22% | +0.26% | 1.86x | 0.1 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | LTC/USD | 44.02 | 84.556 | 90.257 | +5.36% | -0.07% | 0.46x | 4.5 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | MODERATE 47/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 8 | PUMP/USD | 0.002927 | 83.611 | 83.383 | +6.71% | +0.76% | 0.64x | 3.4 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 72/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 9 | SOL/USD | 60.42 | 82.169 | 87.298 | +4.73% | +0.35% | 0.31x | 1.7 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 71/100 | VERY_HIGH 70/100 | Watch | WATCH |
| 10 | XDG/USD | 0.0500274 | 79.881 | 79.655 | +4.47% | +0.37% | 0.84x | 0.7 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 70/100 | HIGH 62/100 | Watch | WATCH |
| 11 | HYPE/USD | 66.94 | 76.231 | 59.733 | +0.78% | +0.30% | 2.84x | 1.5 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | STRONG 93/100 | HIGH 55/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 47224.3 | 73.229 | 78.336 | +3.34% | +0.19% | 0.40x | 0.0 | 2026-12-19T21:51:53.908798+00:00 | Not calibrated | MODERATE 57/100 | VERY_HIGH 70/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | TAO/USD | 99.997 | 178.6719 | +0.48% | 0.37x |
| 2 | XMR/USD | 94.133 | 378.86 | -0.06% | 0.78x |
| 3 | LTC/USD | 90.257 | 44.02 | -0.07% | 0.46x |
| 4 | NIGHT/USD | 89.596 | 0.03894 | +0.33% | 0.68x |
| 5 | PEPE/USD | 88.135 | 4.16e-06 | +0.56% | 1.51x |
| 6 | SOL/USD | 87.298 | 60.42 | +0.35% | 0.31x |
| 7 | PUMP/USD | 83.383 | 0.002927 | +0.76% | 0.64x |
| 8 | INJ/USD | 83.131 | 5.194 | +0.48% | 3.44x |
| 9 | XDG/USD | 79.655 | 0.0500274 | +0.37% | 0.84x |
| 10 | XBT/USD | 78.336 | 47224.3 | +0.19% | 0.40x |
| 11 | XRP/USD | 77.472 | 0.79484 | +0.26% | 1.86x |
| 12 | HYPE/USD | 59.733 | 66.94 | +0.30% | 2.84x |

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

- Persisted scans: 4720; predictions: 46504; observations: 2852151.
- Matured sampled outcomes across 1/6/24/48h: 137002; gap abstentions: 44990. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50543553703 · **Generation:** 4720 · **Legacy run:** 50543553703
**Main quote time:** 2026-12-19T21:52:00.278062+00:00 · **Legacy report time:** 2026-12-19T21:52:34.192631+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | INJ/USD ⭐ | 5.194 | 100.55 | +0.48% | 3.44x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | TAO/USD | 178.6719 | 96.06 | +0.48% | 0.37x | STRONG 78/100 | VERY_HIGH 70/100 | Watch |
| 3 | PEPE/USD ⭐ | 4.16e-06 | 95.97 | +0.56% | 1.51x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XMR/USD | 378.86 | 91.63 | -0.06% | 0.78x | MODERATE 51/100 | HIGH 68/100 | Watch |
| 5 | NIGHT/USD | 0.03894 | 88.07 | +0.33% | 0.68x | STRONG 74/100 | VERY_HIGH 70/100 | Watch |
| 6 | XRP/USD ⭐ | 0.79484 | 87.38 | +0.26% | 1.86x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | LTC/USD | 44.02 | 84.56 | -0.07% | 0.46x | MODERATE 47/100 | VERY_HIGH 76/100 | Watch |
| 8 | PUMP/USD | 0.002927 | 83.61 | +0.76% | 0.64x | STRONG 72/100 | VERY_HIGH 70/100 | Watch |
| 9 | SOL/USD | 60.42 | 82.17 | +0.35% | 0.31x | STRONG 71/100 | VERY_HIGH 70/100 | Watch |
| 10 | XDG/USD | 0.0500274 | 79.88 | +0.37% | 0.84x | STRONG 70/100 | HIGH 62/100 | Watch |
| 11 | HYPE/USD | 66.94 | 76.23 | +0.30% | 2.84x | STRONG 93/100 | HIGH 55/100 | Consider small entry |
| 12 | XBT/USD | 47224.3 | 73.23 | +0.19% | 0.40x | MODERATE 57/100 | VERY_HIGH 70/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ENA/USD | 0.1377 | 99.98 | +2.17% | 6.84x | 8162 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79475 | 94.22 | +0.26% | 1.86x | 25532 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | PEPE/USD ⭐ | 4.163e-06 | 89.27 | +0.56% | 1.51x | 11813 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | INJ/USD ⭐ | 5.194 | 85.48 | +0.48% | 3.44x | 4189 | STRONG 100/100 | HIGH 55/100 | Consider small entry |

**Same-run overlap:** INJ/USD, PEPE/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
