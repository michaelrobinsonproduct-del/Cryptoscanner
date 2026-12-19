# Kraken paper scanner — verified results

**Scan:** SUCCESS — PAPER ONLY, no trades or approved BUY orders

**UTC as-of:** 2026-12-19T03:57:11.622199+00:00
**GitHub trigger:** manual dispatch (verified event=workflow_dispatch; no scheduled slot; actual start punctuality NOT verified)
**GitHub run:** https://github.com/michaelrobinsonproduct-del/Cryptoscanner/actions/runs/50439778789
**Source SHA:** 2ce974c6d4c4e0dfc8ff466952e8157ce76d9447
**Previous ledger commit:** b0b30eb18fdcaa5dc3dbc154cb4fbc602f92514d (atomic ledger/results publication)
**Ledger generation:** 4645 (remote push/readback verified)

**Freshness:** Kraken public ticker client-observed, max quote age 8s (limit 600s). Ticker exchange-event freshness is NOT independently proven.
**Kraken online /USD pairs:** 623; stablecoin-base exclusions: 18; other suffix exclusions: 0; eligible pairs: 605; valid market observations: 602; OHLC screened: 24.

## Challenger-ranked WATCH candidates — paper only

| # | Symbol | Price USD | Challenger score | Baseline score | Since UTC open | 15m move | Volume accel | Spread bps | Quote UTC | 30% / 48h odds | Signal confidence | Risk | Guidance | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|---|---|
| 1 | SOL/USD | 59.84 | 97.261 | 80.252 | +3.73% | +0.59% | 2.41x | 1.7 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 100/100 | HIGH 55/100 | Consider small entry | WATCH |
| 2 | NIGHT/USD | 0.03853 | 92.947 | 92.436 | +7.39% | -0.67% | 1.39x | 2.6 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | MODERATE 66/100 | HIGH 61/100 | Watch | WATCH |
| 3 | ETH/USD | 1558.65 | 90.156 | 75.326 | +2.91% | -0.03% | 3.83x | 0.1 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 75/100 | HIGH 61/100 | Watch | WATCH |
| 4 | XDG/USD | 0.0495392 | 85.595 | 70.539 | +3.45% | +0.01% | 3.25x | 0.7 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 88/100 | HIGH 55/100 | Watch | WATCH |
| 5 | PUMP/USD | 0.002875 | 81.414 | 74.574 | +4.81% | +0.14% | 1.61x | 7.0 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 76/100 | HIGH 55/100 | Watch | WATCH |
| 6 | XRP/USD | 0.7914 | 80.078 | 73.207 | +2.77% | +0.06% | 1.66x | 2.4 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 75/100 | HIGH 55/100 | Watch | WATCH |
| 7 | SUI/USD | 0.6086 | 77.751 | 74.691 | +3.05% | -0.30% | 1.45x | 3.3 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | MODERATE 59/100 | HIGH 61/100 | Watch | WATCH |
| 8 | PEPE/USD | 4.143e-06 | 77.337 | 79.315 | +4.65% | -0.53% | 1.07x | 4.8 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | MODERATE 49/100 | HIGH 68/100 | Watch | WATCH |
| 9 | WLD/USD | 0.2492 | 74.818 | 76.191 | +6.22% | +0.12% | 0.80x | 8.0 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | MODERATE 57/100 | HIGH 67/100 | Watch | WATCH |
| 10 | TAO/USD | 170.4345 | 74.738 | 79.810 | +3.78% | -0.05% | 0.52x | 3.3 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | WEAK 42/100 | VERY_HIGH 76/100 | Watch | WATCH |
| 11 | XPL/USD | 0.02585 | 74.368 | 55.262 | +3.44% | +0.82% | 6.66x | 3.9 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | STRONG 92/100 | HIGH 60/100 | Consider small entry | WATCH |
| 12 | XBT/USD | 46920.4 | 71.909 | 73.681 | +2.67% | +0.09% | 0.78x | 0.0 | 2026-12-19T03:57:03.371286+00:00 | Not calibrated | MODERATE 56/100 | HIGH 62/100 | Watch | WATCH |

## Baseline ranking (same verified WATCH pool)

