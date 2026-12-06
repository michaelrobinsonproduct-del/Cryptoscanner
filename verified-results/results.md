# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-06T08:07:29.943809+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/47625986488
**Source SHA:** 9c1501b87e0899bff5f9d0da9be26ac7f47b46e4
**Previous ledger commit:** 19419accad0d521851ce49e1e36fc90c1ecb1f0c (atomic ledger/results publication)
**Ledger generation:** 3217 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 628; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 610; valid market observations: 607; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.13 | 98.120 | 86.090 | +4.56% | +0.63% | 1.89x | 1.7 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | ETH/USD | 1398.6 | 97.920 | 91.095 | +5.33% | +0.45% | 1.46x | 2.4 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 94/100 | HIGH 55/100 | Watch | WATCH |
| 3 | XMR/USD | 271.8 | 90.330 | 93.379 | +9.80% | -0.15% | 0.77x | 13.2 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | MODERATE 45/100 | VERY_HIGH 74/100 | Watch | WATCH |
| 4 | UNI/USD | 3.851 | 89.428 | 72.255 | +2.84% | +0.78% | 2.33x | 5.2 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 5 | BCH/USD | 164.47 | 89.214 | 71.589 | +4.19% | +0.52% | 3.35x | 6.7 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 6 | XDG/USD | 0.0460206 | 88.411 | 78.885 | +3.44% | +0.36% | 1.77x | 0.4 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 89/100 | HIGH 55/100 | Consider small entry | WATCH |
| 7 | XBT/USD | 43887.3 | 84.663 | 68.971 | +2.00% | +0.14% | 3.55x | 0.0 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 87/100 | HIGH 55/100 | Watch | WATCH |
| 8 | DRV/USD | 0.34966 | 77.219 | 74.037 | +6.09% | +0.40% | 1.12x | 10.9 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | MODERATE 69/100 | HIGH 68/100 | Watch | WATCH |
| 9 | SUI/USD | 0.5714 | 74.630 | 66.225 | +1.85% | +0.58% | 1.55x | 3.5 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 82/100 | HIGH 55/100 | Consider small entry | WATCH |
| 10 | NIGHT/USD | 0.04411 | 73.506 | 66.012 | +2.25% | +1.35% | 1.07x | 2.3 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | STRONG 72/100 | HIGH 62/100 | Watch | WATCH |
| 11 | BNB/USD | 438.89 | 72.423 | 73.057 | +3.33% | +0.32% | 0.78x | 1.6 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | MODERATE 66/100 | HIGH 62/100 | Watch | WATCH |
| 12 | PEPE/USD | 3.146e-06 | 71.897 | 76.436 | +4.66% | +0.19% | 0.45x | 15.9 | 2026-12-06T08:07:21.691093+00:00 | Not calibrated | MODERATE 51/100 | VERY_HIGH 76/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | XMR/USD | 93.379 | 271.8 | -0.15% | 0.77x |
| 2 | ETH/USD | 91.095 | 1398.6 | +0.45% | 1.46x |
| 3 | SOL/USD | 86.090 | 59.13 | +0.63% | 1.89x |
| 4 | XDG/USD | 78.885 | 0.0460206 | +0.36% | 1.77x |
| 5 | PEPE/USD | 76.436 | 3.146e-06 | +0.19% | 0.45x |
| 6 | DRV/USD | 74.037 | 0.34966 | +0.40% | 1.12x |
| 7 | BNB/USD | 73.057 | 438.89 | +0.32% | 0.78x |
| 8 | UNI/USD | 72.255 | 3.851 | +0.78% | 2.33x |
| 9 | BCH/USD | 71.589 | 164.47 | +0.52% | 3.35x |
| 10 | XBT/USD | 68.971 | 43887.3 | +0.14% | 3.55x |
| 11 | SUI/USD | 66.225 | 0.5714 | +0.58% | 1.55x |
| 12 | NIGHT/USD | 66.012 | 0.04411 | +1.35% | 1.07x |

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