| # | Symbol | Baseline score | Price USD | 15m move | Volume accel |
|---:|---|---:|---:|---:|---:|
| 1 | NIGHT/USD | 92.436 | 0.03853 | -0.67% | 1.39x |
| 2 | SOL/USD | 80.252 | 59.84 | +0.59% | 2.41x |
| 3 | TAO/USD | 79.810 | 170.4345 | -0.05% | 0.52x |
| 4 | PEPE/USD | 79.315 | 4.143e-06 | -0.53% | 1.07x |
| 5 | WLD/USD | 76.191 | 0.2492 | +0.12% | 0.80x |
| 6 | ETH/USD | 75.326 | 1558.65 | -0.03% | 3.83x |
| 7 | SUI/USD | 74.691 | 0.6086 | -0.30% | 1.45x |
| 8 | PUMP/USD | 74.574 | 0.002875 | +0.14% | 1.61x |
| 9 | XBT/USD | 73.681 | 46920.4 | +0.09% | 0.78x |
| 10 | XRP/USD | 73.207 | 0.7914 | +0.06% | 1.66x |
| 11 | XDG/USD | 70.539 | 0.0495392 | +0.01% | 3.25x |
| 12 | XPL/USD | 55.262 | 0.02585 | +0.82% | 6.66x |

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

- Persisted scans: 4645; predictions: 45604; observations: 2807029.
- Matured sampled outcomes across 1/6/24/48h: 135202; gap abstentions: 43354. Per-horizon counts require independent audit; do not infer held-out lift.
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

**Writer:** 50439778789 · **Generation:** 4645 · **Legacy run:** 50439778789
**Main quote time:** 2026-12-19T03:57:11.622199+00:00 · **Legacy report time:** 2026-12-19T03:57:46.104932+00:00

## Challenger-scored WATCH (original canonical scanner)
| # | Symbol | USD | Challenger score | 15m move | Volume x | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.84 | 97.26 | +0.59% | 2.41x | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | NIGHT/USD | 0.03853 | 92.95 | -0.67% | 1.39x | MODERATE 66/100 | HIGH 61/100 | Watch |
| 3 | ETH/USD | 1558.65 | 90.16 | -0.03% | 3.83x | STRONG 75/100 | HIGH 61/100 | Watch |
| 4 | XDG/USD | 0.0495392 | 85.60 | +0.01% | 3.25x | STRONG 88/100 | HIGH 55/100 | Watch |
| 5 | PUMP/USD ⭐ | 0.002875 | 81.41 | +0.14% | 1.61x | STRONG 86/100 | HIGH 55/100 | Watch |
| 6 | XRP/USD ⭐ | 0.7914 | 80.08 | +0.06% | 1.66x | STRONG 85/100 | HIGH 55/100 | Watch |
| 7 | SUI/USD | 0.6086 | 77.75 | -0.30% | 1.45x | MODERATE 59/100 | HIGH 61/100 | Watch |
| 8 | PEPE/USD | 4.143e-06 | 77.34 | -0.53% | 1.07x | MODERATE 49/100 | HIGH 68/100 | Watch |
| 9 | WLD/USD | 0.2492 | 74.82 | +0.12% | 0.80x | MODERATE 57/100 | HIGH 67/100 | Watch |
| 10 | TAO/USD | 170.4345 | 74.74 | -0.05% | 0.52x | WEAK 42/100 | VERY_HIGH 76/100 | Watch |
| 11 | XPL/USD | 0.02585 | 74.37 | +0.82% | 6.66x | STRONG 92/100 | HIGH 60/100 | Consider small entry |
| 12 | XBT/USD | 46920.4 | 71.91 | +0.09% | 0.78x | MODERATE 56/100 | HIGH 62/100 | Watch |

## Independent legacy-inspired WATCH (separate Kraken sampling)
| # | Symbol | USD | Legacy score | 15m move | Volume x | Trades 24h | Confidence | Risk | Action |
|---:|---|---:|---:|---:|---:|---:|---|---|---|
| 1 | SOL/USD ⭐ | 59.85 | 100.00 | +0.59% | 2.41x | 41043 | STRONG 100/100 | HIGH 55/100 | Consider small entry |
| 2 | XRP/USD ⭐ | 0.79172 | 86.05 | +0.06% | 1.66x | 44566 | STRONG 88/100 | HIGH 55/100 | Watch |
| 3 | PUMP/USD ⭐ | 0.002875 | 82.59 | +0.14% | 1.61x | 5730 | STRONG 86/100 | HIGH 55/100 | Watch |

**Same-run overlap:** SOL/USD, PUMP/USD, XRP/USD
A ⭐ means both independently executed scanners identified the exact same /USD market.
Legacy is rebuild-v2-inspired, not the original scanner. Rankings are uncalibrated.
More substantial entry requires independently qualified, calibrated 48h held-out outcome evidence.
Risk drivers and 30% target caveat are in each candidate guidance object.
Freshness must be checked using each candidate's quote_observed_at at delivery.
Read-only learning is separate; no production-scoring promotion or trading.