- Persisted scans: 3217; predictions: 29565; observations: 1951065.
- Matured sampled outcomes across 1/6/24/48h: 82815; gap abstentions: 31063. Per-horizon counts require independent audit; do not infer held-out lift.
- Observed +30% hits: 501 (sampled only; not a success-rate estimate).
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

**Writer:** 47625986488 · **Generation:** 3217 · **Legacy run:** 47625986488
**Main quote time:** 2026-12-06T08:07:29.943809+00:00 · **Legacy report time:** 2026-12-06T08:08:07.235842+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.13 | 98.12 | +0.63% | 1.89x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | ETH/USD ⭐ | 1398.6 | 97.92 | +0.45% | 1.46x | STRONG 100/100 | HIGH 55/100 | Watch |
| 3 | XMR/USD | 271.8 | 90.33 | -0.15% | 0.77x | MODERATE 45/100 | VERY_HIGH 74/100 | Watch |
| 4 | UNI/USD ⭐ | 3.851 | 89.43 | +0.78% | 2.33x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 5 | BCH/USD ⭐ | 164.47 | 89.21 | +0.52% | 3.35x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 6 | XDG/USD ⭐ | 0.0460206 | 88.41 | +0.36% | 1.77x | STRONG 99/100 | HIGH 55/100 | Consider small entry |
| 7 | XBT/USD ⭐ | 43887.3 | 84.66 | +0.14% | 3.55x | STRONG 97/100 | HIGH 55/100 | Watch |
| 8 | DRV/USD ⭐ | 0.34966 | 77.22 | +0.40% | 1.12x | STRONG 79/100 | HIGH 68/100 | Watch |
| 9 | SUI/USD | 0.5714 | 74.63 | +0.58% | 1.55x | STRONG 82/100 | HIGH 55/100 | Consider small entry |
| 10 | NIGHT/USD ⭐ | 0.04411 | 73.51 | +1.35% | 1.07x | STRONG 82/100 | HIGH 62/100 | Watch |
| 11 | BNB/USD | 438.89 | 72.42 | +0.32% | 0.78x | MODERATE 66/100 | HIGH 62/100 | Watch |
| 12 | PEPE/USD | 3.146e-06 | 71.90 | +0.19% | 0.45x | MODERATE 51/100 | VERY_HIGH 76/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | ETH/USD ⭐ | 1398.27 | 99.47 | +0.45% | 1.46x | 98291 | STRONG 100/100 | HIGH 55/100 | Watch |
| 2 | SOL/USD ⭐ | 59.06 | 98.67 | +0.63% | 1.89x | 77002 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 3 | BCH/USD ⭐ | 164.47 | 94.22 | +0.52% | 3.35x | 8298 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 4 | XBT/USD ⭐ | 43862 | 83.63 | +0.14% | 3.55x | 301859 | STRONG 97/100 | HIGH 55/100 | Watch |
| 5 | XDG/USD ⭐ | 0.0459873 | 83.54 | +0.36% | 1.77x | 25395 | STRONG 97/100 | HIGH 55/100 | Consider small entry |
| 6 | UNI/USD ⭐ | 3.8508 | 81.15 | +0.78% | 2.33x | 20884 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 7 | UAI/USD | 0.03178 | 77.78 | +1.26% | 1.50x | 8815 | STRONG 84/100 | HIGH 60/100 | Consider small entry |
| 8 | NIGHT/USD ⭐ | 0.0441 | 76.36 | +1.35% | 1.07x | 35119 | STRONG 83/100 | HIGH 62/100 | Watch |
| 9 | DRV/USD ⭐ | 0.34978 | 75.77 | +0.40% | 1.12x | 6346 | STRONG 78/100 | HIGH 68/100 | Watch |

**Same-run overlap:** SOL/USD, ETH/USD, UNI/USD, BCH/USD, XDG/USD, XBT/USD, DRV/USD, NIGHT/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
